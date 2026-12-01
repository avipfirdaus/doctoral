#!/usr/bin/env python3
"""
openfhe_bfv_feasibility_v2.py — OFHE1 feasibility test v2 (SYNTHETIC data only, single-key BFV, C1 scope).

v2 (2026-11-25) addresses review REV9 (internal_review/reviews/review_OFHE1_openfhe_feasibility_v1_2026-11-25.md):
  P1  masking experiment: x e_0 (several orders) vs additive random mask (EvalAdd), depth 1 and 2, 20 reps each.
  P2  slot-leakage check on a NON-disjoint pair, per configuration, counted per row.
  P3  Guard 2 fail-fast for --taus (raise); exit code covers mismatches, guard1_selftest, guard2_must_reject,
      row_swap_control, evalsum_crosscheck and the masking experiment's unmasked control.
  P5  median / p95 / mean / std for every timer, plus online time per pair.
  M4  static key caches cleared at the end of every configuration.
v1 (openfhe_bfv_feasibility.py) is kept unchanged; its results stay in
experiments/results/openfhe_feasibility_SYNTHETIC_2026-11-25/.

Goal: show that one patient vector of L = 8192 fits in ONE BFV ciphertext in OpenFHE, that
<q, x_i> can be summed into slot 0 at multiplicative depth 1 with 12 column rotations + 1 row-swap
(and, as a cross-check, with OpenFHE's built-in EvalSum), and that
    [[Z_i]] = (a+b)[[<q,x_i>]] - a([[|q|]] + [[|x_i|]])
decrypts (TEST ONLY) to exactly the plaintext Z_i and bit I(Z_i >= 0).

Not WP4: no REAL data, no carrier matrix. Z is decrypted only inside this test harness; in J1 it
is never decrypted (Enc2Share + MP-SPDZ). Slots 1..n-1 of [[Z]] still carry other values (see
`slot_leakage_check` in the JSON) and must be masked before Enc2Share in J1 — recorded, not done.

Fixes applied from internal_review/reviews/review_math_code_v1_2026-11-25.md ("sebelum WP4"):
  - Guard 2 enforced proactively BEFORE encryption; --plain-modulus option; t validated as odd prime, t = 1 mod 2n.
  - Binary {0,1} validation; plaintext reference computed from set operations (q & x, q | x) and Fraction.
  - Centered lift on every decryption path; encrypted boundary tests Z = 0, -1, +1, near +-(t-1)/2, bits in row 2.
  - Separate timers per operation (no amortisation), warmup, keygen repeated, CPU/OS/library metadata.
  - Sizes of vector ct AND norm ct reported separately; evaluation-key sizes reported.
  - No silent `except Exception: pass`.

Run (repo root, venv outside repo):
  OMP_NUM_THREADS=1 ~/.venvs/doctoral-openfhe/bin/python -I experiments/scripts/openfhe_bfv_feasibility.py
"""
import argparse
import json
import math
import os
import platform
import random
import statistics
import sys
import time
from fractions import Fraction
from math import gcd
from pathlib import Path

import numpy as np
import openfhe as ofhe

REPO = Path(__file__).resolve().parents[2]
DATA_LABEL = "SYNTHETIC"
RING_N = 8192
ROW = RING_N // 2            # BFV packed slots form a 2 x 4096 matrix
ROW_SWAP_AUTOMORPHISM = 2 * RING_N - 1   # X -> X^(2n-1): swaps the two rows


# ----------------------------------------------------------------------------- guards
def is_prime(m):
    if m < 2:
        return False
    if m % 2 == 0:
        return m == 2
    r = int(math.isqrt(m))
    return all(m % d for d in range(3, r + 1, 2))


def validate_plain_modulus(t, n=RING_N):
    if t % 2 == 0 or not is_prime(t):
        raise ValueError(f"plain modulus t={t} must be an odd prime")
    if t % (2 * n) != 1:
        raise ValueError(f"plain modulus t={t} must satisfy t = 1 mod 2n = {2 * n} for packed (SIMD) encoding")


def guard2(a, b, t, w):
    """Guard 2 (CLAUDE.md §3A, corrected 2026-11-24). Returns (ok, reason)."""
    if not (isinstance(a, int) and isinstance(b, int)) or a <= 0 or b <= 0:
        return False, f"a/b={a}/{b}: a and b must be positive integers"
    if a > b:
        return False, f"a/b={a}/{b}: tau must lie in (0,1]"
    if gcd(a, b) != 1:
        return False, f"a/b={a}/{b}: not reduced (gcd={gcd(a, b)}); use {a // gcd(a, b)}/{b // gcd(a, b)}"
    half = (t - 1) // 2
    need = max(2 * a * w, (b - a) * w)
    if need > half:
        return False, (f"a/b={a}/{b}, w={w}: max(2aw,(b-a)w)={need} > (t-1)/2={half} "
                       f"(t={t}) -> modular wrap-around possible")
    return True, f"a/b={a}/{b}, w={w}: max(2aw,(b-a)w)={need} <= (t-1)/2={half}"


def guard1(vec, w_max, who):
    s = int(vec.sum())
    if s < 1:
        raise ValueError(f"Guard 1: |{who}| = 0 rejected (J(0,0) undefined, Z=0 would give a false 1)")
    if s > w_max:
        raise ValueError(f"Guard 1: |{who}| = {s} > w_max = {w_max} rejected")
    return s


def validate_binary(vec, L, who):
    if vec.shape != (L,):
        raise ValueError(f"{who}: shape {vec.shape} != ({L},)")
    if not np.isin(vec, (0, 1)).all():
        raise ValueError(f"{who}: entries must be in {{0,1}}")


def center_lift(v, t):
    v %= t
    return v - t if v > (t - 1) // 2 else v


# ----------------------------------------------------------------------------- reference
def plain_reference(q, x, a, b):
    """Independent plaintext reference from set operations (not from u+v-c)."""
    inter = int(np.logical_and(q, x).sum())
    union = int(np.logical_or(q, x).sum())
    u, v = int(q.sum()), int(x.sum())
    z = (a + b) * inter - a * (u + v)
    bit_fraction = int(Fraction(inter, union) >= Fraction(a, b))
    bit_z = int(z >= 0)
    if bit_fraction != bit_z:
        raise RuntimeError("division-free identity violated (should be impossible with Guard 1)")
    return inter, z, bit_z


# ----------------------------------------------------------------------------- synthetic data
def place(rng, L, k, avoid=(), lo=0, hi=None):
    hi = L if hi is None else hi
    pool = sorted(set(range(lo, hi)) - set(avoid))
    return rng.sample(pool, k)


def pair_from_counts(rng, L, c, u, v, lo=0, hi=None):
    """Binary q, x with |q|=u, |x|=v, <q,x>=c; positions drawn in [lo,hi)."""
    hi = L if hi is None else hi
    pos = place(rng, L, c + (u - c) + (v - c), lo=lo, hi=hi)
    common, qo, xo = pos[:c], pos[c:u], pos[u:]
    q = np.zeros(L, dtype=np.int64)
    x = np.zeros(L, dtype=np.int64)
    q[common + qo] = 1
    x[common + xo] = 1
    return q, x


def find_counts_for_z(a, b, target, w, cmax=120):
    """Smallest (c,u,v) with (a+b)c - a(u+v) == target, 1 <= c <= u,v <= w."""
    for c in range(1, cmax):
        for u in range(c, w + 1):
            # (a+b)c - a(u+v) = target -> v = ((a+b)c - target)/a - u
            num = (a + b) * c - target
            if num % a:
                continue
            v = num // a - u
            if c <= v <= w and u + v - c >= 1:
                return c, u, v
    return None


def build_cases(L, taus, boundary_taus, w_max, n_random, seed):
    rng = random.Random(seed * 100003 + L)
    cases = []

    def add(name, q, x, taus_for_case):
        cases.append({"name": name, "q": q, "x": x, "taus": taus_for_case})

    all_taus = taus + boundary_taus
    add("disjoint_10_10", *pair_from_counts(rng, L, 0, 10, 10), all_taus)
    add("identical_50", *(lambda q: (q, q.copy()))(pair_from_counts(rng, L, 50, 50, 50)[0]), all_taus)
    add("q_weight_1_in_x_weight_1", *pair_from_counts(rng, L, 1, 1, 1), all_taus)
    add("q_weight_1_in_x_weight_2", *pair_from_counts(rng, L, 1, 1, 2), all_taus)
    add("q_weight_1_disjoint_x_weight_7", *pair_from_counts(rng, L, 0, 1, 7), all_taus)
    add("w_max_disjoint_500_500", *pair_from_counts(rng, L, 0, w_max, w_max), all_taus)
    add("w_max_identical_500", *(lambda q: (q, q.copy()))(pair_from_counts(rng, L, w_max, w_max, w_max)[0]), all_taus)
    # Exact J = a/b (Z = 0), Z = -1, Z = +1 per illustrative tau
    for (a, b) in taus:
        for target, tag in ((0, "Z_eq_0_J_eq_tau"), (-1, "Z_eq_minus1"), (1, "Z_eq_plus1")):
            cnt = find_counts_for_z(a, b, target, w_max)
            if cnt is None:
                continue
            c, u, v = cnt
            add(f"{tag}_tau_{a}_{b}_c{c}_u{u}_v{v}", *pair_from_counts(rng, L, c, u, v), [(a, b)])
    if L > ROW:
        # all active bits in row 2 (slots 4096..8191): only correct if the row-swap is applied
        add("row2_only_c20_u40_v40", *pair_from_counts(rng, L, 20, 40, 40, lo=ROW, hi=L), all_taus)
        # overlap split across rows
        q1, x1 = pair_from_counts(rng, L, 10, 30, 30, lo=0, hi=ROW)
        q2, x2 = pair_from_counts(rng, L, 10, 30, 30, lo=ROW, hi=L)
        add("overlap_split_both_rows_c20_u60_v60", q1 | q2, x1 | x2, all_taus)
    # random pairs, realistic weights 5..300
    for r in range(n_random):
        u = rng.randint(5, 300)
        v = rng.randint(5, 300)
        c = rng.randint(0, min(u, v)) if rng.random() < 0.7 else rng.randint(0, min(u, v, 5))
        add(f"random_{r:03d}", *pair_from_counts(rng, L, c, u, v), taus)
    return cases


# ----------------------------------------------------------------------------- FHE
def make_context(t, depth=1):
    p = ofhe.CCParamsBFVRNS()
    p.SetPlaintextModulus(t)
    p.SetMultiplicativeDepth(depth)
    p.SetBatchSize(RING_N)
    p.SetSecurityLevel(ofhe.SecurityLevel.HEStd_128_classic)
    cc = ofhe.GenCryptoContext(p)
    for f in (ofhe.PKESchemeFeature.PKE, ofhe.PKESchemeFeature.KEYSWITCH,
              ofhe.PKESchemeFeature.LEVELEDSHE, ofhe.PKESchemeFeature.ADVANCEDSHE):
        cc.Enable(f)
    return cc, p


def rotation_plan(L):
    """Column rotations 1,2,...,2048 (12 for a 4096-slot row) + row swap iff L > 4096."""
    col = [1 << k for k in range(int(math.log2(ROW)))]
    return col, L > ROW


def keygen(cc, L):
    tm = {}
    t0 = time.perf_counter(); kp = cc.KeyGen(); tm["keygen_pk_sk_ms"] = ms(t0)
    t0 = time.perf_counter(); cc.EvalMultKeyGen(kp.secretKey); tm["relin_key_ms"] = ms(t0)
    col, swap = rotation_plan(L)
    t0 = time.perf_counter(); cc.EvalRotateKeyGen(kp.secretKey, col); tm["rotation_keys_12_ms"] = ms(t0)
    swap_map = None
    if swap:
        t0 = time.perf_counter()
        swap_map = cc.EvalAutomorphismKeyGen(kp.secretKey, [ROW_SWAP_AUTOMORPHISM])
        tm["row_swap_key_ms"] = ms(t0)
    if len(cc.GetEvalMultKeyVector(kp.secretKey.GetKeyTag())) < 1:
        raise RuntimeError("relinearisation key missing after EvalMultKeyGen")
    return kp, swap_map, tm


def ms(t0):
    return (time.perf_counter() - t0) * 1e3


def encrypt_vec(cc, pk, vec):
    full = np.zeros(RING_N, dtype=np.int64)
    full[: len(vec)] = vec
    return cc.Encrypt(pk, cc.MakePackedPlaintext(full.tolist()))


def encrypt_norm(cc, pk, s):
    # norm in slot 0 only, other slots 0 (as in the C1 design)
    return cc.Encrypt(pk, cc.MakePackedPlaintext([int(s)] + [0] * (RING_N - 1)))


def slot_sum_manual(cc, ct, L, swap_map):
    col, swap = rotation_plan(L)
    acc = ct
    for r in col:
        acc = cc.EvalAdd(acc, cc.EvalRotate(acc, r))
    if swap:
        acc = cc.EvalAdd(acc, cc.EvalAutomorphism(acc, ROW_SWAP_AUTOMORPHISM, swap_map))
    return acc, len(col), int(swap)


def const_pt(cc, k):
    return cc.MakePackedPlaintext([int(k)] * RING_N)


def affine_z(cc, ct_ip, ct_qn, ct_xn, a, b, pts):
    """[[Z]] = (a+b)[[ip]] - a([[|q|]] + [[|x|]]); plaintext-scalar mults only (depth unchanged)."""
    ns = cc.EvalAdd(ct_qn, ct_xn)
    return cc.EvalSub(cc.EvalMult(ct_ip, pts[a + b]), cc.EvalMult(ns, pts[a]))


def decrypt_slots(cc, sk, ct, length):
    pt = cc.Decrypt(sk, ct)
    pt.SetLength(length)
    return pt.GetPackedValue()


def ser_len(obj):
    return len(ofhe.Serialize(obj, ofhe.BINARY))


# ----------------------------------------------------------------------------- main
def env_metadata():
    cpu = "unknown"
    try:
        for line in open("/proc/cpuinfo"):
            if line.startswith("model name"):
                cpu = line.split(":", 1)[1].strip()
                break
    except OSError:
        pass
    mem = None
    try:
        for line in open("/proc/meminfo"):
            if line.startswith("MemTotal"):
                mem = line.split(":", 1)[1].strip()
    except OSError:
        pass
    return {
        "cpu": cpu, "logical_cpus": os.cpu_count(), "mem_total": mem,
        "os": platform.platform(), "python": sys.version.split()[0],
        "openfhe_python": ofhe.__version__, "numpy": np.__version__,
        "OMP_NUM_THREADS": os.environ.get("OMP_NUM_THREADS"),
        "venv": sys.prefix,
    }


def parse_tau(s):
    a, b = s.split("/")
    return int(a), int(b)


def run_config(L, t, args, taus, boundary_taus):
    validate_plain_modulus(t)
    out = {"L": L, "t": t, "w_max": args.w_max}
    # ---- Guard 2, proactive, before any encryption
    accepted, rejected = [], []
    for (a, b) in taus + boundary_taus:
        ok, why = guard2(a, b, t, args.w_max)
        (accepted if ok else rejected).append({"tau": f"{a}/{b}", "ok": ok, "reason": why})
    out["guard2_checks"] = accepted + rejected
    for (a, b) in taus:   # P3: illustrative/calibrated taus must pass Guard 2 -> fail fast
        ok, why = guard2(a, b, t, args.w_max)
        if not ok:
            raise ValueError(f"--taus rejected by Guard 2 before encryption: {why}")
    taus_ok = list(taus)
    # boundary taus are optional stress points: kept only where Guard 2 accepts them for this t (recorded above)
    btaus_ok = [tb for tb in boundary_taus if guard2(*tb, t, args.w_max)[0]]
    # explicit negative tests that MUST be rejected
    neg = []
    for spec in args.must_reject:            # "a/b@t" or "a/b@*"
        tau_s, t_s = spec.split("@")
        if t_s != "*" and int(t_s) != t:
            continue
        a, b = map(int, tau_s.split("/"))
        ok, why = guard2(a, b, t, args.w_max)
        neg.append({"tau": f"{a}/{b}", "rejected": not ok, "reason": why})
    out["guard2_must_reject"] = neg

    cc, params = make_context(t)
    n = cc.GetRingDimension()
    if n != RING_N:
        raise RuntimeError(f"OpenFHE chose ring dimension {n}, expected {RING_N}")
    logq = math.log2(int(cc.GetModulus()))
    out["params"] = {
        "scheme": "BFVRNS", "ring_dimension_n": n, "log2_q": round(logq, 3),
        "plaintext_modulus_t": cc.GetPlaintextModulus(), "batch_size": cc.GetBatchSize(),
        "multiplicative_depth": 1, "security_level": "HEStd_128_classic",
        "params_string": str(params),
        "note_security": "OpenFHE validates (n, log2 q) against HE-standard tables for HEStd_128_classic at context generation; n=8192 permits log2 q <= 218.",
    }

    # ---- keygen, repeated
    kg_runs = []
    for rep in range(args.keygen_reps):
        cc_r, _ = make_context(t)
        _, _, tm = keygen(cc_r, L)
        kg_runs.append(tm)
        ofhe.ClearEvalMultKeys(); cc_r.ClearEvalAutomorphismKeys()   # static caches; main keys are generated afterwards
    out["keygen_ms_median"] = {k: round(statistics.median(r[k] for r in kg_runs), 3) for k in kg_runs[0]}
    out["keygen_reps"] = args.keygen_reps
    kp, swap_map, _ = keygen(cc, L)
    sk, pk = kp.secretKey, kp.publicKey
    col, swap = rotation_plan(L)
    out["rotations"] = {"column_rotations": len(col), "column_rotation_offsets": col,
                        "row_swap": bool(swap), "row_swap_automorphism_index": ROW_SWAP_AUTOMORPHISM if swap else None,
                        "rotation_automorphism_indices": [cc.FindAutomorphismIndex(r) for r in col]}

    # ---- key sizes
    tag = sk.GetKeyTag()
    sizes = {
        "public_key_bytes": ser_len(pk),
        "relin_key_bytes": len(ofhe.SerializeEvalMultKeyString(ofhe.BINARY, tag)),
        "rotation_plus_rowswap_keys_bytes": len(ofhe.SerializeEvalAutomorphismKeyString(ofhe.BINARY, tag)),
        "n_automorphism_keys": len(cc.GetExistingEvalAutomorphismKeyIndices(tag)),
    }

    pts = {}
    for (a, b) in taus_ok + btaus_ok:
        pts.setdefault(a, const_pt(cc, a)); pts.setdefault(a + b, const_pt(cc, a + b))

    cases = build_cases(L, taus, btaus_ok, args.w_max, args.n_random, args.seed)
    T = {k: [] for k in ("encrypt_vector_ms", "encrypt_norm_ms", "evalmult_ct_ct_ms", "slot_sum_manual_ms",
                         "affine_Z_single_tau_ms", "decrypt_Z_test_only_ms", "online_per_pair_ms")}
    results, mism_ip, mism_z, mism_bit, rejected_cases = [], 0, 0, 0, []
    z_min, z_max, n_z0, n_eval = None, None, 0, 0
    ser_sizes_done = False
    for idx, case in enumerate(cases):
        q, x = case["q"], case["x"]
        try:
            validate_binary(q, L, "q"); validate_binary(x, L, "x")
            uq = guard1(q, args.w_max, "q"); ux = guard1(x, args.w_max, "x_i")
        except ValueError as e:
            rejected_cases.append({"case": case["name"], "reason": str(e)})
            continue
        t0 = time.perf_counter(); cq = encrypt_vec(cc, pk, q); t_eq = ms(t0)
        t0 = time.perf_counter(); cx = encrypt_vec(cc, pk, x); t_ex = ms(t0)
        t0 = time.perf_counter(); cqn = encrypt_norm(cc, pk, uq); t_nq = ms(t0)
        t0 = time.perf_counter(); cxn = encrypt_norm(cc, pk, ux); t_nx = ms(t0)
        t0 = time.perf_counter(); prod = cc.EvalMult(cq, cx); t_mul = ms(t0)
        t0 = time.perf_counter(); ip_ct, nrot, nswap = slot_sum_manual(cc, prod, L, swap_map); t_sum = ms(t0)
        if not ser_sizes_done:
            sizes.update({"ct_vector_fresh_bytes": ser_len(cq), "ct_norm_fresh_bytes": ser_len(cqn),
                          "ct_ip_after_sum_bytes": ser_len(ip_ct)})
        ip_dec = center_lift(int(decrypt_slots(cc, sk, ip_ct, 1)[0]), t)   # TEST ONLY
        if case["name"].startswith("row2_only") or case["name"].startswith("overlap_split"):
            # negative control: same sum WITHOUT the row-swap must miss the row-2 overlap
            acc = prod
            for r in col:
                acc = cc.EvalAdd(acc, cc.EvalRotate(acc, r))
            no_swap = center_lift(int(decrypt_slots(cc, sk, acc, 1)[0]), t)
            out.setdefault("row_swap_control", []).append(
                {"case": case["name"], "true_ip": int(np.logical_and(q, x).sum()),
                 "slot0_with_row_swap": ip_dec, "slot0_without_row_swap": no_swap})
        warm = idx >= args.warmup
        if warm:
            T["encrypt_vector_ms"] += [t_eq, t_ex]; T["encrypt_norm_ms"] += [t_nq, t_nx]
            T["evalmult_ct_ct_ms"].append(t_mul); T["slot_sum_manual_ms"].append(t_sum)
        case_taus = [tb for tb in case["taus"] if tb in taus_ok or tb in btaus_ok]
        for (a, b) in case_taus:
            inter, z_ref, bit_ref = plain_reference(q, x, a, b)
            if ip_dec != inter:
                mism_ip += 1
            t0 = time.perf_counter(); zc = affine_z(cc, ip_ct, cqn, cxn, a, b, pts); t_aff = ms(t0)
            t0 = time.perf_counter(); zs = decrypt_slots(cc, sk, zc, 1); t_dec = ms(t0)  # TEST ONLY
            if warm:
                T["affine_Z_single_tau_ms"].append(t_aff); T["decrypt_Z_test_only_ms"].append(t_dec)
                # online per pair = query encryption (vector + norm) + EvalMult + slot sum + affine (one tau);
                # DB encryption is offline, decryption is test-only (J1 uses Enc2Share instead)
                T["online_per_pair_ms"].append(t_eq + t_nq + t_mul + t_sum + t_aff)
            z_dec = center_lift(int(zs[0]), t)
            bit_dec = int(z_dec >= 0)
            if not ser_sizes_done:
                sizes["ct_Z_bytes"] = ser_len(zc)
                ser_sizes_done = True
            n_eval += 1
            if z_dec != z_ref:
                mism_z += 1
            if bit_dec != bit_ref:
                mism_bit += 1
            n_z0 += int(z_ref == 0)
            z_min = z_ref if z_min is None else min(z_min, z_ref)
            z_max = z_ref if z_max is None else max(z_max, z_ref)
            results.append({"case": case["name"], "tau": f"{a}/{b}", "q_w": uq, "x_w": ux, "ip": inter,
                            "Z_ref": z_ref, "Z_dec": z_dec, "bit_ref": bit_ref, "bit_dec": bit_dec,
                            "ip_dec": ip_dec})

    # ---- cross-check: OpenFHE built-in EvalSum on one dense vector
    cc2, _ = make_context(t)
    kp2 = cc2.KeyGen(); cc2.EvalMultKeyGen(kp2.secretKey); cc2.EvalSumKeyGen(kp2.secretKey)
    es_idx = sorted(cc2.GetExistingEvalAutomorphismKeyIndices(kp2.secretKey.GetKeyTag()))
    rng = np.random.default_rng(args.seed)
    v = np.zeros(RING_N, dtype=np.int64); v[:L] = rng.integers(0, 2, L)
    ct = cc2.Encrypt(kp2.publicKey, cc2.MakePackedPlaintext(v.tolist()))
    es_t = []
    for _ in range(max(5, args.keygen_reps)):
        t0 = time.perf_counter(); s = cc2.EvalSum(ct, RING_N); es_t.append(ms(t0))
    es_val = center_lift(int(decrypt_slots(cc2, kp2.secretKey, s, 1)[0]), t)
    out["evalsum_crosscheck"] = {
        "expected_sum": int(v.sum()), "decrypted_slot0": es_val, "match": es_val == center_lift(int(v.sum()), t),
        "evalsum_ms_median": round(statistics.median(es_t), 3),
        "evalsum_automorphism_key_indices": es_idx, "n_evalsum_keys": len(es_idx),
        "evalsum_keys_bytes": len(ofhe.SerializeEvalAutomorphismKeyString(ofhe.BINARY, kp2.secretKey.GetKeyTag())),
    }

    out["sizes"] = sizes
    out["timing_ms_median"] = {k: round(statistics.median(vs), 3) for k, vs in T.items() if vs}
    out["timing_ms_stats"] = {k: stats(vs) for k, vs in T.items() if vs}
    out["timing_n_samples"] = {k: len(vs) for k, vs in T.items()}
    out["exactness"] = {"cases": len(cases), "cases_rejected_by_guard1": rejected_cases,
                        "Z_evaluations": n_eval, "mismatch_ip": mism_ip, "mismatch_Z": mism_z,
                        "mismatch_bit": mism_bit, "Z_eq_0_count": n_z0, "Z_range": [z_min, z_max],
                        "signed_range_limit": (t - 1) // 2,
                        "taus_illustrative_used": [f"{a}/{b}" for a, b in taus_ok],
                        "taus_boundary_used": [f"{a}/{b}" for a, b in btaus_ok]}
    out["slot_leakage_check"] = slot_leakage_check(cc, sk, pk, swap_map, L, t, args)
    out["pairs"] = results
    out["checks"] = config_checks(out)
    ofhe.ClearEvalMultKeys(); cc.ClearEvalAutomorphismKeys(); ofhe.ClearEvalSumKeys()   # M4
    return out


def stats(vs):
    a = np.asarray(vs, dtype=float)
    return {"n": int(a.size), "median": round(float(np.median(a)), 3), "p95": round(float(np.percentile(a, 95)), 3),
            "mean": round(float(a.mean()), 3), "std": round(float(a.std(ddof=1)) if a.size > 1 else 0.0, 3),
            "min": round(float(a.min()), 3), "max": round(float(a.max()), 3)}


def slot_leakage_check(cc, sk, pk, swap_map, L, t, args):
    """P2: non-disjoint pair (<q,x> = 50, |q| = |x| = 80), tau = 1/2; count slot contents of [[Z]] per row."""
    rng = random.Random(args.seed + L)
    q, x = pair_from_counts(rng, L, 50, 80, 80)
    a, b = 1, 2
    inter, z_ref, _ = plain_reference(q, x, a, b)
    prod = cc.EvalMult(encrypt_vec(cc, pk, q), encrypt_vec(cc, pk, x))
    ip_ct, _, _ = slot_sum_manual(cc, prod, L, swap_map)
    pts = {a: const_pt(cc, a), a + b: const_pt(cc, a + b)}
    zc = affine_z(cc, ip_ct, encrypt_norm(cc, pk, int(q.sum())), encrypt_norm(cc, pk, int(x.sum())), a, b, pts)
    zs = [center_lift(int(v), t) for v in decrypt_slots(cc, sk, zc, RING_N)]     # TEST ONLY
    leak = (a + b) * inter
    row1, row2 = zs[1:ROW], zs[ROW:]
    return {
        "case": "non_disjoint_c50_u80_v80", "tau": f"{a}/{b}", "ip": inter, "Z_ref": z_ref, "slot0_Z": zs[0],
        "leak_value_(a+b)*ip": leak,
        "row1_slots_1_to_4095_equal_leak": sum(v == leak for v in row1), "row1_total": len(row1),
        "row2_slots_4096_to_8191_equal_leak": sum(v == leak for v in row2),
        "row2_slots_equal_0": sum(v == 0 for v in row2), "row2_total": len(row2),
        "slots_1_to_n_minus_1_equal_leak": sum(v == leak for v in zs[1:]), "slots_1_to_n_minus_1_total": RING_N - 1,
        "note": "Rotate-and-add replicates <q,x> into every slot it sums over (row 1 only for L=4096, both rows after "
                "the row-swap for L=8192); norms sit only in slot 0, so those slots of [[Z]] hold (a+b)<q,x>. "
                "Must be masked/removed before Enc2Share in J1 (see masking_experiment). Recorded only.",
    }


def config_checks(out):
    ex = out["exactness"]
    rs = out.get("row_swap_control", [])
    return {
        "zero_mismatch": ex["mismatch_ip"] == 0 and ex["mismatch_Z"] == 0 and ex["mismatch_bit"] == 0,
        "guard2_must_reject_all_rejected": all(g["rejected"] for g in out["guard2_must_reject"]),
        "row_swap_control_ok": all(r["slot0_with_row_swap"] == r["true_ip"] and r["slot0_without_row_swap"] != r["true_ip"]
                                   for r in rs) and (out["L"] <= ROW or len(rs) == 2),
        "evalsum_crosscheck_ok": bool(out["evalsum_crosscheck"]["match"]),
        "slot_leak_slot0_ok": out["slot_leakage_check"]["slot0_Z"] == out["slot_leakage_check"]["Z_ref"],
    }


# ----------------------------------------------------------------------------- P1 masking experiment
def masking_experiment(L, t, depth, taus, reps, seed):
    """
    Decrypt-success counts (out of `reps` fresh encryptions) for ways of removing the slot 1..n-1 leak from [[Z]]:
      unmasked            Z                                 (control; only slot 0 checked)
      ip_x_e0_then_affine (ip * e0) then (a+b)*. - a(...)   (e0 = one-hot plaintext)
      ip_x_fused          ip * ((a+b) e0) - a(...)
      Z_x_e0              Z * e0
      Z_plus_rmask        Z + [0, r_1, ..., r_{n-1}]        (plaintext additive mask, r uniform in Z_t; EvalAdd)
    Success = slot 0 equals Z_ref AND every other slot equals its expected value (0 for e0 variants,
    r_j + (a+b)<q,x> or r_j for the additive mask). This is a noise test only; it is NOT an Enc2Share design.
    """
    cc, _ = make_context(t, depth=depth)
    kp = cc.KeyGen(); cc.EvalMultKeyGen(kp.secretKey)
    col, swap = rotation_plan(L)
    cc.EvalRotateKeyGen(kp.secretKey, col)
    swap_map = cc.EvalAutomorphismKeyGen(kp.secretKey, [ROW_SWAP_AUTOMORPHISM]) if swap else None
    sk, pk = kp.secretKey, kp.publicKey
    rng = random.Random(seed * 7 + L + t + depth)
    nrng = np.random.default_rng(seed + L + t + depth)
    e0 = [1] + [0] * (RING_N - 1)
    pt_e0 = cc.MakePackedPlaintext(e0)
    res = {"L": L, "t": t, "depth": depth, "log2_q": round(math.log2(int(cc.GetModulus())), 3), "reps": reps,
           "ct_fresh_bytes": None, "by_tau": []}
    for (a, b) in taus:
        ok_g, why = guard2(a, b, t, 500)
        if not ok_g:
            raise ValueError(why)
        pts = {a: const_pt(cc, a), a + b: const_pt(cc, a + b)}
        pt_fused = cc.MakePackedPlaintext([a + b] + [0] * (RING_N - 1))
        counts = {k: 0 for k in ("unmasked", "ip_x_e0_then_affine", "ip_x_fused", "Z_x_e0", "Z_plus_rmask")}
        for rep in range(reps):
            # non-disjoint pair, so slots 1..n-1 really carry (a+b)<q,x> before masking
            q, x = pair_from_counts(rng, L, 50, 80, 80)
            inter, z_ref, _ = plain_reference(q, x, a, b)
            cq, cx = encrypt_vec(cc, pk, q), encrypt_vec(cc, pk, x)
            if res["ct_fresh_bytes"] is None:
                res["ct_fresh_bytes"] = ser_len(cq)
            cqn, cxn = encrypt_norm(cc, pk, int(q.sum())), encrypt_norm(cc, pk, int(x.sum()))
            ip_ct, _, _ = slot_sum_manual(cc, cc.EvalMult(cq, cx), L, swap_map)
            ns = cc.EvalAdd(cqn, cxn)
            z = cc.EvalSub(cc.EvalMult(ip_ct, pts[a + b]), cc.EvalMult(ns, pts[a]))
            zero_rest = [z_ref] + [0] * (RING_N - 1)
            leak_rest = [z_ref] + [(a + b) * inter if (j < ROW or swap) else 0 for j in range(1, RING_N)]

            def dec_all(ct):
                return [center_lift(int(v), t) for v in decrypt_slots(cc, sk, ct, RING_N)]

            counts["unmasked"] += int(dec_all(z) == leak_rest)
            v1 = cc.EvalSub(cc.EvalMult(cc.EvalMult(ip_ct, pt_e0), pts[a + b]), cc.EvalMult(ns, pts[a]))
            counts["ip_x_e0_then_affine"] += int(dec_all(v1) == zero_rest)
            v2 = cc.EvalSub(cc.EvalMult(ip_ct, pt_fused), cc.EvalMult(ns, pts[a]))
            counts["ip_x_fused"] += int(dec_all(v2) == zero_rest)
            v3 = cc.EvalMult(z, pt_e0)
            counts["Z_x_e0"] += int(dec_all(v3) == zero_rest)
            r = [0] + [int(u) for u in nrng.integers(0, t, RING_N - 1)]
            v4 = cc.EvalAdd(z, cc.MakePackedPlaintext([center_lift(u, t) for u in r]))
            expect = [center_lift(lr + rr, t) for lr, rr in zip(leak_rest, r)]
            counts["Z_plus_rmask"] += int(dec_all(v4) == expect)
        res["by_tau"].append({"tau": f"{a}/{b}", "success": counts})
    ofhe.ClearEvalMultKeys(); cc.ClearEvalAutomorphismKeys()
    return res


def guard1_selftest(L, w_max):
    res = []
    for name, vec in (("empty_q", np.zeros(L, dtype=np.int64)),
                      ("overweight_q", np.r_[np.ones(w_max + 1, dtype=np.int64), np.zeros(L - w_max - 1, dtype=np.int64)])):
        try:
            guard1(vec, w_max, "q"); res.append({"test": name, "rejected": False})
        except ValueError as e:
            res.append({"test": name, "rejected": True, "reason": str(e)})
    bad = np.zeros(L, dtype=np.int64); bad[0] = 2
    try:
        validate_binary(bad, L, "q"); res.append({"test": "non_binary_q", "rejected": False})
    except ValueError as e:
        res.append({"test": "non_binary_q", "rejected": True, "reason": str(e)})
    for tt in (65536, 65539, 12289):
        try:
            validate_plain_modulus(tt); res.append({"test": f"bad_t_{tt}", "rejected": False})
        except ValueError as e:
            res.append({"test": f"bad_t_{tt}", "rejected": True, "reason": str(e)})
    return res


def write_md(path, js):
    L_ = []
    p = L_.append
    p(f"# OpenFHE BFV feasibility — {DATA_LABEL} (OFHE1 v2, {js['date']})\n")
    p("Script: `experiments/scripts/openfhe_bfv_feasibility_v2.py` (v2; v1 results in `openfhe_feasibility_SYNTHETIC_2026-11-25/`). Data: **SYNTHETIC** deterministic vectors (seed "
      f"{js['args']['seed']}); not WP4, no REAL data, no carrier matrix. Z decrypted only in this test harness.\n")
    e = js["environment"]
    p(f"Environment: {e['cpu']}, {e['logical_cpus']} logical CPUs, OMP_NUM_THREADS={e['OMP_NUM_THREADS']}, "
      f"{e['os']}, Python {e['python']}, openfhe-python {e['openfhe_python']}, numpy {e['numpy']}.\n")
    p("## Parameters and rotations\n")
    p("| L | t | n | log2 q | security | column rotations | row-swap | automorphism keys | relin key | rot+swap keys |")
    p("|---|---|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        r, s, pr = c["rotations"], c["sizes"], c["params"]
        p(f"| {c['L']} | {c['t']} | {pr['ring_dimension_n']} | {pr['log2_q']} | {pr['security_level']} | {r['column_rotations']} | "
          f"{'yes (aut. ' + str(r['row_swap_automorphism_index']) + ')' if r['row_swap'] else 'no'} | {s['n_automorphism_keys']} | "
          f"{s['relin_key_bytes']/1024:.1f} KiB | {s['rotation_plus_rowswap_keys_bytes']/1024/1024:.2f} MiB |")
    p("\n## Exactness (encrypted vs plaintext set-operation reference)\n")
    p("| L | t | cases | Z evaluations | mismatch ⟨q,x⟩ | mismatch Z | mismatch bit | Z = 0 pairs | Z range | ±(t−1)/2 |")
    p("|---|---|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        x = c["exactness"]
        p(f"| {c['L']} | {c['t']} | {x['cases']} | {x['Z_evaluations']} | {x['mismatch_ip']} | {x['mismatch_Z']} | "
          f"{x['mismatch_bit']} | {x['Z_eq_0_count']} | [{x['Z_range'][0]}, {x['Z_range'][1]}] | ±{x['signed_range_limit']} |")
    p("\n## Guard 2 (proactive, before encryption; w = w_max)\n")
    for c in js["configs"]:
        acc = [g["tau"] for g in c["guard2_checks"] if g["ok"]]
        rej = [g["tau"] for g in c["guard2_checks"] if not g["ok"]]
        mr = ", ".join(f"{g['tau']}: {'rejected' if g['rejected'] else 'NOT REJECTED'}" for g in c["guard2_must_reject"])
        p(f"- L={c['L']}, t={c['t']}: accepted {acc}; rejected {rej}; must-reject tests → {mr}")
    p("\n## Timing (ms; separate timer per operation, after warmup) — median / p95 / mean ± std\n")
    keys = ["encrypt_vector_ms", "encrypt_norm_ms", "evalmult_ct_ct_ms", "slot_sum_manual_ms",
            "affine_Z_single_tau_ms", "decrypt_Z_test_only_ms", "online_per_pair_ms"]
    p("| L | t | operation | n | median | p95 | mean | std |")
    p("|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        for k in keys:
            st = c["timing_ms_stats"][k]
            p(f"| {c['L']} | {c['t']} | {k.replace('_ms', '')} | {st['n']} | {st['median']} | {st['p95']} | {st['mean']} | {st['std']} |")
    p("\nOnline per pair = encrypt query vector + query norm + EvalMult + slot sum + affine Z (one τ); DB encryption is offline; "
      "decryption is test-only.\n")
    p("| L | t | keygen pk/sk | relin key | 12 rot keys | row-swap key | EvalSum (built-in) |")
    p("|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        kg = c["keygen_ms_median"]
        p(f"| {c['L']} | {c['t']} | {kg['keygen_pk_sk_ms']} | {kg['relin_key_ms']} | {kg['rotation_keys_12_ms']} | "
          f"{kg.get('row_swap_key_ms', '—')} | {c['evalsum_crosscheck']['evalsum_ms_median']} |")
    p(f"\n(keygen: median of {js['configs'][0]['keygen_reps']} repetitions)\n")
    p("## Sizes (binary serialisation)\n")
    p("| L | t | ct vector | ct norm | ct per patient (vector + norm) | ct Z | public key |")
    p("|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        s = c["sizes"]
        p(f"| {c['L']} | {c['t']} | {s['ct_vector_fresh_bytes']/1024:.1f} KiB | {s['ct_norm_fresh_bytes']/1024:.1f} KiB | "
          f"{(s['ct_vector_fresh_bytes']+s['ct_norm_fresh_bytes'])/1024:.1f} KiB | {s['ct_Z_bytes']/1024:.1f} KiB | {s['public_key_bytes']/1024:.1f} KiB |")
    p("\n## Row-swap negative control (L = 8192)\n")
    for c in js["configs"]:
        for r in c.get("row_swap_control", []):
            p(f"- t={c['t']}, {r['case']}: true ⟨q,x⟩={r['true_ip']}, slot 0 with row-swap={r['slot0_with_row_swap']}, without={r['slot0_without_row_swap']}")
    p("\n## Slot leakage (P2: non-disjoint pair, τ = 1/2)\n")
    p("| L | t | ⟨q,x⟩ | leak value (a+b)⟨q,x⟩ | row 1 slots 1..4095 = leak | row 2 slots = leak | row 2 slots = 0 | slots 1..n−1 = leak |")
    p("|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        sl = c["slot_leakage_check"]
        p(f"| {c['L']} | {c['t']} | {sl['ip']} | {sl['leak_value_(a+b)*ip']} | {sl['row1_slots_1_to_4095_equal_leak']}/{sl['row1_total']} | "
          f"{sl['row2_slots_4096_to_8191_equal_leak']}/{sl['row2_total']} | {sl['row2_slots_equal_0']}/{sl['row2_total']} | "
          f"{sl['slots_1_to_n_minus_1_equal_leak']}/{sl['slots_1_to_n_minus_1_total']} |")
    p(f"\n{js['configs'][0]['slot_leakage_check']['note']}\n")
    p("## Masking experiment (P1; decrypt success out of reps, fresh encryption each rep; noise test only, not an Enc2Share design)\n")
    p("| L | t | depth | log2 q | ct fresh | τ | unmasked (control) | (ip×e₀) then affine | ip×((a+b)e₀) fused | Z×e₀ | Z + additive mask |")
    p("|---|---|---|---|---|---|---|---|---|---|---|")
    for m in js["masking_experiment"]:
        for bt in m["by_tau"]:
            sc = bt["success"]
            p(f"| {m['L']} | {m['t']} | {m['depth']} | {m['log2_q']} | {m['ct_fresh_bytes']/1024:.1f} KiB | {bt['tau']} | "
              f"{sc['unmasked']}/{m['reps']} | {sc['ip_x_e0_then_affine']}/{m['reps']} | {sc['ip_x_fused']}/{m['reps']} | "
              f"{sc['Z_x_e0']}/{m['reps']} | {sc['Z_plus_rmask']}/{m['reps']} |")
    p("\n## EvalSum cross-check (OpenFHE built-in)\n")
    for c in js["configs"]:
        es = c["evalsum_crosscheck"]
        p(f"- L={c['L']}, t={c['t']}: match={es['match']}, {es['n_evalsum_keys']} automorphism keys "
          f"({es['evalsum_keys_bytes']/1024/1024:.2f} MiB)")
    p("\n## Guard 1 / input self-tests\n")
    for g in js["guard1_selftest"]:
        p(f"- {g['test']}: {'rejected' if g['rejected'] else 'NOT REJECTED'}")
    p("\n## Automatic checks (all feed the exit code)\n")
    for k, v in js["overall_checks"].items():
        p(f"- {k}: {'PASS' if v else 'FAIL'}")
    p(f"\nExit code: {js['exit_code']}")
    Path(path).write_text("\n".join(L_) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plain-modulus", type=int, nargs="+", default=[65537, 1032193])
    ap.add_argument("--L", type=int, nargs="+", default=[4096, 8192])
    ap.add_argument("--w-max", type=int, default=500)
    ap.add_argument("--taus", nargs="+", default=["1/2", "1/3", "1/5", "1/20"],
                    help="illustrative thresholds only (not clinical); any tau failing Guard 2 aborts the run")
    ap.add_argument("--boundary-taus", nargs="+",
                    default=["1/1", "1/66", "32/33", "1/1033", "516/517"],
                    help="optional stress taus near the Guard 2 limit; kept per t only if Guard 2 accepts them (recorded)")
    ap.add_argument("--must-reject", nargs="+",
                    default=["1/1034@1032193", "517/518@1032193", "1/100@65537", "1/67@65537", "33/34@65537", "2/4@*", "3/2@*", "0/1@*"],
                    help="a/b@t (or @*) that Guard 2 must reject")
    ap.add_argument("--n-random", type=int, default=100)
    ap.add_argument("--keygen-reps", type=int, default=5)
    ap.add_argument("--warmup", type=int, default=3)
    ap.add_argument("--mask-reps", type=int, default=20)
    ap.add_argument("--mask-depths", type=int, nargs="+", default=[1, 2])
    ap.add_argument("--seed", type=int, default=20261125)
    ap.add_argument("--out-dir", default=str(REPO / "experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25"))
    ap.add_argument("--tag", default="v2_2026-11-25")
    args = ap.parse_args()
    if args.w_max < 1:
        raise ValueError("--w-max must be >= 1")
    taus = [parse_tau(s) for s in args.taus]
    btaus = [parse_tau(s) for s in args.boundary_taus]

    js = {"data_label": DATA_LABEL, "date": "2026-11-25", "version": "v2",
          "brief": "OFHE1 follow-up after review REV9 (P1, P2, P3, P5)",
          "args": vars(args), "environment": env_metadata(),
          "guard1_selftest": guard1_selftest(max(args.L), args.w_max), "configs": [], "masking_experiment": []}
    for L in args.L:
        for t in args.plain_modulus:
            t0 = time.perf_counter()
            cfg = run_config(L, t, args, taus, btaus)
            cfg["wall_s"] = round(time.perf_counter() - t0, 2)
            js["configs"].append(cfg)
            x, sl = cfg["exactness"], cfg["slot_leakage_check"]
            print(f"L={L} t={t} n={cfg['params']['ring_dimension_n']} log2q={cfg['params']['log2_q']} "
                  f"rot={cfg['rotations']['column_rotations']} swap={cfg['rotations']['row_swap']} "
                  f"evals={x['Z_evaluations']} mism ip/Z/bit={x['mismatch_ip']}/{x['mismatch_Z']}/{x['mismatch_bit']} "
                  f"Z_range={x['Z_range']} Z0={x['Z_eq_0_count']} online_med={cfg['timing_ms_stats']['online_per_pair_ms']['median']}ms "
                  f"p95={cfg['timing_ms_stats']['online_per_pair_ms']['p95']}ms wall={cfg['wall_s']}s", flush=True)
            print(f"   slot leak (ip={sl['ip']}): row1 {sl['row1_slots_1_to_4095_equal_leak']}/{sl['row1_total']}, "
                  f"row2 {sl['row2_slots_4096_to_8191_equal_leak']}/{sl['row2_total']}, total "
                  f"{sl['slots_1_to_n_minus_1_equal_leak']}/{sl['slots_1_to_n_minus_1_total']}")
            print(f"   checks: {cfg['checks']}")
    mask_taus = {65537: [(1, 2), (1, 66)], 1032193: [(1, 2), (1, 1033)]}
    for L in args.L:
        for t in args.plain_modulus:
            for depth in args.mask_depths:
                m = masking_experiment(L, t, depth, mask_taus.get(t, [(1, 2)]), args.mask_reps, args.seed)
                js["masking_experiment"].append(m)
                print(f"mask L={L} t={t} depth={depth} log2q={m['log2_q']} ct={m['ct_fresh_bytes']/1024:.1f}KiB: " +
                      "; ".join(f"{bt['tau']} " + ", ".join(f"{k}={v}/{m['reps']}" for k, v in bt["success"].items())
                                for bt in m["by_tau"]), flush=True)
    for g in js["guard1_selftest"]:
        print(f"selftest {g['test']}: {'REJECTED' if g['rejected'] else 'NOT REJECTED'}")
    overall = {
        "zero_mismatch_all_configs": all(c["checks"]["zero_mismatch"] for c in js["configs"]),
        "guard1_selftest_all_rejected": all(g["rejected"] for g in js["guard1_selftest"]),
        "guard2_must_reject_all_rejected": all(c["checks"]["guard2_must_reject_all_rejected"] for c in js["configs"]),
        "row_swap_control_ok": all(c["checks"]["row_swap_control_ok"] for c in js["configs"]),
        "evalsum_crosscheck_ok": all(c["checks"]["evalsum_crosscheck_ok"] for c in js["configs"]),
        "slot_leak_slot0_ok": all(c["checks"]["slot_leak_slot0_ok"] for c in js["configs"]),
        "masking_unmasked_control_all_ok": all(bt["success"]["unmasked"] == m["reps"]
                                               for m in js["masking_experiment"] for bt in m["by_tau"]),
    }
    js["overall_checks"] = overall
    js["exit_code"] = 0 if all(overall.values()) else 1
    od = Path(args.out_dir); od.mkdir(parents=True, exist_ok=True)
    jp = od / f"openfhe_bfv_feasibility_{DATA_LABEL}_{args.tag}.json"
    jp.write_text(json.dumps(js, indent=1, default=str))
    write_md(od / f"openfhe_bfv_feasibility_{DATA_LABEL}_{args.tag}.md", js)
    print(f"overall checks: {overall}")
    print(f"wrote {os.path.relpath(jp, REPO)}; exit code {js['exit_code']}")
    return js["exit_code"]


if __name__ == "__main__":
    sys.exit(main())
