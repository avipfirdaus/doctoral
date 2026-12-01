#!/usr/bin/env python3
"""
binary_check_order_openfhe.py — T2 / REV12b R1(c) (2026-11-27): does the multiplication ORDER of the Q30
random binary check decrypt correctly in OpenFHE BFV at depth 1?

  order A (literal):  EvalMult(EvalSub(EvalMult(ct_q, ct_q), ct_q), pt_r)       then slot-sum
  order B (REV12b):   EvalMult(EvalMult(ct_q, pt_r), EvalSub(ct_q, pt_m))        then slot-sum
     pt_m = all-ones (as REV12b) or 1_L (ones only in slots < L; R1(a) fix B: slot j >= L contributes r_j q_j^2).
     B with 1_L is exactly the v3 proposal form Σ_j (r_j q_j)(q_j − m_j) evaluated as (r⊙q)⊙(q − m).

Slot-sum = 12 column rotations + row swap (all n = 8192 slots). Success criterion: decrypted slot 0 equals the
plaintext expectation S = Σ_j r_j q_j (q_j − m_j) mod t EXACTLY (so a noise-garbled nonzero is NOT counted as a
correct rejection). SYNTHETIC inputs only, seeded. Single-key, test-only decryption.

Run with the project venv:
  ~/.venvs/doctoral-openfhe/bin/python experiments/scripts/binary_check_order_openfhe.py \
      --out experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27 --reps 10
"""
import argparse
import json
import math
import os
import random
import time

import openfhe as ofhe

N = 8192
ROW = N // 2
SWAP = 2 * N - 1
SEED = 20261127


def ctx(t, depth):
    p = ofhe.CCParamsBFVRNS()
    p.SetPlaintextModulus(t)
    p.SetMultiplicativeDepth(depth)
    p.SetBatchSize(N)
    p.SetSecurityLevel(ofhe.SecurityLevel.HEStd_128_classic)
    cc = ofhe.GenCryptoContext(p)
    for f in (ofhe.PKESchemeFeature.PKE, ofhe.PKESchemeFeature.KEYSWITCH,
              ofhe.PKESchemeFeature.LEVELEDSHE, ofhe.PKESchemeFeature.ADVANCEDSHE):
        cc.Enable(f)
    kp = cc.KeyGen()
    cc.EvalMultKeyGen(kp.secretKey)
    cc.EvalRotateKeyGen(kp.secretKey, [1 << k for k in range(12)])
    smap = cc.EvalAutomorphismKeyGen(kp.secretKey, [SWAP])
    return cc, kp, smap


def slot_sum(cc, ct, smap):
    for k in range(12):
        ct = cc.EvalAdd(ct, cc.EvalRotate(ct, 1 << k))
    return cc.EvalAdd(ct, cc.EvalAutomorphism(ct, SWAP, smap))


def signed(vals, t):
    return [v % t - t if v % t > (t - 1) // 2 else v % t for v in vals]


def make_q(kind, rng, L, t):
    q = [0] * N
    if kind == "binary_valid":
        for j in rng.sample(range(L), 60):
            q[j] = 1
    elif kind == "one_slot_2":
        for j in rng.sample(range(L), 60):
            q[j] = 1
        q[rng.randrange(L)] = 2
    elif kind == "unused_row_ones":          # R1(a): 1s in slots L..n-1
        for j in rng.sample(range(L), 5):
            q[j] = 1
        for j in range(L, L + 19):
            q[j] = 1
    elif kind == "dense_random":
        q = [rng.randrange(t) for _ in range(N)]
    return q


def run(t, depth, reps, L, rng):
    cc, kp, smap = ctx(t, depth)
    logq = round(math.log2(int(cc.GetModulus())), 2)
    ones = cc.MakePackedPlaintext([1] * N)
    ones_L = cc.MakePackedPlaintext([1] * L + [0] * (N - L))
    out = {"t": t, "depth": depth, "log2_q": logq, "reps": reps, "L": L, "cases": {}}
    kinds = ["binary_valid", "one_slot_2"] + (["unused_row_ones"] if L < N else []) + ["dense_random"]
    for kind in kinds:
        cnt = {"A_literal": 0, "B_allones": 0, "B_ones_L": 0}
        verdicts = {"A_literal": [], "B_allones": [], "B_ones_L": []}
        tms = {k: 0.0 for k in cnt}
        for _ in range(reps):
            q = make_q(kind, rng, L, t)
            r = [rng.randrange(t) for _ in range(N)]
            # MakePackedPlaintext wants values in the signed range
            ct_q = cc.Encrypt(kp.publicKey, cc.MakePackedPlaintext(signed(q, t)))
            pt_r = cc.MakePackedPlaintext(signed(r, t))
            exp_all = sum(ri * qi * (qi - 1) for ri, qi in zip(r, q)) % t
            mL = [1] * L + [0] * (N - L)
            exp_L = sum(ri * qi * (qi - mi) for ri, qi, mi in zip(r, q, mL)) % t
            for name in cnt:
                t0 = time.perf_counter()
                if name == "A_literal":
                    c = cc.EvalMult(cc.EvalSub(cc.EvalMult(ct_q, ct_q), ct_q), pt_r)
                    exp = exp_all
                elif name == "B_allones":
                    c = cc.EvalMult(cc.EvalMult(ct_q, pt_r), cc.EvalSub(ct_q, ones))
                    exp = exp_all
                else:
                    c = cc.EvalMult(cc.EvalMult(ct_q, pt_r), cc.EvalSub(ct_q, ones_L))
                    exp = exp_L
                c = slot_sum(cc, c, smap)
                tms[name] += time.perf_counter() - t0
                try:
                    pt = cc.Decrypt(kp.secretKey, c)
                    pt.SetLength(1)
                    got = pt.GetPackedValue()[0] % t
                except Exception as e:      # decryption failure is recorded as incorrect
                    got = None
                ok = got == exp
                cnt[name] += ok
                verdicts[name].append({"expected_pass": exp == 0, "decrypted_pass": (got == 0) if got is not None else None,
                                       "exact": ok})
        out["cases"][kind] = {"exact_correct": cnt,
                              "check_says_pass": {k: sum(1 for v in verdicts[k] if v["decrypted_pass"]) for k in cnt},
                              "expected_pass": {k: sum(1 for v in verdicts[k] if v["expected_pass"]) for k in cnt},
                              "mean_eval_ms": {k: round(1e3 * tms[k] / reps, 1) for k in cnt}}
        c = out["cases"][kind]
        print(f"L={L} t={t} depth={depth} log2q={logq} {kind:16s} exact/{reps}: {cnt}  check-pass: {c['check_says_pass']}  "
              f"expected-pass: {c['expected_pass']}  ms: {c['mean_eval_ms']}")
    ofhe.ClearEvalMultKeys()
    cc.ClearEvalAutomorphismKeys()
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--reps", type=int, default=10)
    a = ap.parse_args()
    rng = random.Random(SEED)
    print(f"binary_check_order_openfhe.py — SYNTHETIC — seed {SEED} — n={N}, L in {{4096, 8192}}, HEStd_128_classic")
    res = []
    # v3 form Σ_j (r_j q_j)(q_j − m_j), m = 1 on panel slots (< L), 0 outside = "B_ones_L"; for L = 8192, m = all-ones
    for L, depth in ((4096, 1), (8192, 1), (4096, 2)):
        for t in (65537, 1032193):
            res.append(run(t, depth, a.reps, L, rng))
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "binary_check_order_openfhe_SYNTHETIC_2026-11-27.json"), "w") as fh:
        json.dump({"label": "SYNTHETIC", "seed": SEED, "openfhe": getattr(ofhe, "__version__", "1.6.1?"),
                   "results": res}, fh, indent=1)


if __name__ == "__main__":
    main()
