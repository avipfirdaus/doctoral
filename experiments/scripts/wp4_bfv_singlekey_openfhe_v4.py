#!/usr/bin/env python3
"""
wp4_bfv_singlekey_openfhe_v4.py — WP4: single-key BFV (C1 scope) in OpenFHE on REAL 1000G chr22 carrier vectors
with a SYNTHETIC ClinVar spike-in (PLA2G6, M = 4, m = 2, p = 1.0, seed 0), plus SYNTHETIC edge vectors.

Brief: research_management/task_specs/WP4_bfv_singlekey_openfhe_REAL.md (2026-12-06).
v2 (2026-12-06): a tau that appears twice in the locked list (EAS L=8192 t=65537: Youden 1/66 = Guard-2 boundary 1/66)
is now evaluated once with merged roles; v1 counted those pairs twice (exit code 1 on all_pairs_evaluated and on the
WP4a cross-check; 0 Z/bit mismatches). v1 outputs are archived under _archive/experiments/results/.
v3 (2026-12-06, @avip via coordinator: "everything recorded, including raw data"): streams gzip CSVs of every raw
sample - timing (each timed operation incl. warm-up and keygen reps), per pair x tau values (Z plaintext, Z decrypted,
bits BFV / plaintext / Fraction), every SYNTHETIC test evaluation - plus per-config resources (peak RSS VmHWM after
clear_refs, ru_maxrss, CPU time, /proc/meminfo swap/RAM, loadavg) and machine info. Computation is unchanged from v2.
v4 (2026-12-06, PATCH26 after review REV26, internal_review/reviews/review_WP4_bfv_singlekey_v1_2026-12-06.md):
  M1 test queries/pairs are labelled "REAL bg + SYNTHETIC spike-in" (every test query is a SYNTHETIC case on REAL bg);
  M2 Guard-2 table: a tau is "locked" per t (set built from tau_list for that t), no cross-t dedup;
  M3 Python slot conversion (center lift -> list) is vectorised and timed apart; query_encrypt / db_encrypt = library
     MakePackedPlaintext + Encrypt; binary check = library ops only (r is drawn signed, converted outside the timer);
  M4 --strict-policy / --w-min > 1 / --w-min auto never crash; queries are validated against Guard 1 (1..w_max) only,
     the policy decides w_min on the DECRYPTED |q| per tau; all pairs are still evaluated for exactness (TEST ONLY) and
     the released answers are counted separately; encrypted |q| = 0 and |q| = w_max + 1 added to the malicious tests;
  m2 noise probe also at the largest-scalar boundary tau (516/1547, 32/97) and on the gamma of a dense malicious query,
     against PLAINTEXT expected slot vectors (step 0 checked); m3 n_nonzero_gamma computed, dead argument removed,
     --extra-taus with a t outside --plain-modulus rejected; m5 warm-up for query/policy/db encryption, machine
     conditions in the limitations; m7 all n slots of every gamma checked against the plaintext gamma (TEST ONLY).
  v3 script is kept unchanged (experiments/scripts/wp4_bfv_singlekey_openfhe.py).
Inputs: data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/ (manifest_SYNTHETIC.json, X_*.npy, rows_*.tsv,
reserved_cols_*.tsv, pairs_test_seed0_*.tsv) and the WP1b locus metadata data/processed/wp1b_carrier_REAL_2026-12-01/.
Inputs are only read; their SHA-256 is checked against the manifests before and after the run.

What is evaluated (per tier x L x t):
  Cloud   : [[q]] (one ciphertext, n = 8192 slots), [[x_i]] and the offline broadcast [[|x_i|]] = [|x_i|]*L + [0]*(n-L).
            [[|q|]] is RECOMPUTED from [[q]] (the clinician sends no norm), [[c_i]] = slot-sum([[q]] * [[x_i]]),
            [[Z_i]] = (a+b)[[c_i]] - a([[|q|]] + [[|x_i|]]), multiplicative depth 1.
            Slot sum: EvalRotate(+2^k, k = 0..11) and, iff L = 8192, EvalAutomorphism(16383) (row swap);
            both_rows = (L == 8192) for all three terms of Z.
  Policy  : (Q30) k = 3 random binary checks gamma = sum_j (r_j q_j)(q_j - m_j), evaluated as (r.q).(q - m) and summed
            over all n slots; m_j = 0 on UNUSED reserved slots and on every j >= L (manifest). w_min <= |q| <= w_max.
            Strict mode a*w_min > b is optional (--strict-policy); by default only its effect is reported.
  Key holder (the hospital, single key; C1): decrypts |q| and gamma (policy), and Z_i (TEST ONLY here: in C1 it releases
            only the bit; in J1 Z_i is never decrypted, Enc2Share + MPC instead).
C1 has no slot masking: with the aligned layout every used slot of [[Z]] holds a copy of Z (which the key holder sees
anyway). J1 MUST mask all of R_t before Enc2Share (OFHE1 v2, CLAUDE.md 2026-11-25).

Requirements covered (review_math_code_v1 "sebelum WP4", review_OFHE1 v1 + REV9 recheck N1/N2):
  * --plain-modulus with t validated as odd prime, t = 1 mod 2n; Guard 2 max(a*min(2w,L), (b-a)w) <= (t-1)/2 and
    reduced a/b in (0,1], validated for EVERY (L, t, tau) in main() before any encryption (fail-fast, N2).
  * .npy loader + locus metadata (CHROM, POS, REF, ALT, carrier_allele) + required --data-label + w_max from args;
    binary validation, 1 <= L <= 8192, Guard 1 on every record and query (rejected, never mutated).
  * Plaintext reference from set operations (& / |) and Fraction; center_lift on every decryption.
  * Encrypted boundary tests Z = 0, -1, +1, Guard-2 extremes with SYNTHETIC |q| = |x_i| = 500 edge vectors, row-2 bits,
    row-swap negative control, -a|q| layout control; forced wrap-around demo for the negative controls (--force-wrap-demo).
  * Timers: query_encrypt_ms (1 per query) separate from server_eval_per_pair_ms (1 sample per UNIQUE pair, N1),
    keygen repeated after a warm-up, median/p95/mean/std, ciphertext sizes (vector, norm, per patient, query, Z, gamma),
    key sizes, script sha256, library versions, CPU; empirical noise headroom (repeated x2 until decryption fails).
  * Static OpenFHE key caches cleared after every configuration. All checks feed the exit code.

Run (repo root, project venv outside the repo, single thread):
  OMP_NUM_THREADS=1 ~/.venvs/doctoral-openfhe/bin/python -I experiments/scripts/wp4_bfv_singlekey_openfhe_v4.py \
      --data-label SYNTHETIC_spikein_REAL_bg --tiers JPT EAS ALL --force-wrap-demo
"""
import argparse
import csv
import datetime
import gzip
import hashlib
import json
import math
import os
import platform
import resource
import statistics
import sys
import time
from fractions import Fraction
from math import gcd
from pathlib import Path

import numpy as np
import openfhe as ofhe

REPO = Path(__file__).resolve().parents[2]
RING_N = 8192
ROW = RING_N // 2
ROW_SWAP_AUTOMORPHISM = 2 * RING_N - 1
DATA_LABELS = ("REAL", "SYNTHETIC", "SYNTHETIC_spikein_REAL_bg")
WP4A_DIR = "data/processed/wp4a_spikein_SYNTHETIC_2026-12-06"
WP1B_DIR = "data/processed/wp1b_carrier_REAL_2026-12-01"
WP4A_TAU_RUNS = ("experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06/"
                 "wp4a_tau_runs_SYNTHETIC_spikein_REAL_bg.csv")
CONFIG_NAME = "PLA2G6_M4_m2_p100"
# Locked (a, b) list, Q49 (2026-12-06): Youden columns from the manifest + Guard 2 boundary + negative controls (+ 33/98).
BOUNDARY = {1032193: [(516, 1547), (1, 1033)], 65537: [(32, 97), (1, 66)]}
NEGATIVE = {1032193: [(517, 1549), (1, 1034)], 65537: [(33, 100), (1, 67), (33, 98)]}
MANIFEST_ROLES_MAIN = {1032193: ["operational_Youden_seed0_calibrated", "representative_Youden_median_over_seeds"],
                       65537: ["t65537_Youden_seed0_calibrated"]}
MANIFEST_ROLES_EXTRA = {1032193: ["operational_F1_seed0_calibrated", "representative_F1_median_over_seeds",
                                  "stress_largest_b_selected"], 65537: []}


# ============================================================================ raw-data sink (v3)
RAW_COLS = {
    "timing": ["tier", "L", "t", "operation", "a", "b", "query_row", "record_row", "pair_index", "rep", "warmup", "ms"],
    "pairs": ["tier", "L", "t", "a", "b", "is_primary_tau", "pair_index", "query_row", "record_row", "is_positive_SYNTHETIC",
              "inter_plain", "q_weight", "x_weight", "union_plain", "ip_decrypted", "Z_plain", "Z_decrypted",
              "bit_bfv", "bit_plain_Z", "bit_plain_fraction", "Z_match", "bit_match_Z", "bit_match_fraction",
              "query_accepted_for_tau", "released_bit"],
    "synthetic": ["tier", "L", "t", "test", "case", "a", "b", "rep", "q_weight", "x_weight", "inter", "union",
                  "Z_plain", "Z_decrypted", "bit_dec", "bit_plain_Z", "bit_plain_fraction", "q_norm_decrypted",
                  "gamma_decrypted", "gamma_expected", "policy_accepted", "policy_reasons"],
}


class RawSink:
    """Streams every raw sample to gzip CSV during the run (keeps the process RSS free of the raw data)."""

    def __init__(self, od, stem):
        self.paths, self.fh, self.w, self.rows, self.ctx = {}, {}, {}, {}, {}
        for k, cols in RAW_COLS.items():
            path = od / f"{stem}_raw_{k}.csv.gz"
            self.paths[k] = path
            self.fh[k] = gzip.open(path, "wt", newline="", compresslevel=6)
            self.w[k] = csv.writer(self.fh[k])
            self.w[k].writerow(cols)
            self.rows[k] = 0

    def put(self, kind, **kv):
        row = {**self.ctx, **kv}
        self.w[kind].writerow([row.get(c, "") for c in RAW_COLS[kind]])
        self.rows[kind] += 1

    def close(self):
        for f in self.fh.values():
            f.close()


RAW = None


def raw(kind, **kv):
    if RAW is not None:
        RAW.put(kind, **kv)


def timing_raw(op, ms_val, **kv):
    raw("timing", operation=op, ms=round(ms_val, 6), **kv)


def proc_status():
    out = {}
    try:
        for line in open("/proc/self/status"):
            if line.startswith(("VmHWM", "VmRSS")):
                k, v = line.split(":", 1)
                out[k + "_kib"] = int(v.split()[0])
    except OSError:
        pass
    return out


def reset_peak_rss():
    """Linux: writing 5 to /proc/self/clear_refs resets VmHWM to the current RSS."""
    try:
        with open("/proc/self/clear_refs", "w") as fh:
            fh.write("5")
        return True
    except OSError:
        return False


def meminfo():
    out = {}
    try:
        for line in open("/proc/meminfo"):
            k, v = line.split(":", 1)
            if k in ("MemTotal", "MemFree", "MemAvailable", "SwapTotal", "SwapFree", "Cached"):
                out[k + "_kib"] = int(v.split()[0])
    except OSError:
        pass
    try:
        out["loadavg_1_5_15"] = open("/proc/loadavg").read().split()[:3]
    except OSError:
        pass
    return out


# ============================================================================ guards and validation
def is_prime(m):
    if m < 2:
        return False
    if m % 2 == 0:
        return m == 2
    return all(m % d for d in range(3, math.isqrt(m) + 1, 2))


def validate_plain_modulus(t, n=RING_N):
    if t % 2 == 0 or not is_prime(t):
        raise ValueError(f"plain modulus t={t} must be an odd prime")
    if t % (2 * n) != 1:
        raise ValueError(f"plain modulus t={t} must satisfy t = 1 mod 2n = {2 * n} (packed SIMD encoding)")


def guard2(a, b, t, w, L):
    """Guard 2 (CLAUDE.md §3A, corrected 2026-11-24; review_math_code_v1 K2 form with min(2w, L)). Returns (ok, reason)."""
    if not (isinstance(a, int) and isinstance(b, int)) or a <= 0 or b <= 0:
        return False, f"a/b={a}/{b}: a and b must be positive integers"
    if a > b:
        return False, f"a/b={a}/{b}: tau must lie in (0,1]"
    if gcd(a, b) != 1:
        return False, f"a/b={a}/{b}: not reduced (gcd={gcd(a, b)})"
    half = (t - 1) // 2
    lo, hi = a * min(2 * w, L), (b - a) * w
    if max(lo, hi) > half:
        side = "a-side (2aw)" if lo > half and hi <= half else ("(b-a)w side" if hi > half and lo <= half else "both sides")
        return False, f"a/b={a}/{b}, w={w}: max({lo}, {hi}) > (t-1)/2={half} (t={t}), {side}"
    return True, f"a/b={a}/{b}, w={w}: max({lo}, {hi}) <= (t-1)/2={half}"


def guard1(w, w_min, w_max, who):
    if w < max(1, w_min):
        raise ValueError(f"Guard 1/policy: |{who}| = {w} < max(1, w_min={w_min})")
    if w > w_max:
        raise ValueError(f"Guard 1/policy: |{who}| = {w} > w_max = {w_max}")
    return w


def center_lift(v, t):
    v %= t
    return v - t if v > (t - 1) // 2 else v


def plain_reference(q, x, a, b):
    """Independent reference from set operations and Fraction (not from the TSV)."""
    inter = int(np.logical_and(q, x).sum())
    union = int(np.logical_or(q, x).sum())
    u, v = int(q.sum()), int(x.sum())
    z = (a + b) * inter - a * (u + v)
    bit_fraction = int(Fraction(inter, union) >= Fraction(a, b))
    bit_z = int(z >= 0)
    if bit_fraction != bit_z:
        raise RuntimeError("division-free identity violated (impossible under Guard 1)")
    return inter, union, z, bit_z, bit_fraction


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_tsv(path):
    with open(path) as fh:
        rows = [r for r in csv.reader(fh, delimiter="\t") if r and not r[0].startswith("#")]
    return [dict(zip(rows[0], r)) for r in rows[1:]]


# ============================================================================ data loading
def load_inputs(manifest, tier, L, args):
    tag = f"{tier}_L{L}"
    check_L(L)
    f = manifest["files"][tag]
    checks = {}
    for k in ("npy", "rows_tsv", "reserved_cols_tsv", "pairs_test_tsv"):
        got = sha256(REPO / f[k])
        if got != f[k + "_sha256"]:
            raise RuntimeError(f"{tag}: sha256 mismatch for {f[k]}")
        checks[f[k]] = got
    X = np.load(REPO / f["npy"])
    if X.ndim != 2 or X.shape[1] != L or f["L"] != L:
        raise ValueError(f"{tag}: matrix shape {X.shape} does not match L={L}")
    if not np.isin(X, (0, 1)).all():
        raise ValueError(f"{tag}: matrix is not binary")
    X = X.astype(np.int64)
    w = X.sum(1)
    if w.min() < 1 or w.max() > args.w_max:
        raise ValueError(f"{tag}: Guard 1 violated by an indexed record (|x_i| in [{w.min()}, {w.max()}]); not mutating data")
    rows = read_tsv(REPO / f["rows_tsv"])
    if len(rows) != X.shape[0] or any(int(r["matrix_row"]) != i or int(r["weight"]) != w[i] for i, r in enumerate(rows)):
        raise RuntimeError(f"{tag}: rows TSV inconsistent with the matrix")
    Lbg, M = f["L_background"], f["M"]
    # ---- m_j over the n slots, from the manifest ranges; cross-checked against reserved_cols TSV
    m = np.full(RING_N, -1, dtype=np.int64)
    for val_key, val in (("m_j=1", 1), ("m_j=0", 0)):
        for lo, hi, _ in manifest["m_j"][tag][val_key]:
            if (m[lo:hi] != -1).any():
                raise RuntimeError(f"{tag}: overlapping m_j ranges")
            m[lo:hi] = val
    if (m == -1).any():
        raise RuntimeError(f"{tag}: m_j ranges do not cover [0, n)")
    res = read_tsv(REPO / f["reserved_cols_tsv"])
    for r in res:
        if int(r["m_j"]) != m[int(r["col"])]:
            raise RuntimeError(f"{tag}: reserved_cols m_j disagrees with manifest at col {r['col']}")
    if int(m[:L].sum()) != Lbg + M or m[L:].any():
        raise RuntimeError(f"{tag}: m_j count mismatch")
    if X[:, (m[:L] == 0)].any():
        raise RuntimeError(f"{tag}: a record has a carrier bit on an UNUSED reserved column")
    # ---- locus metadata (WP1b panel for background columns, reserved_cols for signature columns)
    panel = read_tsv(REPO / WP1B_DIR / f"panel_{tier}_L{L}_REAL.tsv")
    if len(panel) != L:
        raise RuntimeError(f"{tag}: panel has {len(panel)} columns, expected {L}")
    bg = panel[:Lbg]
    if any(int(p["col"]) != j or p["status"] != "BACKGROUND" or p["CHROM"] != "22" or not p["carrier_allele"]
           or p["carrier_allele"] not in (p["REF"], p["ALT"]) for j, p in enumerate(bg)):
        raise RuntimeError(f"{tag}: background locus metadata (CHROM, POS, REF, ALT, carrier_allele) invalid")
    keys = [f"{p['CHROM']}:{p['POS']}:{p['REF']}:{p['ALT']}" for p in bg]
    if len(set(keys)) != len(keys):
        raise RuntimeError(f"{tag}: duplicate background locus key")
    sig = [r for r in res if int(r["m_j"]) == 1]
    sig_keys = [r["key"] for r in sig]
    if sig_keys != [l["key"] for l in manifest["configuration"]["loci"]] or set(sig_keys) & set(keys):
        raise RuntimeError(f"{tag}: signature columns disagree with the manifest or collide with background loci")
    # ---- REAL background columns identical to WP1b
    B = np.load(REPO / WP1B_DIR / f"carrier_bg_{tier}_L{L}_REAL.npy")
    samp = {s["sample"]: int(s["matrix_row"]) for s in read_tsv(REPO / WP1B_DIR / f"samples_{tier}_L{L}_REAL.tsv")
            if s["status"] == "kept"}
    idx = [samp[r["sample"]] for r in rows]
    bg_diff = int((X[:, :Lbg] != B[idx]).sum())
    # ---- pairs
    pairs = [(int(p["query_row"]), int(p["record_row"]), int(p["is_positive"]), int(p["inter"]), int(p["wq"]), int(p["wd"]))
             for p in read_tsv(REPO / f["pairs_test_tsv"])]
    if len(set((p[0], p[1]) for p in pairs)) != len(pairs):
        raise RuntimeError(f"{tag}: duplicate (query, record) pair")
    return {"tag": tag, "tier": tier, "L": L, "Lbg": Lbg, "M": M, "X": X, "w": w, "rows": rows, "m": m,
            "pairs": pairs, "bg_diff_vs_wp1b": bg_diff, "sha256": checks,
            "panel_cols_checked": len(bg), "signature_keys": sig_keys,
            "n_rows": int(X.shape[0]), "n_cases": int(sum(int(r["is_case_SYNTHETIC"]) for r in rows))}


# ============================================================================ FHE helpers
def ms(t0):
    return (time.perf_counter() - t0) * 1e3


def make_context(t, depth=1):
    p = ofhe.CCParamsBFVRNS()
    p.SetPlaintextModulus(t)
    p.SetMultiplicativeDepth(depth)
    p.SetBatchSize(RING_N)
    p.SetSecurityLevel(ofhe.SecurityLevel.HEStd_128_classic)
    cc = ofhe.GenCryptoContext(p)
    for feat in (ofhe.PKESchemeFeature.PKE, ofhe.PKESchemeFeature.KEYSWITCH,
                 ofhe.PKESchemeFeature.LEVELEDSHE, ofhe.PKESchemeFeature.ADVANCEDSHE):
        cc.Enable(feat)
    if cc.GetRingDimension() != RING_N:
        raise RuntimeError(f"OpenFHE chose ring dimension {cc.GetRingDimension()}, expected {RING_N}")
    return cc, p


COL_ROT = [1 << k for k in range(int(math.log2(ROW)))]   # 12 positive offsets


def keygen(cc):
    """Row-swap key is always generated: the binary check sums all n slots even when L = 4096."""
    tm = {}
    t0 = time.perf_counter(); kp = cc.KeyGen(); tm["keygen_pk_sk_ms"] = ms(t0)
    t0 = time.perf_counter(); cc.EvalMultKeyGen(kp.secretKey); tm["relin_key_ms"] = ms(t0)
    t0 = time.perf_counter(); cc.EvalRotateKeyGen(kp.secretKey, COL_ROT); tm["rotation_keys_12_ms"] = ms(t0)
    t0 = time.perf_counter(); swap_map = cc.EvalAutomorphismKeyGen(kp.secretKey, [ROW_SWAP_AUTOMORPHISM])
    tm["row_swap_key_ms"] = ms(t0)
    if len(cc.GetEvalMultKeyVector(kp.secretKey.GetKeyTag())) < 1:
        raise RuntimeError("relinearisation key missing after EvalMultKeyGen")
    return kp, swap_map, tm


def clear_keys(cc):
    ofhe.ClearEvalMultKeys()
    cc.ClearEvalAutomorphismKeys()


def to_slot_list(vals, t):
    """Vectorised centre lift into (-(t-1)/2, (t-1)/2], then the Python int list MakePackedPlaintext needs (M3)."""
    arr = np.asarray(vals, dtype=np.int64) % t
    return np.where(arr > (t - 1) // 2, arr - t, arr).tolist()


def pt_slots(cc, vals, t):
    return cc.MakePackedPlaintext(to_slot_list(vals, t))


def encrypt_slots(cc, pk, vals, t):
    return cc.Encrypt(pk, pt_slots(cc, vals, t))


def encrypt_timed(cc, pk, vals, t):
    """M3: Python conversion timed apart from the library encode (MakePackedPlaintext) and Encrypt."""
    t0 = time.perf_counter(); lst = to_slot_list(vals, t); t_conv = ms(t0)
    t0 = time.perf_counter(); pt = cc.MakePackedPlaintext(lst); t_enc = ms(t0)
    t0 = time.perf_counter(); ct = cc.Encrypt(pk, pt); t_ct = ms(t0)
    return ct, {"python_convert": t_conv, "encode": t_enc, "Encrypt_only": t_ct, "library": t_enc + t_ct}


def full_vec(vec):
    out = np.zeros(RING_N, dtype=np.int64)
    out[: len(vec)] = vec
    return out


def norm_broadcast(w, L):
    return [int(w)] * L + [0] * (RING_N - L)


def slot_sum(cc, ct, both_rows, swap_map):
    acc = ct
    for r in COL_ROT:
        acc = cc.EvalAdd(acc, cc.EvalRotate(acc, r))
    if both_rows:
        acc = cc.EvalAdd(acc, cc.EvalAutomorphism(acc, ROW_SWAP_AUTOMORPHISM, swap_map))
    return acc


def const_pt(cc, k, t):
    return cc.MakePackedPlaintext([center_lift(int(k), t)] * RING_N)


def affine_z(cc, ct_c, ct_qn, ct_xn, a, b, pts):
    """[[Z]] = (a+b)[[c]] - a([[|q|]] + [[|x|]]); plaintext-constant mults only (depth unchanged)."""
    return cc.EvalSub(cc.EvalMult(ct_c, pts[a + b]), cc.EvalMult(cc.EvalAdd(ct_qn, ct_xn), pts[a]))


def dec(cc, sk, ct, t, length=1):
    pt = cc.Decrypt(sk, ct)
    pt.SetLength(length)
    return [center_lift(int(v), t) for v in pt.GetPackedValue()]


def ser_len(obj):
    return len(ofhe.Serialize(obj, ofhe.BINARY))


def stats(vs):
    a = np.asarray(vs, dtype=float)
    if a.size == 0:
        return {"n": 0}
    return {"n": int(a.size), "median": round(float(np.median(a)), 3), "p95": round(float(np.percentile(a, 95)), 3),
            "mean": round(float(a.mean()), 3), "std": round(float(a.std(ddof=1)) if a.size > 1 else 0.0, 3),
            "min": round(float(a.min()), 3), "max": round(float(a.max()), 3)}


# ============================================================================ query policy (Q30)
def binary_check_ct(cc, ct_q, r_list, pt_m, swap_map):
    """gamma = sum_j (r_j q_j)(q_j - m_j), order (r.q).(q - m) (T2: the literal order fails at t = 1032193, depth 1).
    r_list: signed Python ints already in (-(t-1)/2, (t-1)/2] (converted outside the timer, M3)."""
    prod = cc.EvalMult(cc.EvalMult(ct_q, cc.MakePackedPlaintext(r_list)), cc.EvalSub(ct_q, pt_m))
    return slot_sum(cc, prod, True, swap_map)


def run_policy(cc, sk, ct_q, qfull, L, m, k, swap_map, t, rng, timers=None, raw_kv=None):
    """Server: recompute [[|q|]], evaluate k binary checks. Key holder: decrypt |q| and gamma (policy decision).
    Timed: library work only (M3). raw_kv (if given) streams every sample; timers (if given) feed the summary."""
    half = (t - 1) // 2
    t0 = time.perf_counter(); ct_qn = slot_sum(cc, ct_q, L == RING_N, swap_map); t_norm = ms(t0)
    pt_m = pt_slots(cc, m, t)
    ql, ml = [int(v) for v in qfull], [int(v) for v in m]
    gammas_ct, t_checks, t_conv, exp = [], [], [], []
    for _ in range(k):
        r_np = rng.integers(-half, half + 1, RING_N)                # fresh signed r per check, drawn after [[q]] arrives
        t0 = time.perf_counter(); r = r_np.tolist(); t_conv.append(ms(t0))
        t0 = time.perf_counter(); gammas_ct.append(binary_check_ct(cc, ct_q, r, pt_m, swap_map)); t_checks.append(ms(t0))
        exp.append(center_lift(sum(ri * qi * (qi - mi) for ri, qi, mi in zip(r, ql, ml)), t))
    t0 = time.perf_counter()
    qn_dec = dec(cc, sk, ct_qn, t)[0]
    g_dec = [dec(cc, sk, g, t)[0] for g in gammas_ct]
    t_pdec = ms(t0)
    # m7 (TEST ONLY, untimed): every one of the n slots of every gamma must equal the plaintext gamma
    g_all = all(dec(cc, sk, g, t, RING_N) == [e] * RING_N for g, e in zip(gammas_ct, exp))
    if raw_kv is not None:
        timing_raw("policy_norm_recompute_ms", t_norm, **raw_kv)
        for j, (tc, tv) in enumerate(zip(t_checks, t_conv)):
            timing_raw("policy_binary_check_one_ms", tc, rep=j, **raw_kv)
            timing_raw("policy_r_python_convert_one_ms", tv, rep=j, **raw_kv)
        timing_raw("policy_binary_check_k_total_ms", sum(t_checks), **raw_kv)
        timing_raw("policy_decrypt_norm_and_gamma_ms", t_pdec, **raw_kv)
    if timers is not None:
        timers["policy_norm_recompute_ms"].append(t_norm)
        timers["policy_binary_check_one_ms"].extend(t_checks)
        timers["policy_r_python_convert_one_ms"].extend(t_conv)
        timers["policy_binary_check_k_total_ms"].append(sum(t_checks))
        timers["policy_decrypt_norm_and_gamma_ms"].append(t_pdec)
    return ct_qn, qn_dec, g_dec, exp, gammas_ct, g_all


def wmin_for(a, b, args):
    """w_min in force for tau = a/b: --w-min auto (strict mode) = smallest w_min with a*w_min > b, i.e. floor(b/a) + 1."""
    if a is not None and args.w_min_auto:
        return b // a + 1
    return args.w_min


def policy_verdict(qn_dec, g_dec, args, a=None, b=None):
    """Decision of the key holder on DECRYPTED values only (|q| and gamma); a/b given = per-tau verdict."""
    reasons = []
    if any(g != 0 for g in g_dec):
        reasons.append("binary_check_failed")
    wmin = wmin_for(a, b, args)
    if qn_dec < max(1, wmin) or qn_dec > args.w_max:
        reasons.append("norm_out_of_range")
    if args.strict_policy and a is not None and not (a * wmin > b):
        reasons.append("strict_tau_min")
    return (not reasons), reasons


# ============================================================================ noise headroom (empirical)
def headroom_bits(cc, sk, ct, expected, t, max_steps=130):
    """Multiply by the constant plaintext 2 until any slot decrypts wrongly. Noise doubles per step, so the number of
    correct steps is an empirical lower estimate of the remaining noise budget in bits (openfhe-python exposes none)."""
    two = const_pt(cc, 2, t)
    exp = [center_lift(int(v), t) for v in expected]
    if dec(cc, sk, ct, t, RING_N) != exp:                 # m2: step 0 against the PLAINTEXT expectation
        return -1, "step 0: decryption differs from the plaintext expectation"
    cur = ct
    for s in range(1, max_steps + 1):
        cur = cc.EvalMult(cur, two)
        exp = [center_lift(2 * v, t) for v in exp]
        try:
            got = dec(cc, sk, cur, t, RING_N)
        except Exception as e:       # recorded, not swallowed: a decode failure ends the probe
            return s - 1, f"decrypt raised at step {s}: {type(e).__name__}"
        if got != exp:
            return s - 1, f"first wrong decryption at step {s}"
    return max_steps, "no failure within max_steps"


ENC_NAMES = {
    "query": {"library": "query_encrypt_ms", "python_convert": "query_python_convert_ms", "encode": "query_encode_ms",
              "Encrypt_only": "query_Encrypt_only_ms"},
    "db_vector": {"library": "db_encrypt_vector_ms", "python_convert": "db_python_convert_vector_ms",
                  "encode": "db_encode_vector_ms", "Encrypt_only": "db_Encrypt_only_vector_ms"},
    "db_norm": {"library": "db_encrypt_norm_broadcast_ms", "python_convert": "db_python_convert_norm_ms",
                "encode": "db_encode_norm_ms", "Encrypt_only": "db_Encrypt_only_norm_ms"},
}


def log_enc(T, which, tm, **kv):
    """Streams the 4 encryption timers raw; adds them to the summary T unless the sample is a warm-up."""
    for k, name in ENC_NAMES[which].items():
        timing_raw(name, tm[k], **kv)
        if not kv.get("warmup"):
            T[name].append(tm[k])


# ============================================================================ per configuration
def tau_list(manifest, tag, t, L, args):
    out, seen = [], set()
    for e in manifest["wp4_proposed_ab_PROPOSAL_ONLY"]:
        if e["tag"] == tag and e["t"] == t and e["role"] in MANIFEST_ROLES_MAIN[t] + MANIFEST_ROLES_EXTRA[t]:
            role = e["role"] + ("" if e["role"] in MANIFEST_ROLES_MAIN[t] else " (extra)")
            ab = (e["a"], e["b"])
            if ab in seen:
                for o in out:
                    if o["ab"] == ab:
                        o["roles"].append(role)
                continue
            seen.add(ab)
            out.append({"ab": ab, "roles": [role]})
    def add(ab, role):          # v2: a tau listed twice (e.g. Youden 1/66 = boundary 1/66) is evaluated once, roles merged
        for o in out:
            if o["ab"] == ab:
                o["roles"].append(role)
                return
        out.append({"ab": ab, "roles": [role]})
    for ab in BOUNDARY[t]:
        add(ab, "guard2_boundary (must pass)")
    for spec in args.extra_taus:
        tau_s, t_s = spec.split("@")
        if int(t_s) == t:
            add(tuple(map(int, tau_s.split("/"))), "extra (--extra-taus)")
    return out


def edge_vectors(L, Lbg):
    """SYNTHETIC |q| = |x_i| = 500 vectors on background (m_j = 1) columns; for L = 8192 spread over both rows."""
    start = 0 if L <= ROW else ROW - 250
    if start + 1000 > Lbg:
        raise RuntimeError("not enough background columns for edge vectors")
    q = np.zeros(L, dtype=np.int64); q[start:start + 500] = 1
    x_dis = np.zeros(L, dtype=np.int64); x_dis[start + 500:start + 1000] = 1
    return {"disjoint_500_500": (q, x_dis), "identical_500": (q, q.copy())}


def counts_for_z(a, b, target, w):
    for c in range(1, w + 1):
        num = (a + b) * c - target
        if num % a:
            continue
        s = num // a                      # s = u + v
        for u in range(c, w + 1):
            v = s - u
            if c <= v <= w:
                return c, u, v
    return None


def pair_from_counts(L, Lbg, c, u, v, offset=0):
    q = np.zeros(L, dtype=np.int64); x = np.zeros(L, dtype=np.int64)
    pos = list(range(offset, offset + c + (u - c) + (v - c)))
    if pos and pos[-1] >= Lbg:
        raise RuntimeError("counts do not fit in background columns")
    q[pos[:u]] = 1
    x[pos[:c]] = 1
    x[pos[u:u + v - c]] = 1
    return q, x


def run_config(D, t, manifest, args, rng):
    L, tag, X, w, m = D["L"], D["tag"], D["X"], D["w"], D["m"]
    both = L == RING_N
    out = {"tag": tag, "tier": D["tier"], "L": L, "t": t, "both_rows": both}
    taus = tau_list(manifest, tag, t, L, args)
    if args.strict_policy and not args.w_min_auto:    # Q47 strict mode, fixed w_min: tau public, plaintext a*w_min > b
        out["refused_by_strict_policy"] = [f"{a}/{b}" for tt in taus for (a, b) in [tt["ab"]] if not a * args.w_min > b]
        taus = [tt for tt in taus if tt["ab"][0] * args.w_min > tt["ab"][1]]
        if not taus:
            out["skipped"] = "every tau refused by the strict policy"
            return out
    for tt in taus:                                   # already validated in main(); re-assert (defence in depth)
        ok, why = guard2(*tt["ab"], t, args.w_max, L)
        if not ok:
            raise ValueError(f"{tag} t={t}: {why}")
    primary = taus[0]["ab"]
    out["taus"] = [{"tau": f"{a}/{b}", "roles": tt["roles"], "guard2": guard2(a, b, t, args.w_max, L)[1]}
                   for tt in taus for (a, b) in [tt["ab"]]]
    out["primary_tau_for_timing"] = f"{primary[0]}/{primary[1]}"

    cc, params = make_context(t)
    logq = math.log2(int(cc.GetModulus()))
    out["params"] = {"scheme": "BFVRNS", "ring_dimension_n": cc.GetRingDimension(), "log2_q": round(logq, 3),
                     "plaintext_modulus_t": cc.GetPlaintextModulus(), "batch_size": cc.GetBatchSize(),
                     "multiplicative_depth": 1, "security_level": "HEStd_128_classic", "params_string": str(params)}
    # ---- keygen: 1 warm-up + reps
    kg = []
    for rep in range(args.keygen_reps + 1):
        cc_r, _ = make_context(t)
        _, _, tm = keygen(cc_r)
        clear_keys(cc_r)
        for op, v in tm.items():
            timing_raw("keygen:" + op, v, rep=rep, warmup=int(rep == 0))
        if rep > 0:
            kg.append(tm)
    out["keygen_ms"] = {k: stats([r[k] for r in kg]) for k in kg[0]}
    kp, swap_map, _ = keygen(cc)
    sk, pk = kp.secretKey, kp.publicKey
    ktag = sk.GetKeyTag()
    sizes = {"public_key_bytes": ser_len(pk),
             "relin_key_bytes": len(ofhe.SerializeEvalMultKeyString(ofhe.BINARY, ktag)),
             "rotation12_plus_rowswap_keys_bytes": len(ofhe.SerializeEvalAutomorphismKeyString(ofhe.BINARY, ktag)),
             "n_automorphism_keys": len(cc.GetExistingEvalAutomorphismKeyIndices(ktag))}
    pts = {}
    all_ab = [tt["ab"] for tt in taus]
    for (a, b) in all_ab + (NEGATIVE[t] if args.force_wrap_demo else []):
        pts.setdefault(a, const_pt(cc, a, t)); pts.setdefault(a + b, const_pt(cc, a + b, t))

    T = {k: [] for k in [n for d in ENC_NAMES.values() for n in d.values()] + [
        "policy_norm_recompute_ms", "policy_binary_check_one_ms", "policy_r_python_convert_one_ms",
        "policy_binary_check_k_total_ms", "policy_decrypt_norm_and_gamma_ms", "evalmult_ct_ct_ms", "slot_sum_ms",
        "affine_Z_one_tau_ms", "server_eval_per_pair_ms", "decrypt_Z_test_only_ms"]}

    # ---- queries: encrypt once, run the policy once
    qrows = sorted({p[0] for p in D["pairs"]})
    Q, pol = {}, []
    case_rows = {i for i, r in enumerate(D["rows"]) if int(r["is_case_SYNTHETIC"])}
    # m5: warm-up of the query path (encryption + policy) on the first query; samples kept raw with warmup = 1
    for wrep in range(args.warmup):
        qfull = full_vec(X[qrows[0]])
        ct_w, tw = encrypt_timed(cc, pk, qfull, t)
        log_enc(T, "query", tw, query_row=qrows[0], rep=wrep, warmup=1)
        run_policy(cc, sk, ct_w, qfull, L, m, args.k_checks, swap_map, t, rng, None,
                   raw_kv={"query_row": qrows[0], "warmup": 1})
    for qi in qrows:
        qv = X[qi]
        wq = int(qv.sum())
        guard1(wq, 1, args.w_max, "q")                 # M4: dataset validity only; w_min is decided on the decrypted |q|
        qfull = full_vec(qv)
        ct_q, tm = encrypt_timed(cc, pk, qfull, t)
        log_enc(T, "query", tm, query_row=qi)
        ct_qn, qn_dec, g_dec, g_exp, gcts, g_all = run_policy(cc, sk, ct_q, qfull, L, m, args.k_checks, swap_map, t, rng,
                                                              T, raw_kv={"query_row": qi})
        ok, reasons = policy_verdict(qn_dec, g_dec, args)
        by_tau = {f"{a}/{b}": policy_verdict(qn_dec, g_dec, args, a, b) for (a, b) in all_ab}
        wmins = {f"{a}/{b}": wmin_for(a, b, args) for (a, b) in all_ab}
        expect = {f"{a}/{b}": (max(1, wmins[f"{a}/{b}"]) <= wq <= args.w_max)
                  and (not args.strict_policy or a * wmins[f"{a}/{b}"] > b) for (a, b) in all_ab}
        pol.append({"query_row": qi, "is_case_SYNTHETIC_on_REAL_bg": int(qi in case_rows), "q_weight": wq,
                    "q_norm_decrypted": qn_dec, "gamma_decrypted": g_dec, "gamma_expected": g_exp,
                    "gamma_all_slots_exact": g_all, "accepted": ok, "reasons": reasons,
                    "w_min_by_tau": wmins, "accepted_by_tau": {k: v[0] for k, v in by_tau.items()},
                    "reasons_by_tau": {k: v[1] for k, v in by_tau.items()}, "expected_accept_by_tau": expect,
                    "strict_wmin_required_by_tau": {f"{a}/{b}": b // a + 1 for (a, b) in all_ab}})
        if "ct_query_bytes" not in sizes:
            sizes["ct_query_vector_bytes"] = ser_len(ct_q)
            sizes["ct_query_norm_recomputed_bytes"] = ser_len(ct_qn)
            sizes["ct_gamma_bytes"] = ser_len(gcts[0])
            sizes["ct_query_bytes"] = sizes["ct_query_vector_bytes"]
        Q[qi] = (ct_q, ct_qn, {k: v[0] for k, v in by_tau.items()})
    out["policy_queries"] = pol
    out["test_queries_label"] = "REAL 1000G chr22 background + SYNTHETIC ClinVar spike-in (test cases)"
    out["test_queries_SYNTHETIC_cases"] = f"{sum(p['is_case_SYNTHETIC_on_REAL_bg'] for p in pol)}/{len(pol)}"
    out["policy_ok"] = {"all_test_queries_accepted_tau_independent (informational)": all(p["accepted"] for p in pol),
                        "norm_exact": all(p["q_norm_decrypted"] == p["q_weight"] for p in pol),
                        "gamma_exact": all(p["gamma_decrypted"] == p["gamma_expected"] for p in pol),
                        "gamma_all_slots_exact": all(p["gamma_all_slots_exact"] for p in pol),
                        "decisions_per_tau_match_plaintext_expectation": all(
                            p["accepted_by_tau"] == p["expected_accept_by_tau"] for p in pol)}

    # ---- record-major loop: each record encrypted once (offline), evaluated against every query it is paired with
    by_rec = {}
    for pidx, p in enumerate(D["pairs"]):
        by_rec.setdefault(p[1], []).append((pidx,) + tuple(p))
    agg = {f"{a}/{b}": {"pairs": 0, "mismatch_Z": 0, "mismatch_bit_vs_Z": 0, "mismatch_bit_vs_fraction": 0,
                        "Zmin": None, "Zmax": None, "Z_eq_0": 0,
                        "bfv": {"TP": 0, "FP": 0, "FN": 0, "TN": 0}, "plain": {"TP": 0, "FP": 0, "FN": 0, "TN": 0},
                        "released_refusal_as_no_match": {"TP": 0, "FP": 0, "FN": 0, "TN": 0},
                        "refused_pairs": 0, "refused_positive_pairs": 0}
           for (a, b) in all_ab}
    tsv_mismatch, mism_ip, warm_done, layout, rowswap_ctl = 0, 0, False, None, None
    first_rec = True
    r0 = sorted(by_rec)[0]
    for wrep in range(args.warmup):                    # m5: warm-up of the record-encryption path (raw, warmup = 1)
        _, tw = encrypt_timed(cc, pk, full_vec(X[r0]), t)
        log_enc(T, "db_vector", tw, record_row=r0, rep=wrep, warmup=1)
        _, tw = encrypt_timed(cc, pk, norm_broadcast(int(X[r0].sum()), L), t)
        log_enc(T, "db_norm", tw, record_row=r0, rep=wrep, warmup=1)
    for ri in sorted(by_rec):
        xv = X[ri]
        guard1(int(xv.sum()), 1, args.w_max, "x_i")
        ct_x, tmx = encrypt_timed(cc, pk, full_vec(xv), t)
        log_enc(T, "db_vector", tmx, record_row=ri)
        ct_xn, tmn = encrypt_timed(cc, pk, norm_broadcast(int(xv.sum()), L), t)
        log_enc(T, "db_norm", tmn, record_row=ri)
        if first_rec:
            sizes["ct_record_vector_bytes"] = ser_len(ct_x)
            sizes["ct_record_norm_broadcast_bytes"] = ser_len(ct_xn)
            sizes["ct_per_patient_bytes"] = sizes["ct_record_vector_bytes"] + sizes["ct_record_norm_broadcast_bytes"]
            first_rec = False
        for (pidx, qi, _, is_pos, inter_tsv, wq_tsv, wd_tsv) in by_rec[ri]:
            ct_q, ct_qn, q_acc = Q[qi]       # every pair is evaluated for exactness (TEST ONLY); release counted apart
            qv = X[qi]
            if not warm_done:                                  # warm-up of the per-pair path (excluded from stats, kept raw)
                for wrep in range(args.warmup):
                    t0 = time.perf_counter()
                    _z = affine_z(cc, slot_sum(cc, cc.EvalMult(ct_q, ct_x), both, swap_map), ct_qn, ct_xn, *primary, pts)
                    t_w = ms(t0)
                    t0 = time.perf_counter(); dec(cc, sk, _z, t); t_wd = ms(t0)
                    kvw = dict(a=primary[0], b=primary[1], query_row=qi, record_row=ri, pair_index=pidx, rep=wrep, warmup=1)
                    timing_raw("server_eval_per_pair_ms", t_w, **kvw)
                    timing_raw("decrypt_Z_test_only_ms", t_wd, **kvw)
                warm_done = True
            t0 = time.perf_counter(); prod = cc.EvalMult(ct_q, ct_x); t_mul = ms(t0)
            t0 = time.perf_counter(); ct_c = slot_sum(cc, prod, both, swap_map); t_sum = ms(t0)
            t0 = time.perf_counter(); zc = affine_z(cc, ct_c, ct_qn, ct_xn, *primary, pts); t_aff = ms(t0)
            t0 = time.perf_counter(); zp = dec(cc, sk, zc, t)[0]; t_dec = ms(t0)
            T["evalmult_ct_ct_ms"].append(t_mul); T["slot_sum_ms"].append(t_sum); T["affine_Z_one_tau_ms"].append(t_aff)
            T["server_eval_per_pair_ms"].append(t_mul + t_sum + t_aff); T["decrypt_Z_test_only_ms"].append(t_dec)
            kvp = dict(a=primary[0], b=primary[1], query_row=qi, record_row=ri, pair_index=pidx, rep=0, warmup=0)
            timing_raw("evalmult_ct_ct_ms", t_mul, **kvp)
            timing_raw("slot_sum_ms", t_sum, **kvp)
            timing_raw("affine_Z_one_tau_ms", t_aff, **kvp)
            timing_raw("server_eval_per_pair_ms", t_mul + t_sum + t_aff, **kvp)
            timing_raw("decrypt_Z_test_only_ms", t_dec, **kvp)
            if "ct_Z_bytes" not in sizes:
                sizes["ct_Z_bytes"] = ser_len(zc)
            ip_dec = ""
            if args.check_ip:
                ip_dec = dec(cc, sk, ct_c, t)[0]
                if ip_dec != int(np.logical_and(qv, xv).sum()):
                    mism_ip += 1
            for (a, b) in all_ab:
                inter, union, z_ref, bit_ref, bit_frac = plain_reference(qv, xv, a, b)
                if (inter, int(qv.sum()), int(xv.sum())) != (inter_tsv, wq_tsv, wd_tsv):
                    tsv_mismatch += 1
                if (a, b) == primary:
                    z_dec = zp
                else:                                          # other taus: affine + decrypt timed separately (raw only)
                    t0 = time.perf_counter(); zc_o = affine_z(cc, ct_c, ct_qn, ct_xn, a, b, pts); t_ao = ms(t0)
                    t0 = time.perf_counter(); z_dec = dec(cc, sk, zc_o, t)[0]; t_do = ms(t0)
                    kvo = dict(a=a, b=b, query_row=qi, record_row=ri, pair_index=pidx, rep=0, warmup=0)
                    timing_raw("affine_Z_other_tau_ms", t_ao, **kvo)
                    timing_raw("decrypt_Z_other_tau_test_only_ms", t_do, **kvo)
                bit_dec = int(z_dec >= 0)
                acc = q_acc[f"{a}/{b}"]
                raw("pairs", query_accepted_for_tau=int(acc), released_bit=bit_dec if acc else "", a=a, b=b, is_primary_tau=int((a, b) == primary), pair_index=pidx, query_row=qi, record_row=ri,
                    is_positive_SYNTHETIC=int(is_pos), inter_plain=inter, q_weight=int(qv.sum()), x_weight=int(xv.sum()),
                    union_plain=union, ip_decrypted=ip_dec, Z_plain=z_ref, Z_decrypted=z_dec, bit_bfv=bit_dec,
                    bit_plain_Z=bit_ref, bit_plain_fraction=bit_frac, Z_match=int(z_dec == z_ref),
                    bit_match_Z=int(bit_dec == bit_ref), bit_match_fraction=int(bit_dec == bit_frac))
                g = agg[f"{a}/{b}"]
                g["pairs"] += 1
                g["mismatch_Z"] += int(z_dec != z_ref)
                g["mismatch_bit_vs_Z"] += int(bit_dec != bit_ref)
                g["mismatch_bit_vs_fraction"] += int(bit_dec != bit_frac)
                g["Z_eq_0"] += int(z_ref == 0)
                g["Zmin"] = z_ref if g["Zmin"] is None else min(g["Zmin"], z_ref)
                g["Zmax"] = z_ref if g["Zmax"] is None else max(g["Zmax"], z_ref)
                for src, bit in (("bfv", bit_dec), ("plain", bit_ref), ("released_refusal_as_no_match", bit_dec if acc else 0)):
                    g[src][("TP" if bit else "FN") if is_pos else ("FP" if bit else "TN")] += 1
                g["refused_pairs"] += int(not acc)
                g["refused_positive_pairs"] += int(not acc and bool(is_pos))
            # layout check (once, on the first pair with c > 0; L = 8192: with overlap in row 2 if possible)
            c_true = int(np.logical_and(qv, xv).sum())
            row2_overlap = int(np.logical_and(qv[ROW:], xv[ROW:]).sum()) if L > ROW else 0
            if layout is None and c_true > 0 and (L <= ROW or row2_overlap > 0):
                layout = layout_check(cc, sk, zc, ct_c, ct_q, ct_qn, ct_xn, qv, xv, primary, pts, L, t, swap_map, qi, ri)
            if L > ROW and rowswap_ctl is None and row2_overlap > 0:
                acc = prod
                for r in COL_ROT:
                    acc = cc.EvalAdd(acc, cc.EvalRotate(acc, r))
                rowswap_ctl = {"query_row": qi, "record_row": ri, "true_c": c_true, "c_in_row2": row2_overlap,
                               "slot0_with_row_swap": dec(cc, sk, ct_c, t)[0], "slot0_without_row_swap": dec(cc, sk, acc, t)[0]}
    for g in agg.values():
        g["retrieval_identical"] = g["bfv"] == g["plain"]
    # cross-check against the WP4a seed-0 test confusion counts (same t, a, b), where WP4a reports that tau
    wp4a = []
    with open(REPO / WP4A_TAU_RUNS) as fh:
        for r in csv.DictReader(fh):
            if (r["config"] == CONFIG_NAME and r["tier"] == D["tier"] and int(r["L"]) == L and int(r["seed"]) == 0
                    and int(r["t"]) == t and f"{r['a']}/{r['b']}" in agg):
                g = agg[f"{r['a']}/{r['b']}"]["bfv"]
                csv_c = {k: int(r[f"test_{k}"]) for k in ("TP", "FP", "FN", "TN")}
                wp4a.append({"objective": r["objective"], "tau": f"{r['a']}/{r['b']}", "wp4a_seed0_test": csv_c,
                             "bfv": dict(g), "match": csv_c == g})
    out["wp4a_seed0_crosscheck"] = wp4a
    out["exactness"] = agg
    out["pairs_total"] = len(D["pairs"])
    out["pairs_evaluated"] = agg[f"{primary[0]}/{primary[1]}"]["pairs"]
    out["tsv_reference_mismatch"] = tsv_mismatch
    out["mismatch_ip"] = mism_ip if args.check_ip else None
    out["layout_check"] = layout
    out["row_swap_control"] = rowswap_ctl
    out["n_queries"], out["n_records_encrypted"] = len(qrows), len(by_rec)

    # ---- synthetic boundary tests: Z = 0, -1, +1 per tau; edge vectors |q| = |x_i| = 500 (+ noise stress reps)
    out["boundary_tests_SYNTHETIC"] = boundary_tests(cc, sk, pk, swap_map, D, t, all_ab, pts, args, rng)
    out["edge_vectors_SYNTHETIC"] = edge_tests(cc, sk, pk, swap_map, D, t, args, pts, rng)
    out["malicious_query_tests_SYNTHETIC"] = malicious_tests(cc, sk, pk, swap_map, D, t, args, rng)
    out["noise_headroom"] = noise_probe(cc, sk, pk, swap_map, D, t, primary, pts, args, rng)
    out["sizes"] = sizes
    out["timing_ms"] = {k: stats(v) for k, v in T.items()}
    tq = out["timing_ms"]
    per_q = {}
    for N_name, N in (("N_test_records_per_query_median", int(np.median([len([p for p in D["pairs"] if p[0] == qi])
                                                                          for qi in qrows]))),
                      ("N_tier_rows", D["n_rows"])):
        online = (tq["query_encrypt_ms"]["median"] + tq["policy_norm_recompute_ms"]["median"] +
                  tq["policy_binary_check_k_total_ms"]["median"] + tq["policy_decrypt_norm_and_gamma_ms"]["median"] +
                  N * tq["server_eval_per_pair_ms"]["median"])
        per_q[N_name] = {"N": N, "online_ms_excluding_Z_decrypt": round(online, 1),
                         "plus_key_holder_Z_decrypt_ms": round(N * tq["decrypt_Z_test_only_ms"]["median"], 1)}
    out["online_per_query_from_medians"] = per_q
    out["checks"] = config_checks(out, args)
    clear_keys(cc)
    return out


def layout_check(cc, sk, zc, ct_c, ct_q, ct_qn, ct_xn, qv, xv, ab, pts, L, t, swap_map, qi, ri):
    a, b = ab
    _, _, z_ref, _, _ = plain_reference(qv, xv, a, b)
    zs = dec(cc, sk, zc, t, RING_N)                                    # TEST ONLY
    res = {"query_row": qi, "record_row": ri, "tau": f"{a}/{b}", "Z_ref": z_ref,
           "slots_lt_L_equal_Z": sum(v == z_ref for v in zs[:L]), "slots_lt_L": L,
           "slots_ge_L_equal_0": sum(v == 0 for v in zs[L:]), "slots_ge_L": RING_N - L}
    res["ok"] = res["slots_lt_L_equal_Z"] == L and res["slots_ge_L_equal_0"] == RING_N - L
    if L <= ROW:   # negative control: [[|q|]] summed with the row swap while [[c]] is not -> row 2 of Z = -a|q|
        qn_swap = slot_sum(cc, ct_q, True, swap_map)
        z2 = dec(cc, sk, affine_z(cc, ct_c, qn_swap, ct_xn, a, b, pts), t, RING_N)
        res["control_misaligned_norm"] = {"expected_row2": -a * int(qv.sum()),
                                          "row2_slots_equal_minus_a_q": sum(v == -a * int(qv.sum()) for v in z2[ROW:]),
                                          "row2_slots": RING_N - ROW, "slot0_still_Z": z2[0] == z_ref}
        res["control_ok"] = (res["control_misaligned_norm"]["row2_slots_equal_minus_a_q"] == RING_N - ROW)
    return res


def boundary_tests(cc, sk, pk, swap_map, D, t, all_ab, pts, args, rng):
    L, Lbg = D["L"], D["Lbg"]
    res = []
    for (a, b) in all_ab:
        for target in (0, -1, 1):
            cnt = counts_for_z(a, b, target, args.w_max)
            if cnt is None:
                res.append({"tau": f"{a}/{b}", "target_Z": target, "status": "not reachable with |q|,|x| <= w_max"})
                continue
            c, u, v = cnt
            offset = ROW - c // 2 if (L > ROW and u + v - c + ROW <= Lbg) else 0   # L = 8192: straddle rows 1/2
            q, x = pair_from_counts(L, Lbg, c, u, v, offset)
            r = eval_pair(cc, sk, pk, swap_map, q, x, a, b, pts, D, t, args, rng, test="boundary_Z", case=f"target_Z={target}")
            r.update({"tau": f"{a}/{b}", "target_Z": target, "c_u_v": [c, u, v], "row2_bits_q": int(q[ROW:].sum())})
            res.append(r)
    return res


def eval_pair(cc, sk, pk, swap_map, q, x, a, b, pts, D, t, args, rng, test="", case="", rep=0):
    L, m = D["L"], D["m"]
    qfull = full_vec(q)
    ct_q = encrypt_slots(cc, pk, qfull, t)
    ct_qn, qn_dec, g_dec, g_exp, _, g_all = run_policy(cc, sk, ct_q, qfull, L, m, args.k_checks, swap_map, t, rng)
    ok, reasons = policy_verdict(qn_dec, g_dec, args)
    ct_x = encrypt_slots(cc, pk, full_vec(x), t)
    ct_xn = encrypt_slots(cc, pk, norm_broadcast(int(x.sum()), L), t)
    ct_c = slot_sum(cc, cc.EvalMult(ct_q, ct_x), L == RING_N, swap_map)
    if a not in pts:
        pts[a] = const_pt(cc, a, t)
    if a + b not in pts:
        pts[a + b] = const_pt(cc, a + b, t)
    z_dec = dec(cc, sk, affine_z(cc, ct_c, ct_qn, ct_xn, a, b, pts), t)[0]
    inter = int(np.logical_and(q, x).sum())
    z_ref = (a + b) * inter - a * (int(q.sum()) + int(x.sum()))
    union = int(np.logical_or(q, x).sum())
    raw("synthetic", test=test, case=case, a=a, b=b, rep=rep, q_weight=int(q.sum()), x_weight=int(x.sum()), inter=inter,
        union=union, Z_plain=z_ref, Z_decrypted=z_dec, bit_dec=int(z_dec >= 0), bit_plain_Z=int(z_ref >= 0),
        bit_plain_fraction=int(Fraction(inter, union) >= Fraction(a, b)), q_norm_decrypted=qn_dec,
        gamma_decrypted=";".join(map(str, g_dec)), gamma_expected=";".join(map(str, g_exp)), policy_accepted=int(ok),
        policy_reasons=";".join(reasons))
    return {"policy_accepted": ok, "policy_reasons": reasons, "q_norm_ok": qn_dec == int(q.sum()),
            "gamma_exact": g_dec == g_exp, "gamma_all_slots_exact": g_all, "Z_ref": z_ref, "Z_dec": z_dec, "Z_match": z_dec == z_ref,
            "bit_ref_Z": int(z_ref >= 0), "bit_ref_fraction": int(Fraction(inter, union) >= Fraction(a, b)),
            "bit_dec": int(z_dec >= 0)}


def edge_tests(cc, sk, pk, swap_map, D, t, args, pts, rng):
    L = D["L"]
    vecs = edge_vectors(L, D["Lbg"])
    out = {"note": "SYNTHETIC edge vectors |q| = |x_i| = 500 on background columns" +
                   (" spanning both rows" if L > ROW else ""), "boundary": [], "forced_negative_controls": None}
    for (a, b) in BOUNDARY[t]:
        for name, (q, x) in vecs.items():
            reps = [eval_pair(cc, sk, pk, swap_map, q, x, a, b, pts, D, t, args, rng, test="edge_guard2_boundary", case=name,
                              rep=k) for k in range(args.stress_reps)]
            out["boundary"].append({"tau": f"{a}/{b}", "pair": name, "reps": len(reps), "Z_ref": reps[0]["Z_ref"],
                                    "Z_match": sum(r["Z_match"] for r in reps),
                                    "bit_match": sum(r["bit_dec"] == r["bit_ref_Z"] for r in reps),
                                    "policy_accepted": sum(r["policy_accepted"] for r in reps),
                                    "signed_limit": (t - 1) // 2})
    if args.force_wrap_demo:
        neg = []
        for (a, b) in NEGATIVE[t]:
            ok, why = guard2(a, b, t, args.w_max, L)
            for name, (q, x) in vecs.items():
                r = eval_pair(cc, sk, pk, swap_map, q, x, a, b, pts, D, t, args, rng,   # Guard 2 bypassed ON PURPOSE (test flag)
                              test="forced_negative_control_wrap_demo", case=name)
                neg.append({"tau": f"{a}/{b}", "pair": name, "guard2_would_reject": not ok, "guard2_reason": why,
                            "Z_ref": r["Z_ref"], "Z_ref_outside_signed_range": abs(r["Z_ref"]) > (t - 1) // 2,
                            "Z_dec": r["Z_dec"], "wrapped": r["Z_dec"] != r["Z_ref"],
                            "bit_ref": r["bit_ref_Z"], "bit_dec": r["bit_dec"], "bit_flipped": r["bit_dec"] != r["bit_ref_Z"]})
        out["forced_negative_controls"] = neg
    return out


def malicious_tests(cc, sk, pk, swap_map, D, t, args, rng):
    """Queries a malicious clinician could send; every one must be refused by the k = 3 binary checks (gamma != 0)."""
    L, Lbg, M, m = D["L"], D["Lbg"], D["M"], D["m"]
    base = np.zeros(RING_N, dtype=np.int64); base[:60] = 1
    kinds = {}
    v = base.copy(); v[10] = 2; kinds["non_binary_value_2"] = v
    v = base.copy(); v[10] = t - 1; kinds["negative_value_minus1"] = v
    unused = np.where((m == 0) & (np.arange(RING_N) < L))[0]
    v = base.copy(); v[unused[:19]] = 1; kinds["ones_in_UNUSED_reserved_slots"] = v
    if L < RING_N:
        v = base.copy(); v[L:L + 19] = 1; kinds["ones_in_slots_ge_L"] = v
    kinds["dense_random_Zt"] = rng.integers(0, t, RING_N)
    # M4: binary queries that pass the binary check but must be refused on the DECRYPTED |q| (norm_out_of_range)
    kinds["binary_empty_q_norm_0"] = np.zeros(RING_N, dtype=np.int64)
    v = np.zeros(RING_N, dtype=np.int64); v[:args.w_max + 1] = 1
    if args.w_max + 1 > Lbg:
        raise RuntimeError("not enough background columns for the overweight-query test")
    kinds[f"binary_overweight_q_norm_{args.w_max + 1}"] = v
    out = []
    for name, qfull in kinds.items():
        for rep in range(args.malicious_reps):
            ct_q = encrypt_slots(cc, pk, qfull, t)
            _, qn_dec, g_dec, g_exp, _, g_all = run_policy(cc, sk, ct_q, qfull, L, m, args.k_checks, swap_map, t, rng)
            ok, reasons = policy_verdict(qn_dec, g_dec, args)
            raw("synthetic", test="malicious_query", case=name, rep=rep, q_norm_decrypted=qn_dec,
                q_weight=center_lift(int(qfull[:L].sum()) if L < RING_N else int(qfull.sum()), t),
                gamma_decrypted=";".join(map(str, g_dec)), gamma_expected=";".join(map(str, g_exp)), policy_accepted=int(ok),
                policy_reasons=";".join(reasons))
            out.append({"kind": name, "rep": rep, "refused": not ok, "reasons": reasons,
                        "binary_check_failed": "binary_check_failed" in reasons, "q_norm_decrypted": qn_dec,
                        "q_norm_true_mod_t": center_lift(int(qfull[:L].sum()) if L < RING_N else int(qfull.sum()), t),
                        "expected_reason": "norm_out_of_range" if name.startswith("binary_") else "binary_check_failed",
                        "gamma_exact": g_dec == g_exp, "gamma_all_slots_exact": g_all,
                        "n_nonzero_gamma": sum(g != 0 for g in g_dec)})
    # valid control: a binary query using the 4 active signature columns must pass
    v = base.copy(); v[Lbg:Lbg + M] = 1
    ct_q = encrypt_slots(cc, pk, v, t)
    _, qn_dec, g_dec, g_exp, _, g_all = run_policy(cc, sk, ct_q, v, L, m, args.k_checks, swap_map, t, rng)
    ok, reasons = policy_verdict(qn_dec, g_dec, args)
    raw("synthetic", test="malicious_query", case="valid_control_with_signature_columns", rep=0, q_norm_decrypted=qn_dec,
        q_weight=int(v.sum()),
        gamma_decrypted=";".join(map(str, g_dec)), gamma_expected=";".join(map(str, g_exp)), policy_accepted=int(ok),
        policy_reasons=";".join(reasons))
    out.append({"kind": "valid_control_with_signature_columns", "rep": 0, "refused": not ok, "reasons": reasons,
                "binary_check_failed": any(g != 0 for g in g_dec), "q_norm_decrypted": qn_dec,
                "q_norm_true_mod_t": int(v.sum()), "expected_reason": None,
                "gamma_exact": g_dec == g_exp, "gamma_all_slots_exact": g_all, "n_nonzero_gamma": sum(g != 0 for g in g_dec)})
    return out


def noise_probe(cc, sk, pk, swap_map, D, t, primary, pts, args, rng):
    """Empirical headroom (bits) of the ciphertexts that matter, each against its PLAINTEXT expected slot vector (m2)."""
    L, X = D["L"], D["X"]
    a, b = primary
    res = []

    def z_slots(z):                 # aligned layout: Z in slots < L, 0 in slots >= L (L = 8192: every slot)
        return [z] * L + [0] * (RING_N - L)

    def probe(name, ct, expected, ab=None):
        bits, why = headroom_bits(cc, sk, ct, expected, t)
        res.append({"ciphertext": name, "headroom_bits": bits, "stop": why})
        raw("synthetic", test="noise_headroom_bits", case=name, a=ab[0] if ab else "", b=ab[1] if ab else "", rep=bits,
            policy_reasons=why)

    def z_ct(q, x, ab):
        for k in (ab[0], sum(ab)):
            if k not in pts:
                pts[k] = const_pt(cc, k, t)
        ct_q = encrypt_slots(cc, pk, full_vec(q), t)
        ct_x = encrypt_slots(cc, pk, full_vec(x), t)
        ct_xn = encrypt_slots(cc, pk, norm_broadcast(int(x.sum()), L), t)
        ct = affine_z(cc, slot_sum(cc, cc.EvalMult(ct_q, ct_x), L == RING_N, swap_map),
                      slot_sum(cc, ct_q, L == RING_N, swap_map), ct_xn, *ab, pts)
        inter = int(np.logical_and(q, x).sum())
        return ct, (ab[0] + ab[1]) * inter - ab[0] * (int(q.sum()) + int(x.sum())), ct_q

    p0 = D["pairs"][0]
    qv, xv = X[p0[0]], X[p0[1]]
    ct_x = encrypt_slots(cc, pk, full_vec(xv), t)
    probe("fresh_record_vector", ct_x, full_vec(xv).tolist())
    z, z_ref, ct_q = z_ct(qv, xv, primary)
    probe(f"Z_primary_tau_{a}_{b}_REAL_bg_SYNTHETIC_spikein_pair", z, z_slots(z_ref), primary)
    pt_m = pt_slots(cc, D["m"], t)
    half = (t - 1) // 2
    for name, qfull, ctq in (("gamma_binary_check_valid_query", full_vec(qv), ct_q),
                             ("gamma_binary_check_dense_random_malicious_query", rng.integers(0, t, RING_N), None)):
        if ctq is None:
            ctq = encrypt_slots(cc, pk, qfull, t)
        r = rng.integers(-half, half + 1, RING_N).tolist()
        g = binary_check_ct(cc, ctq, r, pt_m, swap_map)
        g_ref = center_lift(sum(ri * int(qi) * (int(qi) - int(mi)) for ri, qi, mi in zip(r, qfull, D["m"])), t)
        probe(name, g, [g_ref] * RING_N)
    # Guard-2 boundaries with the SYNTHETIC |q| = |x_i| = 500 edge vectors: (b-a)w side (identical) and the largest
    # scalar a+b on the -2aw side (disjoint), e.g. 516/1547 (a+b = 2063) or 32/97
    ev = edge_vectors(L, D["Lbg"])
    for ab, pair in ((BOUNDARY[t][1], "identical_500"), (BOUNDARY[t][0], "disjoint_500_500")):
        ze, ze_ref, _ = z_ct(*ev[pair], ab)
        probe(f"Z_edge_{pair}_tau_{ab[0]}_{ab[1]}_SYNTHETIC", ze, z_slots(ze_ref), ab)
    return res


def config_checks(out, args):
    ex = out["exactness"]
    ok = {
        "zero_mismatch_Z_and_bit_all_taus": all(g["mismatch_Z"] == 0 and g["mismatch_bit_vs_Z"] == 0 and
                                                g["mismatch_bit_vs_fraction"] == 0 for g in ex.values()),
        "all_pairs_evaluated": out["pairs_evaluated"] == out["pairs_total"],
        "retrieval_TP_FP_FN_TN_identical": all(g["retrieval_identical"] for g in ex.values()),
        "tsv_reference_consistent": out["tsv_reference_mismatch"] == 0,
        # empty cross-check allowed only when the strict pre-filter (fixed w_min) removed the WP4a taus from this run
        "retrieval_matches_wp4a_seed0_csv": (bool(out["wp4a_seed0_crosscheck"]) or bool(out.get("refused_by_strict_policy")))
                                            and all(r["match"] for r in out["wp4a_seed0_crosscheck"]),
        "ip_exact": out["mismatch_ip"] in (0, None),
        "test_queries_pass_policy_exactly": all(v for k, v in out["policy_ok"].items() if "informational" not in k),
        "layout_ok": bool(out["layout_check"] and out["layout_check"]["ok"] and out["layout_check"].get("control_ok", True)),
        "row_swap_control_ok": (out["L"] <= ROW) or bool(
            out["row_swap_control"] and out["row_swap_control"]["slot0_with_row_swap"] == out["row_swap_control"]["true_c"]
            and out["row_swap_control"]["slot0_without_row_swap"] != out["row_swap_control"]["true_c"]),
        "boundary_Z_tests_exact": all(r.get("Z_match", True) and r.get("bit_dec", 0) == r.get("bit_ref_Z", 0)
                                      and r.get("bit_ref_Z", 0) == r.get("bit_ref_fraction", 0)
                                      for r in out["boundary_tests_SYNTHETIC"]),
        "edge_boundary_all_reps_exact": all(r["Z_match"] == r["reps"] and r["bit_match"] == r["reps"] and
                                            r["policy_accepted"] == r["reps"] for r in out["edge_vectors_SYNTHETIC"]["boundary"]),
        "malicious_queries_refused_for_the_expected_reason_with_exact_gamma": all(
            ((not r["refused"]) if r["expected_reason"] is None else
             (r["refused"] and r["expected_reason"] in r["reasons"] and
              (r["expected_reason"] == "binary_check_failed") == r["binary_check_failed"]))
            and r["gamma_exact"] and r["gamma_all_slots_exact"] and r["q_norm_decrypted"] == r["q_norm_true_mod_t"]
            for r in out["malicious_query_tests_SYNTHETIC"]),
        "encrypted_norm_out_of_range_tested": {k for k in (r["kind"] for r in out["malicious_query_tests_SYNTHETIC"])
                                               if k.startswith("binary_")} == {"binary_empty_q_norm_0",
                                                                               f"binary_overweight_q_norm_{args.w_max + 1}"},
        "noise_probe_step0_exact_and_positive": all(h["headroom_bits"] > 0 for h in out["noise_headroom"]),
    }
    if out["edge_vectors_SYNTHETIC"]["forced_negative_controls"] is not None:
        neg = out["edge_vectors_SYNTHETIC"]["forced_negative_controls"]
        ok["forced_negative_controls_wrap_exactly_when_out_of_range"] = all(
            n["guard2_would_reject"] and (n["wrapped"] == n["Z_ref_outside_signed_range"]) for n in neg) and any(
            n["bit_flipped"] for n in neg)
    return ok


# ============================================================================ self-tests (no FHE)
def check_tau(a, b, t, w, L):
    ok, why = guard2(a, b, t, w, L)
    if not ok:
        raise ValueError(why)


def check_L(L):
    if not (1 <= L <= RING_N):
        raise ValueError(f"L={L} outside [1, {RING_N}]")


def selftests(args):
    res = []

    def expect_reject(name, fn):
        try:
            fn(); res.append({"test": name, "rejected": False})
        except ValueError as e:
            res.append({"test": name, "rejected": True, "reason": str(e)})

    expect_reject("empty_q", lambda: guard1(0, 1, args.w_max, "q"))
    expect_reject("overweight_q", lambda: guard1(args.w_max + 1, 1, args.w_max, "q"))
    for tt in (65536, 65539, 12289, 1032191):
        expect_reject(f"bad_t_{tt}", lambda tt=tt: validate_plain_modulus(tt))
    for (a, b) in ((2, 4), (3, 2), (0, 1), (2, 248), (517, 1549), (1, 1034)):
        expect_reject(f"guard2_tau_{a}_{b}_t1032193", lambda a=a, b=b: check_tau(a, b, 1032193, args.w_max, 4096))
    for (a, b) in ((33, 100), (1, 67), (33, 98)):
        expect_reject(f"guard2_tau_{a}_{b}_t65537", lambda a=a, b=b: check_tau(a, b, 65537, args.w_max, 4096))
    expect_reject("L_8193", lambda: check_L(8193))
    expect_reject("L_0", lambda: check_L(0))
    return res


# ============================================================================ report
def write_outputs(js, od, stem):
    od.mkdir(parents=True, exist_ok=True)
    (od / f"{stem}.json").write_text(json.dumps(js, indent=1, default=str))
    with open(od / f"{stem}_exactness.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["tier", "L", "t", "tau", "roles", "pairs", "mismatch_Z", "mismatch_bit_vs_Z", "mismatch_bit_vs_fraction",
                    "Z_min", "Z_max", "Z_eq_0", "BFV_TP", "BFV_FP", "BFV_FN", "BFV_TN", "retrieval_identical_to_plaintext"])
        for c in js["configs"]:
            for tinfo in c["taus"]:
                g = c["exactness"][tinfo["tau"]]
                w.writerow([c["tier"], c["L"], c["t"], tinfo["tau"], "; ".join(tinfo["roles"]), g["pairs"], g["mismatch_Z"],
                            g["mismatch_bit_vs_Z"], g["mismatch_bit_vs_fraction"], g["Zmin"], g["Zmax"], g["Z_eq_0"],
                            g["bfv"]["TP"], g["bfv"]["FP"], g["bfv"]["FN"], g["bfv"]["TN"], g["retrieval_identical"]])
    with open(od / f"{stem}_timing.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["tier", "L", "t", "operation", "n", "median_ms", "p95_ms", "mean_ms", "std_ms", "min_ms", "max_ms"])
        for c in js["configs"]:
            for k, s in list(c["timing_ms"].items()) + [(f"keygen:{k}", s) for k, s in c["keygen_ms"].items()]:
                if s.get("n"):
                    w.writerow([c["tier"], c["L"], c["t"], k, s["n"], s["median"], s["p95"], s["mean"], s["std"], s["min"], s["max"]])
    with open(od / f"{stem}_resources.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        skeys = sorted({k for c in js["configs"] for k in c["sizes"]})
        w.writerow(["tier", "L", "t", "wall_s", "process_cpu_s", "peak_rss_VmHWM_kib", "rss_end_kib", "ru_maxrss_cumulative_kib",
                    "mem_available_start_kib", "mem_available_end_kib", "swap_total_kib", "swap_free_start_kib",
                    "swap_free_end_kib", "loadavg1_start", "loadavg1_end", "ru_majflt_cumulative", "ru_nivcsw_cumulative"] + skeys)
        for c in js["configs"]:
            r = c["resources"]; s0, s1 = r["start"]["meminfo"], r["end"]["meminfo"]
            w.writerow([c["tier"], c["L"], c["t"], r["wall_s"], r["process_cpu_s"],
                        r["peak_rss_this_config_kib (VmHWM after clear_refs)"], r["end"].get("VmRSS_kib"),
                        r["ru_maxrss_process_cumulative_kib"], s0.get("MemAvailable_kib"), s1.get("MemAvailable_kib"),
                        s0.get("SwapTotal_kib"), s0.get("SwapFree_kib"), s1.get("SwapFree_kib"),
                        s0.get("loadavg_1_5_15", [""])[0], s1.get("loadavg_1_5_15", [""])[0],
                        r["ru_majflt_cumulative"], r["ru_nivcsw_cumulative"]] + [c["sizes"].get(k) for k in skeys])
    (od / f"{stem}.md").write_text(render_md(js))


def render_md(js):
    o = []
    p = o.append
    p(f"# WP4 — single-key BFV (C1) in OpenFHE — {js['data_label']} ({js['version']}, {js['date']})\n")
    p("**Label:** REAL 1000G chr22 background (WP1b, unchanged) + SYNTHETIC ClinVar spike-in (PLA2G6, M = 4, m = 2, p = 1.0, "
      "seed 0) + SYNTHETIC edge / boundary / malicious test vectors. Controlled benchmark, not clinical data. "
      "Z_i is decrypted only as a TEST of exactness; in C1 the key holder releases only the bit, in J1 Z_i is never decrypted. "
      "Every test query is a SYNTHETIC spike-in case on the REAL background (not a real patient query).\n")
    if js["args"]["strict_policy"]:
        p(f"**Strict mode (Q47 trade-off run, reported separately from the default run):** `--strict-policy --w-min "
          f"{'auto' if js['args']['w_min_auto'] else js['args']['w_min']}`. A query refused for a τ gets no answer for that τ; "
          "all pairs are still evaluated as a TEST of exactness, and the released answers are counted separately (§2, §6).\n")
    e = js["environment"]
    p(f"Script `{js['script']}` (sha256 `{js['script_sha256']}`). {e['cpu']}, {e['logical_cpus']} logical CPUs, "
      f"OMP_NUM_THREADS={e['OMP_NUM_THREADS']}, {e['os']}, Python {e['python']}, openfhe-python {e['openfhe_python']}, "
      f"numpy {e['numpy']}. Wall time {js['wall_s']} s. Arguments: `{json.dumps(js['args'])}`.\n")
    p(f"Inputs: SHA-256 of {len(js['inputs_sha256_before'])} input files identical to the manifests before and after the run: "
      f"**{js['inputs_unchanged']}**. REAL background columns identical to WP1b (cells differing): "
      + ", ".join(f"{k} {v}" for k, v in js["bg_diff_vs_wp1b"].items()) + ".\n")
    p("## 1. OpenFHE parameters (actual)\n")
    p("| tier | L | t | n | log2 q | security | depth | both_rows | rot keys + row swap | relin key | rot+swap keys | pk |")
    p("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        pr, s = c["params"], c["sizes"]
        p(f"| {c['tier']} | {c['L']} | {c['t']} | {pr['ring_dimension_n']} | {pr['log2_q']} | {pr['security_level']} | "
          f"{pr['multiplicative_depth']} | {c['both_rows']} | 12 + 1 ({s['n_automorphism_keys']} keys) | "
          f"{s['relin_key_bytes']/1024:.1f} KiB | {s['rotation12_plus_rowswap_keys_bytes']/1048576:.2f} MiB | {s['public_key_bytes']/1024:.1f} KiB |")
    p("\nRow-swap key is generated for every L because the binary check sums all n slots; the Z path uses it only when L = 8192.\n")
    p("**Noise headroom (empirical; openfhe-python exposes no BFV noise budget):** number of successive ×2 plaintext "
      "multiplications that still decrypt every slot exactly.\n")
    p("| tier | L | t | ciphertext | headroom (bits) |")
    p("|---|---|---|---|---|")
    for c in js["configs"]:
        for h in c["noise_headroom"]:
            p(f"| {c['tier']} | {c['L']} | {c['t']} | {h['ciphertext']} | {h['headroom_bits']} |")
    p("\n## 2. Exactness on all seed-0 test pairs (BFV bit vs plaintext I(Z ≥ 0) and vs Fraction J ≥ a/b)\n")
    p("| tier | L | t | τ = a/b | role | pairs | mismatch Z | mismatch bit (Z) | mismatch bit (Fraction) | Z range | BFV TP/FP/FN/TN | = plaintext | released TP/FP/FN/TN (refused = no answer) | refused pairs (positives) |")
    p("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        for tinfo in c["taus"]:
            g = c["exactness"][tinfo["tau"]]
            bf = g["bfv"]
            p(f"| {c['tier']} | {c['L']} | {c['t']} | {tinfo['tau']} | {'; '.join(tinfo['roles'])} | {g['pairs']} | {g['mismatch_Z']} | "
              f"{g['mismatch_bit_vs_Z']} | {g['mismatch_bit_vs_fraction']} | [{g['Zmin']}, {g['Zmax']}] | "
              f"{bf['TP']}/{bf['FP']}/{bf['FN']}/{bf['TN']} | {g['retrieval_identical']} | "
              + "/".join(str(g['released_refusal_as_no_match'][k]) for k in ('TP', 'FP', 'FN', 'TN'))
              + f" | {g['refused_pairs']} ({g['refused_positive_pairs']}) |")
    tot = sum(c["exactness"][ti["tau"]]["pairs"] for c in js["configs"] for ti in c["taus"])
    totm = sum(c["exactness"][ti["tau"]]["mismatch_bit_vs_Z"] + c["exactness"][ti["tau"]]["mismatch_Z"]
               for c in js["configs"] for ti in c["taus"])
    p(f"\nTotal pair × τ evaluations: {tot}; total Z + bit mismatches: {totm}. ⟨q,x_i⟩ decrypted and checked on every pair: "
      f"{js['args']['check_ip']} (mismatches: " + ", ".join(f"{c['tag']}/t={c['t']}: {c['mismatch_ip']}" for c in js["configs"]) + ").\n")
    p("Cross-check with WP4a (`" + WP4A_TAU_RUNS + "`, seed-0 test TP/FP/FN/TN for the same t and a/b):\n")
    for c in js["configs"]:
        p(f"- {c['tag']}, t={c['t']}: " + "; ".join(f"{r['objective']} {r['tau']}: WP4a {tuple(r['wp4a_seed0_test'].values())} vs BFV "
                                                     f"{tuple(r['bfv'].values())} → {'match' if r['match'] else 'MISMATCH'}"
                                                     for r in c["wp4a_seed0_crosscheck"]))
    p("\n## 3. Guard 2 (validated for every (L, t, τ) before any encryption)\n")
    p("| t | τ | expected | Guard 2 verdict | reason |")
    p("|---|---|---|---|---|")
    for g in js["guard2_table"]:
        p(f"| {g['t']} | {g['tau']} | {g['expected']} | {'accept' if g['ok'] else 'REJECT'} | {g['reason']} |")
    p("\n## 4. SYNTHETIC edge vectors |q| = |x_i| = 500 and forced negative controls\n")
    p("| tier | L | t | τ | pair | reps | Z_ref | Z exact | bit exact | policy accepted |")
    p("|---|---|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        for r in c["edge_vectors_SYNTHETIC"]["boundary"]:
            p(f"| {c['tier']} | {c['L']} | {c['t']} | {r['tau']} | {r['pair']} | {r['reps']} | {r['Z_ref']} | "
              f"{r['Z_match']}/{r['reps']} | {r['bit_match']}/{r['reps']} | {r['policy_accepted']}/{r['reps']} |")
    if js["args"]["force_wrap_demo"]:
        p("\nForced negative controls (Guard 2 bypassed ON PURPOSE with `--force-wrap-demo`; in normal operation they are refused "
          "before encryption):\n")
        p("| tier | L | t | τ | pair | Guard 2 would reject | Z_ref | |Z_ref| > (t−1)/2 | Z_dec | wrapped | bit ref → dec |")
        p("|---|---|---|---|---|---|---|---|---|---|---|")
        for c in js["configs"]:
            for n in c["edge_vectors_SYNTHETIC"]["forced_negative_controls"]:
                p(f"| {c['tier']} | {c['L']} | {c['t']} | {n['tau']} | {n['pair']} | {n['guard2_would_reject']} | {n['Z_ref']} | "
                  f"{n['Z_ref_outside_signed_range']} | {n['Z_dec']} | {n['wrapped']} | {n['bit_ref']} → {n['bit_dec']} |")
    p("\n## 5. Encrypted boundary tests Z = 0, −1, +1 (SYNTHETIC pairs; for L = 8192 they straddle rows 1/2)\n")
    p("| tier | L | t | τ | target Z | (c, u, v) | Z_dec | exact | bit (dec / Z / Fraction) |")
    p("|---|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        for r in c["boundary_tests_SYNTHETIC"]:
            if "Z_dec" in r:
                p(f"| {c['tier']} | {c['L']} | {c['t']} | {r['tau']} | {r['target_Z']} | {tuple(r['c_u_v'])} | {r['Z_dec']} | "
                  f"{r['Z_match']} | {r['bit_dec']} / {r['bit_ref_Z']} / {r['bit_ref_fraction']} |")
            else:
                p(f"| {c['tier']} | {c['L']} | {c['t']} | {r['tau']} | {r['target_Z']} | — | — | {r['status']} | — |")
    p("\n## 6. Query policy (Q30): |q| recomputed by the server, k = 3 random binary checks, w_min ≤ |q| ≤ w_max\n")
    wm = "auto (⌊b/a⌋+1 per τ)" if js["args"]["w_min_auto"] else js["args"]["w_min"]
    p(f"w_min = {wm} (value not fixed by @avip; 1 = Guard 1 only), w_max = {js['args']['w_max']}, "
      f"strict mode a·w_min > b enforced: {js['args']['strict_policy']}. The decision uses the DECRYPTED |q| and γ only.\n")
    p("| tier | L | t | test queries (REAL bg + SYNTHETIC spike-in) | accepted per τ (this run's policy) | decisions = plaintext expectation | |q| exact | γ exact (slot 0 / all n slots) | if strict with w_min = ⌊b/a⌋+1: queries refused per τ |")
    p("|---|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        pq = c["policy_queries"]
        strict = {tau: sum(1 for x in pq if x["q_weight"] < wmn) for tau, wmn in pq[0]["strict_wmin_required_by_tau"].items()}
        acc = {tau: sum(x["accepted_by_tau"][tau] for x in pq) for tau in pq[0]["accepted_by_tau"]}
        p(f"| {c['tier']} | {c['L']} | {c['t']} | {len(pq)} (|q| {min(x['q_weight'] for x in pq)}–{max(x['q_weight'] for x in pq)}) | "
          + "; ".join(f"{k}: {v}/{len(pq)}" for k, v in acc.items())
          + f" | {c['policy_ok']['decisions_per_tau_match_plaintext_expectation']} | {c['policy_ok']['norm_exact']} | "
          f"{c['policy_ok']['gamma_exact']} / {c['policy_ok']['gamma_all_slots_exact']} | "
          + "; ".join(f"{k}: {v}/{len(pq)}" for k, v in strict.items()) + " |")
    p("\nMalicious query kinds (SYNTHETIC): non-binary queries must fail the binary check; binary queries with |q| = 0 or "
      "|q| = w_max + 1 pass the binary check (γ = 0) and must be refused on the decrypted |q| (`norm_out_of_range`). "
      "γ decrypted must equal the plaintext γ in slot 0 and in all n slots:\n")
    p("| tier | L | t | kind | refused | expected reason present | decrypted |q| | γ exact (slot 0 / all slots) | non-zero γ out of 3 (per rep) |")
    p("|---|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        kinds = {}
        for r in c["malicious_query_tests_SYNTHETIC"]:
            kinds.setdefault(r["kind"], []).append(r)
        for k, rs in kinds.items():
            ex = sum((r["expected_reason"] is None and not r["reasons"]) or (r["expected_reason"] in r["reasons"]) for r in rs)
            p(f"| {c['tier']} | {c['L']} | {c['t']} | {k} | {sum(r['refused'] for r in rs)}/{len(rs)} | {ex}/{len(rs)} | "
              f"{sorted({r['q_norm_decrypted'] for r in rs})} | {sum(r['gamma_exact'] for r in rs)}/{len(rs)} / "
              f"{sum(r['gamma_all_slots_exact'] for r in rs)}/{len(rs)} | {[r['n_nonzero_gamma'] for r in rs]} |")
    p("\n## 7. Layout and row-swap controls\n")
    for c in js["configs"]:
        lc, rs = c["layout_check"], c["row_swap_control"]
        s = (f"- {c['tag']}, t={c['t']}: [[Z]] slots < L equal Z: {lc['slots_lt_L_equal_Z']}/{lc['slots_lt_L']}; slots ≥ L equal 0: "
             f"{lc['slots_ge_L_equal_0']}/{lc['slots_ge_L']}")
        if "control_misaligned_norm" in lc:
            cm = lc["control_misaligned_norm"]
            s += f"; control (row swap on |q| only): row-2 slots = −a|q| = {cm['expected_row2']}: {cm['row2_slots_equal_minus_a_q']}/{cm['row2_slots']}"
        if rs:
            s += (f"; row-swap control (true c = {rs['true_c']}, {rs['c_in_row2']} in row 2): with swap {rs['slot0_with_row_swap']}, "
                  f"without {rs['slot0_without_row_swap']}")
        p(s)
    p("\n## 8. Latency (ms; OMP_NUM_THREADS=1; separate timers; server_eval_per_pair = EvalMult + slot sum + affine Z for "
      "one τ, one sample per unique pair) — median / p95 / mean ± std (n)\n")
    p("v4 (REV26 M3): `query_encrypt` and `db_encrypt_*` = library MakePackedPlaintext + Encrypt only (also split into "
      "`*_encode` and `*_Encrypt_only`); the Python conversion of the slot vector (centre lift + list) is timed apart in "
      "`*_python_convert`. `policy_binary_check_*` = library ops only (r drawn signed; its list conversion is "
      "`policy_r_python_convert_one`). Warm-up samples (" + str(js["args"]["warmup"]) + " per path) are excluded here and kept in the raw timing CSV.\n")
    keys = ["query_encrypt_ms", "query_python_convert_ms", "policy_norm_recompute_ms", "policy_binary_check_one_ms",
            "policy_r_python_convert_one_ms", "policy_binary_check_k_total_ms",
            "policy_decrypt_norm_and_gamma_ms", "evalmult_ct_ct_ms", "slot_sum_ms", "affine_Z_one_tau_ms",
            "server_eval_per_pair_ms", "decrypt_Z_test_only_ms", "db_encrypt_vector_ms", "db_python_convert_vector_ms",
            "db_encrypt_norm_broadcast_ms", "db_python_convert_norm_ms"]
    p("| tier | L | t | " + " | ".join(k.replace("_ms", "") for k in keys) + " |")
    p("|---|---|---|" + "---|" * len(keys))
    for c in js["configs"]:
        cells = []
        for k in keys:
            s = c["timing_ms"][k]
            cells.append(f"{s['median']} / {s['p95']} / {s['mean']} ± {s['std']} ({s['n']})" if s.get("n") else "—")
        p(f"| {c['tier']} | {c['L']} | {c['t']} | " + " | ".join(cells) + " |")
    p("\nKey generation (median over repetitions after one warm-up):\n")
    p("| tier | L | t | pk/sk | relin key | 12 rotation keys | row-swap key |")
    p("|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        k = c["keygen_ms"]
        p(f"| {c['tier']} | {c['L']} | {c['t']} | {k['keygen_pk_sk_ms']['median']} | {k['relin_key_ms']['median']} | "
          f"{k['rotation_keys_12_ms']['median']} | {k['row_swap_key_ms']['median']} |")
    p("\nOnline time per query from the medians = query encryption + |q| recompute + k binary checks + key-holder policy "
      "decryption + N × server_eval_per_pair (Z decryption by the key holder listed separately):\n")
    p("| tier | L | t | N | online (ms) | + N × decrypt Z (ms) |")
    p("|---|---|---|---|---|---|")
    for c in js["configs"]:
        for nm, v in c["online_per_query_from_medians"].items():
            p(f"| {c['tier']} | {c['L']} | {c['t']} | {v['N']} ({nm}) | {v['online_ms_excluding_Z_decrypt']} | {v['plus_key_holder_Z_decrypt_ms']} |")
    p("\n## 9. Sizes (binary serialisation)\n")
    p("| tier | L | t | record vector ct | record norm ct (broadcast) | per patient | query ct (vector only) | Z ct | γ ct |")
    p("|---|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        s = c["sizes"]
        p(f"| {c['tier']} | {c['L']} | {c['t']} | {s['ct_record_vector_bytes']/1024:.1f} KiB | "
          f"{s['ct_record_norm_broadcast_bytes']/1024:.1f} KiB | {s['ct_per_patient_bytes']/1024:.1f} KiB | "
          f"{s['ct_query_vector_bytes']/1024:.1f} KiB | {s['ct_Z_bytes']/1024:.1f} KiB | {s['ct_gamma_bytes']/1024:.1f} KiB |")
    p("\n## 9b. Resources and machine state (per tier × L × t)\n")
    e = js["environment"]; m0 = e["memory_at_start"]
    p(f"Machine: {e['cpu']}, {e['logical_cpus']} logical CPUs (affinity {e.get('sched_affinity_cpus')}), governor "
      f"{e.get('cpu_governor')}, max {e.get('cpu_max_khz')} kHz; RAM total {m0.get('MemTotal_kib', 0)/1048576:.1f} GiB, "
      f"available at start {m0.get('MemAvailable_kib', 0)/1048576:.1f} GiB; swap {m0.get('SwapTotal_kib', 0)/1048576:.1f} GiB "
      f"total, {m0.get('SwapFree_kib', 0)/1048576:.2f} GiB free at start; loadavg {m0.get('loadavg_1_5_15')}. "
      f"{e['os']}; Python {e['python']}; openfhe-python {e['openfhe_python']}; numpy {e['numpy']}; "
      f"OMP_NUM_THREADS={e['OMP_NUM_THREADS']}.\n")
    p("| tier | L | t | wall (s) | process CPU (s) | peak RSS this config (MiB) | swap free start→end (GiB) | "
      "MemAvailable start→end (GiB) | loadavg1 start→end |")
    p("|---|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        r = c["resources"]; s0, s1 = r["start"]["meminfo"], r["end"]["meminfo"]
        hwm = r["peak_rss_this_config_kib (VmHWM after clear_refs)"]
        p(f"| {c['tier']} | {c['L']} | {c['t']} | {r['wall_s']} | {r['process_cpu_s']} | "
          f"{(hwm or 0)/1024:.0f} | {s0.get('SwapFree_kib', 0)/1048576:.2f}→{s1.get('SwapFree_kib', 0)/1048576:.2f} | "
          f"{s0.get('MemAvailable_kib', 0)/1048576:.1f}→{s1.get('MemAvailable_kib', 0)/1048576:.1f} | "
          f"{s0.get('loadavg_1_5_15', ['?'])[0]}→{s1.get('loadavg_1_5_15', ['?'])[0]} |")
    pe = js["process_end"]
    p(f"\nWhole run: wall {js['wall_s']} s, process CPU {js['process_cpu_s']} s, ru_maxrss {pe['ru_maxrss_kib']/1024:.0f} MiB, "
      f"major page faults {pe['ru_majflt']}, involuntary context switches {pe['ru_nivcsw']}. All inputs are loaded before the "
      "first configuration, so the per-config peak RSS includes every tier's matrices.\n")
    p("Raw data (gzip CSV, streamed during the run; columns in the JSON `raw_files`):\n")
    for k, v in js["raw_files"].items():
        p(f"- `{v['path']}`: {v['data_rows']} rows, {v['bytes_gz']} bytes, sha256 `{v['sha256']}`")
    p("\n## 10. Limitations (written, not claimed closed)\n")
    p("- Single key (C1): the key holder decrypts Z_i for every record and |q|, so it learns c_i = (Z_i + a(|q| + |x_i|))/(a+b) "
      "for all i and |q| (also as max_i(−Z_i/a − |x_i|)); on binary, sparse queries zero-row peeling recovers much of q "
      "(CLAUDE.md §7 2026-12-01, SYNTHETIC reviewer numbers). Closed only in J1 (3-of-3 + Enc2Share + MPC).")
    p("- q stays hidden from the key holder only if the cloud does not forward [[q]] (cloud ⟂ key holder); the r of the binary "
      "check must be chosen after [[q]] by a party not colluding with the clinician. Here r comes from a seeded generator "
      "(reproducibility); a deployment needs fresh CSPRNG coins.")
    p("- No slot masking in C1 (all used slots of [[Z]] hold copies of Z). J1 must mask all of R_t before Enc2Share.")
    p("- The binary check validates the VALUES of q only, not the ciphertext form (IND-CPA^D, malformed noise: Cheon et al. "
      "CCS 2024, Checri et al. CRYPTO 2024) — not addressed.")
    p("- Query budget B and authentication are not implemented here (counter at the key holder; assumption).")
    m0 = js["environment"]["memory_at_start"]
    p(f"- Machine conditions (recorded automatically, §9b): CPU governor `{js['environment'].get('cpu_governor')}` (frequency "
      f"scaling not pinned), swap {m0.get('SwapFree_kib', 0)/1048576:.2f} of {m0.get('SwapTotal_kib', 0)/1048576:.1f} GiB free "
      f"at start (swap filled by OTHER processes), MemAvailable {m0.get('MemAvailable_kib', 0)/1048576:.1f} GiB, loadavg "
      f"{m0.get('loadavg_1_5_15')}; this process: major page faults {js['process_end']['ru_majflt']}, CPU/wall "
      f"{js['process_cpu_s']}/{js['wall_s']} s. Latencies are single-thread numbers on a shared desktop, not a dedicated "
      "benchmark machine; a final C1 table should be re-measured on an idle machine with a fixed governor.")
    p("- Out of scope, noted only: older WP2 P6 scripts (`scripts/sandbox/fhe_genomic_sandbox.py`, "
      "`experiments/scripts/jaccard_edge_and_range_check.py`) still hold the older Guard-2 claim/form (REV26 m6); they are not used by WP4.")
    p("\n## 11. Automatic checks (all feed the exit code)\n")
    for k, v in js["overall_checks"].items():
        p(f"- {k}: {'PASS' if v else 'FAIL'}")
    p(f"\nExit code: {js['exit_code']}")
    return "\n".join(o) + "\n"


# ============================================================================ main
def env_metadata():
    cpu = "unknown"
    try:
        for line in open("/proc/cpuinfo"):
            if line.startswith("model name"):
                cpu = line.split(":", 1)[1].strip(); break
    except OSError:
        pass
    env = {"cpu": cpu, "logical_cpus": os.cpu_count(), "os": platform.platform(), "python": sys.version.split()[0],
           "openfhe_python": ofhe.__version__, "numpy": np.__version__,
           "OMP_NUM_THREADS": os.environ.get("OMP_NUM_THREADS"), "venv": sys.prefix,
           "hostname_hash": hashlib.sha256(platform.node().encode()).hexdigest()[:12],
           "memory_at_start": meminfo()}
    for key, path in (("cpu_governor", "/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor"),
                      ("cpu_max_khz", "/sys/devices/system/cpu/cpu0/cpufreq/cpuinfo_max_freq")):
        try:
            env[key] = open(path).read().strip()
        except OSError:
            env[key] = None
    try:
        env["openfhe_native_version"] = ofhe.GetNativeVersion() if hasattr(ofhe, "GetNativeVersion") else None
    except Exception as e:      # recorded, not swallowed
        env["openfhe_native_version"] = f"error: {type(e).__name__}"
    try:
        env["sched_affinity_cpus"] = len(os.sched_getaffinity(0))
    except AttributeError:
        env["sched_affinity_cpus"] = None
    return env


def input_hashes(manifest, tiers, Ls):
    out = {}
    for tier in tiers:
        for L in Ls:
            f = manifest["files"][f"{tier}_L{L}"]
            for k in ("npy", "rows_tsv", "reserved_cols_tsv", "pairs_test_tsv"):
                out[f[k]] = sha256(REPO / f[k])
            for rel in (f"carrier_bg_{tier}_L{L}_REAL.npy", f"panel_{tier}_L{L}_REAL.tsv", f"samples_{tier}_L{L}_REAL.tsv"):
                out[f"{WP1B_DIR}/{rel}"] = sha256(REPO / WP1B_DIR / rel)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data-label", required=True, choices=DATA_LABELS)
    ap.add_argument("--manifest", default=f"{WP4A_DIR}/manifest_SYNTHETIC.json")
    ap.add_argument("--tiers", nargs="+", default=["JPT", "EAS"], choices=["JPT", "EAS", "ALL"])
    ap.add_argument("--L", type=int, nargs="+", default=[4096, 8192])
    ap.add_argument("--plain-modulus", type=int, nargs="+", default=[1032193, 65537])
    ap.add_argument("--w-max", type=int, default=500)
    ap.add_argument("--w-min", default="1", help="int >= 1, or 'auto' (per tau: floor(b/a)+1, the smallest w_min with "
                                               "a*w_min > b; only with --strict-policy)")
    ap.add_argument("--strict-policy", action="store_true", help="enforce a*w_min > b (Q47: optional strict mode)")
    ap.add_argument("--k-checks", type=int, default=3)
    ap.add_argument("--extra-taus", nargs="*", default=[], help="a/b@t; must pass Guard 2 (fail-fast)")
    ap.add_argument("--force-wrap-demo", action="store_true",
                    help="TEST ONLY: evaluate the Guard-2 negative controls on SYNTHETIC edge vectors to show the wrap-around")
    ap.add_argument("--keygen-reps", type=int, default=5)
    ap.add_argument("--warmup", type=int, default=3)
    ap.add_argument("--stress-reps", type=int, default=20)
    ap.add_argument("--malicious-reps", type=int, default=3)
    ap.add_argument("--no-check-ip", dest="check_ip", action="store_false")
    ap.add_argument("--seed", type=int, default=20261206)
    ap.add_argument("--version", default="v4")
    ap.add_argument("--out-dir", default=None)
    args = ap.parse_args()
    today = datetime.date.today().isoformat()

    # ---------------- N2: validate everything before any encryption
    args.w_min_auto = str(args.w_min).strip().lower() == "auto"
    if args.w_min_auto:
        if not args.strict_policy:
            raise ValueError("--w-min auto is only meaningful with --strict-policy")
        args.w_min = 1                                  # placeholder; the per-tau value is floor(b/a)+1 (wmin_for)
    else:
        args.w_min = int(args.w_min)
    if args.w_max < 1 or args.w_min < 1 or args.w_min > args.w_max:
        raise ValueError("need 1 <= w_min <= w_max")
    for spec in args.extra_taus:                        # m3: an --extra-taus entry must name a t that is run
        tau_s, t_s = spec.split("@")
        if int(t_s) not in args.plain_modulus:
            raise ValueError(f"--extra-taus {spec}: t={t_s} is not in --plain-modulus {args.plain_modulus}")
    if args.k_checks < 1:
        raise ValueError("--k-checks must be >= 1")
    for L in args.L:
        check_L(L)
    for t in args.plain_modulus:
        validate_plain_modulus(t)
        if t not in BOUNDARY:
            raise ValueError(f"t={t}: no locked boundary/negative list for this modulus")
    manifest = json.loads((REPO / args.manifest).read_text())
    if manifest["label"] != args.data_label:
        raise ValueError(f"--data-label {args.data_label} does not match manifest label {manifest['label']}")
    guard2_table = []
    for t in args.plain_modulus:
        for L in args.L:
            for tier in args.tiers:
                for tt in tau_list(manifest, f"{tier}_L{L}", t, L, args):
                    ok, why = guard2(*tt["ab"], t, args.w_max, L)
                    if not ok:
                        raise ValueError(f"{tier}_L{L} t={t}: tau {tt['ab']} ({tt['roles']}) fails Guard 2 before encryption: {why}")
        # M2 (REV26): the locked set is built per t (every tau evaluated at this t + the manifest stress taus of this t);
        # dedup is per (t, tau), so a tau proposed for another t first can no longer hide a locked tau of this t
        locked = {tt["ab"] for L in args.L for tier in args.tiers for tt in tau_list(manifest, f"{tier}_L{L}", t, L, args)}
        locked |= {(e["a"], e["b"]) for e in manifest["wp4_proposed_ab_PROPOSAL_ONLY"]
                   if e["t"] == t and e["role"].startswith("stress_guard2")}
        seen = set()
        cand = [(e["a"], e["b"]) for e in manifest["wp4_proposed_ab_PROPOSAL_ONLY"] if not e["role"].startswith("negative")]
        for ab in sorted(locked) + cand:                              # informational: every proposed tau, checked at this t
            if (t, ab) in seen:
                continue
            seen.add((t, ab))
            ok, why = guard2(*ab, t, args.w_max, max(args.L))
            exp = "pass (locked for this t)" if ab in locked else "informational"
            guard2_table.append({"t": t, "tau": f"{ab[0]}/{ab[1]}", "expected": exp, "ok": ok, "reason": why})
        for ab in NEGATIVE[t] + [(2, 4), (3, 2), (0, 1)]:
            ok, why = guard2(*ab, t, args.w_max, max(args.L))
            guard2_table.append({"t": t, "tau": f"{ab[0]}/{ab[1]}", "expected": "REJECT (negative control)", "ok": ok, "reason": why})

    before = input_hashes(manifest, args.tiers, args.L)
    data = {(tier, L): load_inputs(manifest, tier, L, args) for tier in args.tiers for L in args.L}
    rng = np.random.default_rng(args.seed)
    script = Path(__file__).resolve()
    js = {"data_label": args.data_label, "date": today, "version": args.version,
          "brief": "research_management/task_specs/WP4_bfv_singlekey_openfhe_REAL.md",
          "script": os.path.relpath(script, REPO), "script_sha256": sha256(script), "args": vars(args),
          "environment": env_metadata(), "manifest": args.manifest, "manifest_sha256": sha256(REPO / args.manifest),
          "selftests": selftests(args), "guard2_table": guard2_table,
          "bg_diff_vs_wp1b": {f"{k[0]}_L{k[1]}": v["bg_diff_vs_wp1b"] for k, v in data.items()},
          "input_summary": {f"{k[0]}_L{k[1]}": {"rows": v["n_rows"], "cases_SYNTHETIC": v["n_cases"], "pairs": len(v["pairs"]),
                                                "L_background": v["Lbg"], "panel_cols_checked": v["panel_cols_checked"],
                                                "signature_keys": v["signature_keys"]} for k, v in data.items()},
          "configs": []}
    global RAW
    od = Path(args.out_dir) if args.out_dir else REPO / f"experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_{today}"
    stem = f"wp4_bfv_singlekey_{args.data_label}_{args.version}_{today}"
    od.mkdir(parents=True, exist_ok=True)
    RAW = RawSink(od, stem)
    js["process_after_loading_inputs"] = {**proc_status(), "ru_maxrss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    t_all = time.perf_counter()
    cpu_all = time.process_time()
    for tier in args.tiers:
        for L in args.L:
            for t in args.plain_modulus:
                RAW.ctx = {"tier": tier, "L": L, "t": t}
                res0 = {"meminfo": meminfo(), "peak_reset": reset_peak_rss(), **proc_status()}
                t0 = time.perf_counter(); c0 = time.process_time()
                cfg = run_config(data[(tier, L)], t, manifest, args, rng)
                cfg["wall_s"] = round(time.perf_counter() - t0, 1)
                ru = resource.getrusage(resource.RUSAGE_SELF)
                cfg["resources"] = {"wall_s": cfg["wall_s"], "process_cpu_s": round(time.process_time() - c0, 1),
                                    "start": res0, "end": {"meminfo": meminfo(), **proc_status()},
                                    "peak_rss_this_config_kib (VmHWM after clear_refs)": proc_status().get("VmHWM_kib"),
                                    "ru_maxrss_process_cumulative_kib": ru.ru_maxrss,
                                    "ru_majflt_cumulative": ru.ru_majflt, "ru_nvcsw_cumulative": ru.ru_nvcsw,
                                    "ru_nivcsw_cumulative": ru.ru_nivcsw}
                if "skipped" in cfg:
                    js.setdefault("skipped_configs", []).append(cfg)
                    print(f"{tier} L={L} t={t}: {cfg['skipped']}", flush=True)
                    continue
                js["configs"].append(cfg)
                tm = cfg["timing_ms"]
                print(f"{tier} L={L} t={t} log2q={cfg['params']['log2_q']} pairs={cfg['pairs_evaluated']}/{cfg['pairs_total']} "
                      f"taus={len(cfg['taus'])} mismatch Z/bit=" +
                      ",".join(f"{k}:{g['mismatch_Z']}/{g['mismatch_bit_vs_Z']}" for k, g in cfg["exactness"].items()) +
                      f" | q_enc {tm['query_encrypt_ms']['median']} ms, eval/pair {tm['server_eval_per_pair_ms']['median']} ms "
                      f"(p95 {tm['server_eval_per_pair_ms']['p95']}), policy k=3 {tm['policy_binary_check_k_total_ms']['median']} ms"
                      f" | headroom {[h['headroom_bits'] for h in cfg['noise_headroom']]} | wall {cfg['wall_s']} s", flush=True)
                print(f"   checks: {cfg['checks']}", flush=True)
    js["wall_s"] = round(time.perf_counter() - t_all, 1)
    js["process_cpu_s"] = round(time.process_time() - cpu_all, 1)
    ru = resource.getrusage(resource.RUSAGE_SELF)
    js["process_end"] = {**proc_status(), "ru_maxrss_kib": ru.ru_maxrss, "ru_majflt": ru.ru_majflt,
                         "ru_nvcsw": ru.ru_nvcsw, "ru_nivcsw": ru.ru_nivcsw, "meminfo": meminfo()}
    RAW.close()
    js["raw_files"] = {k: {"path": os.path.relpath(p_, REPO) if str(p_).startswith(str(REPO)) else str(p_),
                           "data_rows": RAW.rows[k], "bytes_gz": p_.stat().st_size, "sha256": sha256(p_),
                           "columns": RAW_COLS[k]} for k, p_ in RAW.paths.items()}
    after = input_hashes(manifest, args.tiers, args.L)
    js["inputs_sha256_before"], js["inputs_sha256_after"] = before, after
    js["inputs_unchanged"] = before == after
    overall = {"selftests_all_rejected": all(s["rejected"] for s in js["selftests"]),
               "guard2_negative_controls_rejected": all(not g["ok"] for g in guard2_table if g["expected"].startswith("REJECT")),
               "guard2_locked_taus_pass": all(g["ok"] for g in guard2_table if g["expected"].startswith("pass")),
               "inputs_unchanged": js["inputs_unchanged"],
               "real_background_identical_to_wp1b": all(v == 0 for v in js["bg_diff_vs_wp1b"].values()),
               "raw_pairs_rows_equal_pair_x_tau_evaluations": js["raw_files"]["pairs"]["data_rows"] ==
               sum(g["pairs"] for c in js["configs"] for g in c["exactness"].values()),
               "raw_timing_has_one_eval_sample_per_evaluated_pair": all(
                   c["timing_ms"]["server_eval_per_pair_ms"]["n"] == c["pairs_evaluated"] for c in js["configs"])}
    overall["at_least_one_config_evaluated"] = bool(js["configs"])        # M4: never index an empty list
    for k in sorted({k for c in js["configs"] for k in c["checks"]}):
        overall[k] = all(c["checks"].get(k, True) for c in js["configs"])
    js["overall_checks"] = overall
    js["exit_code"] = 0 if all(overall.values()) else 1
    write_outputs(js, od, stem)
    print(f"overall checks: {overall}")
    print(f"wrote {os.path.relpath(od / (stem + '.json'), REPO)} (+ .md, _exactness.csv, _timing.csv, _resources.csv, _raw_*.csv.gz); exit code {js['exit_code']}")
    return js["exit_code"]


if __name__ == "__main__":
    sys.exit(main())
