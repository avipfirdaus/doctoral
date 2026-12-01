#!/usr/bin/env python3
"""
jaccard_bfv_singlekey.py  --  Year-1 prototype: single-key BFV, division-free Jaccard offset.

SCOPE (C1-style, single key, no MPC):
    Z_i = (a+b) * <q, x_i> - a * (|q| + |x_i|)      and      b_i = [Z_i >= 0]  <=>  J(q, x_i) >= a/b
evaluated on ciphertexts (TenSEAL BFV, n=8192, t=1032193), at multiplicative depth 1.

IMPORTANT (test harness vs protocol):
    Z_i is DECRYPTED HERE ONLY to verify exactness against plaintext. The real protocol
    (J1) never decrypts Z_i: it goes through noise-flooded decryption-to-shares + MP-SPDZ
    edaBits and releases only the 1-bit sign. Do not reuse the decrypt step outside tests.

DATA:
    Default = SYNTHETIC sparse binary vectors (rare-variant-like, planted k=20 signature in
    case rows). This checks crypto exactness and latency, NOT biology. Pass --npy to use a
    real 0/1 matrix (N x L) once the JPT rare-variant matrix exists.

Guards enforced (CLAUDE.md Sec. 3):
    Guard 1: 1 <= |q| <= w_max and |x_i| >= 1  (blocks the J(0,0)=0/0 -> Z=0 -> bit 1 bug)
    Guard 2: |Z| must fit the signed range of plain_modulus t (checked on every pair)

Usage:
    python jaccard_bfv_singlekey.py --L 4096 --queries 5 --outdir ../outputs
"""
import argparse
import json
import statistics
import sys
import time
from fractions import Fraction

import numpy as np
import tenseal as ts

PLAIN_MODULUS = 1032193      # 20-bit NTT prime, t = 1 mod 16384
POLY_DEGREE = 8192


CHUNK = 4096   # TenSEAL BFV dot() sums at most 4096 slots (no row-swap); longer vectors are split


def enc_vec(ctx, v):
    """Encrypt a 0/1 list as ceil(L/4096) ciphertexts (1 ciphertext when L <= 4096)."""
    return [ts.bfv_vector(ctx, v[i:i + CHUNK]) for i in range(0, len(v), CHUNK)]


def dot_chunks(a, b):
    acc = a[0].dot(b[0])
    for x, y in zip(a[1:], b[1:]):
        acc = acc + x.dot(y)
    return acc


def parse_thresholds(s):
    out = []
    for tok in s.split(","):
        a, b = tok.split("/")
        a, b = int(a), int(b)
        if a <= 0 or b <= 0 or a > b:
            raise ValueError(f"threshold {tok} must satisfy 0 < a <= b")
        if Fraction(a, b).denominator != b:
            raise ValueError(f"threshold {tok} is not in lowest terms")
        out.append((a, b))
    return out


def make_synthetic(N, L, seed, n_cases=15, k=20, penetrance=0.85, w_lo=5, w_hi=40):
    rng = np.random.default_rng(seed)
    X = np.zeros((N, L), dtype=np.int64)
    sig = rng.choice(L, size=k, replace=False)
    bg_pool = np.setdiff1d(np.arange(L), sig)
    for i in range(N):
        w = int(rng.integers(w_lo, w_hi + 1))
        X[i, rng.choice(bg_pool, size=w, replace=False)] = 1
    cases = rng.choice(N, size=n_cases, replace=False)
    for i in cases:
        X[i, sig[rng.random(k) < penetrance]] = 1
    labels = np.zeros(N, dtype=bool)
    labels[cases] = True
    return X, labels


def plain_Z(ip, nq, nx, a, b):
    return (a + b) * ip - a * (nq + nx)


def jaccard_exact(ip, nq, nx):
    union = nq + nx - ip
    return Fraction(ip, union) if union > 0 else None


def pct(v, p):
    v = sorted(v)
    return v[min(len(v) - 1, int(round(p / 100 * (len(v) - 1))))]


def lat_stats(v_s):
    ms = [x * 1000 for x in v_s]
    return {"n": len(ms), "median_ms": round(statistics.median(ms), 2),
            "p95_ms": round(pct(ms, 95), 2), "mean_ms": round(statistics.mean(ms), 2)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--N", type=int, default=104)
    ap.add_argument("--L", type=int, default=4096)
    ap.add_argument("--queries", type=int, default=5)
    ap.add_argument("--seed", type=int, default=2026)
    ap.add_argument("--thresholds", default="1/2,1/3,3/4")
    ap.add_argument("--w-max", type=int, default=500)
    ap.add_argument("--npy", default=None, help="optional real 0/1 matrix (N x L) .npy")
    ap.add_argument("--labels-npy", default=None, help="optional bool vector of case labels")
    ap.add_argument("--outdir", default=".")
    args = ap.parse_args()

    thresholds = parse_thresholds(args.thresholds)
    if args.npy:
        X = np.load(args.npy).astype(np.int64)
        labels = np.load(args.labels_npy).astype(bool) if args.labels_npy else np.zeros(len(X), bool)
        data_kind = f"REAL matrix {args.npy}"
    else:
        X, labels = make_synthetic(args.N, args.L, args.seed)
        data_kind = "SYNTHETIC (planted k=20 signature, 85% penetrance, 15 cases)"
    N, L = X.shape
    norms = X.sum(axis=1)

    # ---- Guard 1 on the indexed records
    if (norms < 1).any():
        raise SystemExit(f"Guard 1 violated: {(norms < 1).sum()} records have |x_i| < 1")
    if (norms > args.w_max).any():
        raise SystemExit(f"Guard 1 violated: some |x_i| > w_max={args.w_max}")
    t_half = (PLAIN_MODULUS - 1) // 2

    # ---- crypto context (single key)
    t0 = time.perf_counter()
    ctx = ts.context(ts.SCHEME_TYPE.BFV, poly_modulus_degree=POLY_DEGREE, plain_modulus=PLAIN_MODULUS)
    ctx.generate_galois_keys()
    try:
        ctx.generate_relin_keys()
    except Exception:
        pass
    t_keygen = time.perf_counter() - t0

    # ---- query set: held-out cases (or first rows if no labels)
    case_idx = np.flatnonzero(labels)
    qidx = list(case_idx[: args.queries]) if len(case_idx) else list(range(args.queries))
    db_idx = [i for i in range(N) if i not in set(qidx)]

    # ---- encrypt database once (vector + norm)
    t_enc_db, ct_db, ct_db_norm = [], {}, {}
    for i in db_idx:
        s = time.perf_counter()
        ct_db[i] = enc_vec(ctx, X[i].tolist())
        ct_db_norm[i] = ts.bfv_vector(ctx, [int(norms[i])])
        t_enc_db.append(time.perf_counter() - s)
    ct_size_kb = sum(len(c.serialize()) for c in ct_db[db_idx[0]]) / 1024
    n_ct_per_vec = len(ct_db[db_idx[0]])

    t_enc_q, ct_q, ct_q_norm = [], {}, {}
    for qi in qidx:
        if not (1 <= norms[qi] <= args.w_max):
            raise SystemExit(f"Guard 1 violated by query {qi}: |q|={norms[qi]}")
        s = time.perf_counter()
        ct_q[qi] = enc_vec(ctx, X[qi].tolist())
        ct_q_norm[qi] = ts.bfv_vector(ctx, [int(norms[qi])])
        t_enc_q.append(time.perf_counter() - s)

    # ---- evaluate
    t_dot, t_affine, t_dec = [], [], []
    mismatches = {"Z": 0, "bit": 0, "ip": 0}
    guard2_violations = 0
    z_min, z_max = 10**12, -10**12
    per_thr = {f"{a}/{b}": {"tp": 0, "fp": 0, "fn": 0, "tn": 0} for a, b in thresholds}
    n_pairs = 0
    boundary_hits = 0   # pairs with Z == 0 exactly (J == a/b)

    for qi in qidx:
        q_plain = X[qi]
        for i in db_idx:
            s = time.perf_counter()
            ip_ct = dot_chunks(ct_db[i], ct_q[qi])   # ct x ct multiply + rotation-sum (per 4096-slot chunk)
            t_dot.append(time.perf_counter() - s)

            ip_true = int(q_plain @ X[i])
            s = time.perf_counter()
            norm_sum_ct = ct_q_norm[qi] + ct_db_norm[i]
            affine = []
            for (a, b) in thresholds:
                affine.append(ip_ct * (a + b) - norm_sum_ct * a)   # plaintext-scalar mults only: depth stays 1
            t_affine.append((time.perf_counter() - s) / len(thresholds))

            s = time.perf_counter()
            ip_dec = ip_ct.decrypt()[0]                     # TEST ONLY
            z_dec = [z.decrypt()[0] for z in affine]        # TEST ONLY
            t_dec.append(time.perf_counter() - s)

            n_pairs += 1
            ip_dec = int(ip_dec)
            if ip_dec > t_half:
                ip_dec -= PLAIN_MODULUS
            if ip_dec != ip_true:
                mismatches["ip"] += 1

            for (a, b), zd in zip(thresholds, z_dec):
                zd = int(zd)
                if zd > t_half:
                    zd -= PLAIN_MODULUS                     # signed representative in [-(t-1)/2, (t-1)/2]
                z_true = plain_Z(ip_true, int(norms[qi]), int(norms[i]), a, b)
                if abs(z_true) > t_half:
                    guard2_violations += 1
                z_min, z_max = min(z_min, z_true), max(z_max, z_true)
                if zd != z_true:
                    mismatches["Z"] += 1
                bit_enc = int(zd >= 0)
                J = jaccard_exact(ip_true, int(norms[qi]), int(norms[i]))
                bit_ref = int(J >= Fraction(a, b))          # exact rational reference
                if bit_enc != bit_ref:
                    mismatches["bit"] += 1
                if z_true == 0:
                    boundary_hits += 1
                key = f"{a}/{b}"
                lab = bool(labels[i])
                if bit_enc and lab:
                    per_thr[key]["tp"] += 1
                elif bit_enc and not lab:
                    per_thr[key]["fp"] += 1
                elif (not bit_enc) and lab:
                    per_thr[key]["fn"] += 1
                else:
                    per_thr[key]["tn"] += 1

    # ---- explicit edge-case checks (plaintext arithmetic + one encrypted boundary pair)
    edge = {}
    a, b = 1, 2
    edge["empty_vs_empty_without_guard"] = {"Z": plain_Z(0, 0, 0, a, b), "bit_if_unguarded": int(plain_Z(0, 0, 0, a, b) >= 0),
                                            "note": "J(0,0)=0/0 undefined but Z=0 would give bit 1; Guard 1 rejects |q|<1"}
    edge["disjoint_example"] = {"Z": plain_Z(0, 3, 3, a, b), "bit": int(plain_Z(0, 3, 3, a, b) >= 0)}
    edge["identical_example(w=5)"] = {"Z": plain_Z(5, 5, 5, a, b), "bit": int(plain_Z(5, 5, 5, a, b) >= 0)}
    # constructed encrypted boundary pair: |q|=3, |x|=3, shared=2 -> J = 2/4 = 1/2 exactly -> Z=0 -> bit 1
    vq = [1, 1, 1, 0, 0] + [0] * (L - 5)
    vx = [1, 1, 0, 1, 0] + [0] * (L - 5)
    eq, ex = enc_vec(ctx, vq), enc_vec(ctx, vx)
    nq_ct, nx_ct = ts.bfv_vector(ctx, [3]), ts.bfv_vector(ctx, [3])
    zb = dot_chunks(eq, ex) * (a + b) - (nq_ct + nx_ct) * a
    zb_dec = int(zb.decrypt()[0])
    edge["encrypted_boundary_pair_J=1/2"] = {"Z_decrypted(test only)": zb_dec, "bit": int(zb_dec >= 0), "expected_bit": 1}

    n_total = n_pairs * len(thresholds)
    summary = {
        "script": "jaccard_bfv_singlekey.py",
        "data": data_kind,
        "scheme": {"library": f"tenseal {ts.__version__}", "type": "BFV", "poly_modulus_degree": POLY_DEGREE,
                   "plain_modulus": PLAIN_MODULUS, "L": L, "ciphertexts_per_vector": n_ct_per_vec,
                   "multiplicative_depth": 1},
        "cohort": {"N": N, "db_size_per_query": len(db_idx), "n_queries": len(qidx),
                   "active_variants_min_median_max": [int(norms.min()), int(np.median(norms)), int(norms.max())]},
        "thresholds": [f"{a}/{b}" for a, b in thresholds],
        "pairs_evaluated": n_pairs,
        "score_evaluations": n_total,
        "exactness": {"ip_mismatches": mismatches["ip"], "Z_mismatches": mismatches["Z"],
                      "bit_mismatches_vs_Fraction": mismatches["bit"],
                      "guard2_violations": guard2_violations,
                      "Z_range_observed": [z_min, z_max], "signed_limit_pm": t_half,
                      "pairs_with_Z_equal_0_(J_equals_threshold)": boundary_hits},
        "latency": {"keygen_incl_galois_s": round(t_keygen, 3),
                    "encrypt_patient_vector+norm_ms": lat_stats(t_enc_db),
                    "encrypt_query_vector+norm_ms": lat_stats(t_enc_q),
                    "dot_ct_x_ct_per_pair_ms": lat_stats(t_dot),
                    "affine_Z_per_threshold_ms": lat_stats(t_affine),
                    "decrypt_test_only_per_pair_ms": lat_stats(t_dec)},
        "ciphertext_size_KB_per_vector": round(ct_size_kb, 1),
        "retrieval_on_labels(synthetic_unless_real)": per_thr,
        "edge_cases": edge,
        "caveat": "Z decrypted for verification only; protocol never decrypts Z. Synthetic data unless --npy is given. "
                  "TenSEAL dot() cannot sum 8192 slots in one ciphertext (error 'step count too large'), so L=8192 uses 2 ciphertexts of 4096 slots "
                  "per vector. The single-ciphertext 12 column rotations + 1 row swap design needs SEAL/OpenFHE and is NOT tested here.",
    }
    print(json.dumps(summary, indent=2))
    import os
    os.makedirs(args.outdir, exist_ok=True)
    out = os.path.join(args.outdir, f"jaccard_bfv_singlekey_L{L}.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(f"\nwritten: {out}", file=sys.stderr)
    ok = mismatches["Z"] == 0 and mismatches["bit"] == 0 and mismatches["ip"] == 0 and guard2_violations == 0
    sys.exit(0 if ok else 2)


if __name__ == "__main__":
    main()
