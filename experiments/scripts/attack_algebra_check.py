#!/usr/bin/env python3
"""
attack_algebra_check.py — T2 (2026-11-27): exact verification of the 1-bit probe-attack algebra,
the tau_min condition, Guard-2 interaction and the C1 (Q30) query-policy checks.

SYNTHETIC ONLY: every vector here is generated (exhaustive small-L enumeration or seeded random draws).
No VCF / REAL data is read. Python standard library only (fractions.Fraction for exact rationals).

Notation (CLAUDE.md §3A): u = |q|, v = |x_i|, c = <q, x_i>, tau = a/b reduced, 0 < tau <= 1,
J = c / (u + v - c), Z = (a+b) c - a (u+v), bit = 1(Z >= 0) <=> J >= tau (valid when u >= 1).

Usage (repo root):
  python3 experiments/scripts/attack_algebra_check.py \
      --out experiments/results/attack_algebra_check_SYNTHETIC_2026-11-27
"""
import argparse
import itertools
import json
import math
import os
import random
import sys
import time
from fractions import Fraction as F

SEED = 20261127
RESULTS = []          # list of dicts: id, claim, verdict, checked, counterexample, note


def record(cid, claim, ok, checked, counterexample=None, note=""):
    RESULTS.append({"id": cid, "claim": claim, "verdict": "PASS" if ok else "FAIL",
                    "checked": checked, "counterexample": counterexample, "note": note})
    tag = "PASS" if ok else "FAIL"
    print(f"[{tag}] {cid}: {claim}  (checked: {checked})")
    if counterexample is not None:
        print(f"        counterexample: {counterexample}")
    if note:
        print(f"        note: {note}")


# ---------------------------------------------------------------- primitives
def taus(bmax):
    """All reduced tau = a/b in (0, 1] with b <= bmax."""
    return sorted({F(a, b) for b in range(1, bmax + 1) for a in range(1, b + 1)})


def zbit(u, v, c, tau):
    a, b = tau.numerator, tau.denominator
    return 1 if (a + b) * c - a * (u + v) >= 0 else 0


def jac(u, v, c):
    return F(c, u + v - c)


def cstar(u, v, tau):
    """Smallest intersection c that gives bit 1: ceil(tau (u+v) / (1+tau))."""
    s = tau * (u + v) / (1 + tau)
    return math.ceil(s)


def r_min_closed(tau, wmin, v):
    """Closed form (this work): minimum number r of known positives (other than j) so that ONE query
    q = {j} ∪ R ∪ D with |q| >= w_min returns exactly x_ij. None if infeasible (v < tau*w_min)."""
    if v < tau * wmin:
        return None
    return math.ceil(max(tau * (wmin + v) / (1 + tau), tau * v)) - 1


def r_min_bruteforce(tau, wmin, v, umax):
    """Search all (u, r) with 0 <= r <= v-1, r+1 <= u, wmin <= u <= umax; world x_j=1 has c=r+1,
    world x_j=0 has c=r (same u, same v). Attack valid iff bit(world1)=1 and bit(world0)=0."""
    best = None
    for u in range(max(wmin, 1), umax + 1):
        for r in range(0, min(v - 1, u - 1) + 1):
            if zbit(u, v, r + 1, tau) == 1 and zbit(u, v, r, tau) == 0:
                if best is None or r < best:
                    best = r
                break
    return best


def popcount(m):
    return bin(m).count("1")


# ---------------------------------------------------------------- section 0: Z <=> J identity
def check_identity(L):
    bad, n = None, 0
    tl = taus(10)
    full = (1 << L) - 1
    for q in range(1, full + 1):
        u = popcount(q)
        for x in range(1, full + 1):
            v, c = popcount(x), popcount(q & x)
            for t in tl:
                n += 1
                if (jac(u, v, c) >= t) != (zbit(u, v, c, t) == 1):
                    bad = {"q": q, "x": x, "tau": str(t)}
                    break
            if bad: break
        if bad: break
    record("0.identity", f"J >= tau <=> Z >= 0 for all binary q,x with Guard 1 (L={L}, all tau=a/b, b<=10)",
           bad is None, f"{n} (q,x,tau) triples, exhaustive", bad)


# ---------------------------------------------------------------- section 1: single-locus probe
def check_probe(L):
    bad, n = None, 0
    tl = taus(12)
    full = (1 << L) - 1
    for x in range(1, full + 1):
        v = popcount(x)
        for j in range(L):
            q = 1 << j
            xj = (x >> j) & 1
            c = xj
            for t in tl:
                n += 1
                bit = zbit(1, v, c, t)
                J = jac(1, v, c)
                expJ = F(1, v) if xj else F(0)
                a, b = t.numerator, t.denominator
                expZ = (b - a * v) if xj else -a * (1 + v)
                Z = (a + b) * c - a * (1 + v)
                pred = xj if t <= F(1, v) else 0
                if J != expJ or Z != expZ or bit != pred:
                    bad = {"x": x, "j": j, "tau": str(t), "bit": bit, "pred": pred}
                    break
            if bad: break
        if bad: break
    record("1.probe", "q=e_j: J=1/v (x_ij=1) or 0; Z=b-av or -a(1+v); bit = x_ij iff tau <= 1/v, else bit=0 always",
           bad is None, f"{n} (x,j,tau), L={L} exhaustive, b<=12", bad)


# ---------------------------------------------------------------- section 2: zero padding
def check_zero_padding(L):
    tl = taus(12)
    full = (1 << L) - 1
    bad, n = None, 0
    fp_bad, fp_n, fp_cases = None, 0, 0
    for x in range(1, full + 1):
        v = popcount(x)
        for j in range(L):
            xj = (x >> j) & 1
            others = [m for m in range(L) if m != j]
            for k in range(1, L + 1):
                for D in itertools.combinations(others, k - 1):
                    dmask = sum(1 << m for m in D)
                    q = (1 << j) | dmask
                    cD = popcount(dmask & x)
                    c = popcount(q & x)
                    if cD == 0:
                        expJ = F(1, k + v - 1) if xj else F(0)
                        if jac(k, v, c) != expJ:
                            bad = {"x": x, "j": j, "D": D}
                        for t in tl:
                            n += 1
                            pred = xj if t <= F(1, k + v - 1) else 0
                            if zbit(k, v, c, t) != pred:
                                bad = {"x": x, "j": j, "D": D, "tau": str(t)}
                                break
                    else:
                        # T5 asymmetry: a colliding dummy with x_ij=0 gives a false positive whenever
                        # tau <= 1/(k+v-1); with x_ij=1 the bit stays 1.
                        for t in tl:
                            if t <= F(1, k + v - 1):
                                fp_n += 1
                                bit = zbit(k, v, c, t)
                                if bit != 1:
                                    fp_bad = {"x": x, "j": j, "D": D, "tau": str(t)}
                                    break
                                if xj == 0:
                                    fp_cases += 1
                    if bad or fp_bad: break
                if bad or fp_bad: break
            if bad or fp_bad: break
        if bad or fp_bad: break
    record("2a.zero_pad", "q={j}∪D, D∩supp=∅, |q|=k: J=1/(k+v-1) if x_ij=1 else 0; bit=x_ij iff tau<=1/(k+v-1)",
           bad is None, f"{n} (x,j,D,tau), L={L} exhaustive", bad)
    record("2b.zero_pad_collision", "Dummy collision (|D∩supp|>=1) with tau<=1/(k+v-1): bit=1 in BOTH worlds "
           "-> pure false positive when x_ij=0 (REV12 T5)", fp_bad is None,
           f"{fp_n} cases ({fp_cases} of them x_ij=0 -> false positive)", fp_bad)


def check_tau_min_blocks_c1(umax, vmax):
    """tau > 1/w_min blocks every query whose intersection is c <= 1 (any |q| >= w_min, any v >= 1);
    tau = 1/w_min does not (v=1). And it does NOT block c >= 2 (group testing)."""
    bad, n = None, 0
    for wmin in range(1, 41):
        for t in taus(40):
            if t <= F(1, wmin):
                continue
            for u in range(wmin, umax + 1):
                for v in range(1, vmax + 1):
                    for c in (0, 1):
                        if c > min(u, v):
                            continue
                        n += 1
                        if zbit(u, v, c, t) == 1:
                            bad = {"wmin": wmin, "tau": str(t), "u": u, "v": v, "c": c}
                            break
                    if bad: break
                if bad: break
            if bad: break
        if bad: break
    record("2c.tau_min_blocks_c<=1", "tau > 1/w_min => bit=0 for every query with |q|>=w_min and c<=1 (all v>=1)",
           bad is None, f"{n} (w_min<=40, tau b<=40, u<={umax}, v<={vmax}, c<=1)", bad)
    # boundary: tau = 1/w_min leaks for v = 1
    leaks = all(zbit(w, 1, 1, F(1, w)) == 1 for w in range(1, 501))
    record("2d.tau_min_strict", "tau = 1/w_min exactly still returns 1 for v=1, c=1, |q|=w_min (inequality must be strict)",
           leaks, "w_min = 1..500")
    # converse: tau_min > 1/w_min does not block c = 2
    ce = None
    for wmin in range(20, 60):
        t = F(1, wmin - 1)
        if not (t > F(1, wmin)):
            continue
        # c=2, u=w_min, v=2: J = 2/(w_min) >= 1/(w_min-1)? yes when w_min >= 2
        if zbit(wmin, 2, 2, t) == 1:
            ce = {"w_min": wmin, "tau": str(t), "u": wmin, "v": 2, "c": 2, "J": str(jac(wmin, 2, 2))}
            break
    record("2e.tau_min_not_block_c>=2", "CLAIM 'tau_min > 1/w_min closes the leak' — counterexample with c=2 (group testing)",
           ce is None, "search w_min 20..59, tau=1/(w_min-1)", ce,
           note="FAIL here is the expected outcome: tau_min only blocks c<=1; attack needs prior knowledge (section 3)")


# ---------------------------------------------------------------- section 3: positive padding
def check_threshold_lemma(umax, vmax):
    """Core lemma: for fixed (u, v, tau), bit = 1 <=> c >= c*(u,v,tau) = ceil(tau(u+v)/(1+tau))."""
    bad, n = None, 0
    for t in taus(30):
        for u in range(1, umax + 1):
            for v in range(1, vmax + 1):
                cs = cstar(u, v, t)
                for c in range(0, min(u, v) + 1):
                    n += 1
                    if zbit(u, v, c, t) != (1 if c >= cs else 0):
                        bad = {"tau": str(t), "u": u, "v": v, "c": c}
                        break
                if bad: break
            if bad: break
        if bad: break
    record("3a.threshold_lemma", "bit=1 <=> c >= c* = ceil(tau(u+v)/(1+tau)); so a query containing j returns x_ij "
           "iff the other target positives in q number exactly r = c*-1, i.e. r < tau(u+v)/(1+tau) <= r+1",
           bad is None, f"{n} (tau b<=30, u<={umax}, v<={vmax}, all c)", bad)


def check_rmin(wmax_list, vmax):
    bad, n = None, 0
    for t in taus(12):
        for wmin in range(1, 31):
            for v in range(1, vmax + 1):
                umax = max(wmin, v) + 5
                n += 1
                bf = r_min_bruteforce(t, wmin, v, umax)
                cf = r_min_closed(t, wmin, v)
                if bf != cf:
                    bad = {"tau": str(t), "w_min": wmin, "v": v, "brute": bf, "closed": cf}
                    break
            if bad: break
        if bad: break
    record("3b.r_min_closed_form", "Minimum prior knowledge r_min(tau,w_min,v) = ceil(max(tau(w_min+v)/(1+tau), tau*v)) - 1 "
           "if v >= tau*w_min, infeasible otherwise", bad is None,
           f"{n} (tau b<=12, w_min<=30, v<={vmax}) vs brute force over (u,r)", bad)


def check_feasibility_iff(vmax):
    bad, n = None, 0
    for t in taus(20):
        for wmin in range(1, 41):
            for v in range(1, vmax + 1):
                n += 1
                feas = r_min_bruteforce(t, wmin, v, max(wmin, v) + 3) is not None
                if feas != (v >= t * wmin):
                    bad = {"tau": str(t), "w_min": wmin, "v": v, "feasible": feas}
                    break
            if bad: break
        if bad: break
    record("3c.feasible_iff_v>=tau*wmin", "Positive padding with |q|>=w_min is feasible iff v >= tau*w_min (REV12 T1)",
           bad is None, f"{n} (tau b<=20, w_min<=40, v<={vmax})", bad)


def check_unique_r_at_wmin(vmax):
    bad, n = None, 0
    for t in taus(20):
        for wmin in range(1, 41):
            for v in range(1, vmax + 1):
                if v < t * wmin or t * v > wmin:
                    continue        # dummy branch u = w_min applies only when tau*v <= w_min
                rs = [r for r in range(0, min(v - 1, wmin - 1) + 1)
                      if zbit(wmin, v, r + 1, t) == 1 and zbit(wmin, v, r, t) == 0]
                n += 1
                exp = math.ceil(t * (wmin + v) / (1 + t)) - 1
                if rs != [exp]:
                    bad = {"tau": str(t), "w_min": wmin, "v": v, "rs": rs, "expected": exp}
                    break
            if bad: break
        if bad: break
    record("3d.unique_r_at_u=wmin", "At u=w_min (d=w_min-r-1 dummies) exactly one r works: r*=ceil(tau(w_min+v)/(1+tau))-1 (width 1, not 1+tau)",
           bad is None, f"{n} cases with tau*w_min <= v <= w_min/tau", bad)


def check_v1_claims():
    # v1 §3c#3 without w_min: tau*v - 1 <= r < tau(v+1), r <= v-1 always feasible
    bad = None
    n = 0
    for t in taus(19):
        for v in range(1, 50):
            n += 1
            rr = max(0, math.ceil(t * v - 1))
            if not (rr <= v - 1 and zbit(rr + 1, v, rr + 1, t) == 1 and zbit(rr + 1, v, rr, t) == 0):
                bad = {"tau": str(t), "v": v, "r": rr}
                break
        if bad: break
    record("3e.v1_no_wmin", "v1 B.3 without w_min (d=0, u=r+1): r*=max(0,ceil(tau*v-1)) always works, 0<=r*<=v-1",
           bad is None, f"{n} (tau b<=19, v<=49)", bad)
    # v1 'for any tau, r ~ tau v suffices' WITH w_min: counterexample from REV12
    t, wmin, v = F(1, 2), 20, 8
    feas = r_min_bruteforce(t, wmin, v, 60)
    record("3f.v1_any_tau_with_wmin", "v1 claim 'any tau: r≈tau|x_i| known positives suffice' under |q|>=w_min",
           feas is not None, "w_min=20, tau=1/2, v=8", {"w_min": wmin, "tau": "1/2", "v": v, "feasible": feas},
           note="FAIL = v1 claim wrong (REV12 T1 confirmed)")
    # v1 illustrative example tau=1/5, v=60 -> r in {11,12}; with r=11, |q|=12: Z = 6c - 72
    t = F(1, 5)
    rs = [r for r in range(0, 60) if zbit(r + 1, 60, r + 1, t) == 1 and zbit(r + 1, 60, r, t) == 0]
    a, b = 1, 5
    zform = all((a + b) * c - a * (12 + 60) == 6 * c - 72 for c in range(13))
    record("3g.v1_example", "v1 example tau=1/5, v=60 (d=0): r in {11,12}; r=11 gives Z=6c-72 (c, not s)",
           rs == [11, 12] and zform, "exact", None if rs == [11, 12] else {"rs": rs})


def check_blind_spot(umax, vmax):
    bad, n = None, 0
    for t in taus(20):
        for wmin in range(1, 41):
            for v in range(1, vmax + 1):
                if v >= t * wmin:
                    continue
                for u in range(wmin, max(wmin, umax) + 1):
                    for c in range(0, min(u, v) + 1):
                        n += 1
                        if zbit(u, v, c, t) == 1:
                            bad = {"tau": str(t), "w_min": wmin, "v": v, "u": u, "c": c}
                            break
                    if bad: break
                if bad: break
            if bad: break
        if bad: break
    record("3h.utility_blind_spot", "If v < tau*w_min, NO query with |q|>=w_min ever returns 1 for that record (J <= v/|q|)",
           bad is None, f"{n} (tau b<=20, w_min<=40, v<{vmax}, u<=max(w_min,{umax}), all c)", bad)


def check_v_tolerance():
    """How precisely must the attacker know v? For fixed (u, r, tau), the set of v where r = c*(u,v)-1
    is an interval of length (1+tau)/tau."""
    bad, n = None, 0
    for t in taus(12):
        for u in range(1, 60):
            for r in range(0, u):
                vs = [v for v in range(r + 1, 400) if cstar(u, v, t) - 1 == r]
                if not vs:
                    continue
                n += 1
                lo = (1 + t) * r / t - u        # exclusive
                hi = (1 + t) * (r + 1) / t - u  # inclusive
                exp = [v for v in range(r + 1, 400) if lo < v <= hi]
                if vs != exp:
                    bad = {"tau": str(t), "u": u, "r": r}
                    break
            if bad: break
        if bad: break
    record("3i.v_tolerance", "For fixed (u,r), the attack works for all v in ((1+tau)r/tau - u, (1+tau)(r+1)/tau - u] "
           "(width 1+1/tau): attacker needs v only to within ~1/tau", bad is None, f"{n} (tau b<=12, u<60)", bad)


def check_positive_padding_vectors(trials, rng):
    """Random vector-level test with v up to 500 (L=2000): build R ⊆ supp\\{j}, dummies D outside supp,
    world1 (x_ij=1) and world0 (j removed, one carrier moved outside q -> same v)."""
    L = 2000
    bad, n, skipped = None, 0, 0
    tl = [F(1, 2), F(1, 3), F(1, 5), F(1, 10), F(1, 20), F(2, 7), F(3, 4), F(1, 66), F(1, 500)]
    for _ in range(trials):
        t = rng.choice(tl)
        wmin = rng.randint(1, 100)
        v = rng.randint(2, 500)
        r = r_min_closed(t, wmin, v)
        if r is None:
            skipped += 1
            continue
        u = max(wmin, r + 1)
        if u + v + 2 > L:
            skipped += 1
            continue
        supp = rng.sample(range(L), v)
        j = supp[0]
        R = rng.sample(supp[1:], r)
        outside = [m for m in range(L) if m not in set(supp)]
        D = rng.sample(outside, u - 1 - r)
        q = set([j]) | set(R) | set(D)
        x1 = set(supp)
        newpos = rng.choice([m for m in outside if m not in q])
        x0 = (x1 - {j}) | {newpos}
        for x, want in ((x1, 1), (x0, 0)):
            c = len(q & x)
            uu, vv = len(q), len(x)
            n += 1
            bitZ = zbit(uu, vv, c, t)
            bitJ = 1 if F(c, uu + vv - c) >= t else 0
            if bitZ != want or bitJ != want or uu < wmin:
                bad = {"tau": str(t), "w_min": wmin, "v": v, "r": r, "u": uu, "want": want, "bitZ": bitZ}
                break
        if bad: break
    record("3j.positive_pad_vectors", "Vector-level positive padding with r=r_min: bit = x_ij in both worlds (v<=500, Fraction)",
           bad is None, f"{n} world evaluations, {skipped} draws infeasible (v<tau*w_min) skipped", bad)


def rmin_table():
    rows = []
    for t in (F(1, 2), F(1, 5), F(1, 10), F(1, 20), F(1, 66)):
        for wmin in (1, 5, 10, 20, 50, 100):
            for v in (5, 12, 32, 60, 100, 238, 500):
                r = r_min_closed(t, wmin, v)
                rows.append({"tau": str(t), "w_min": wmin, "v": v,
                             "r_min": r, "feasible": r is not None,
                             "u_used": None if r is None else max(wmin, r + 1)})
    return rows


# ---------------------------------------------------------------- section 4: Guard 2
def guard2_ok(tau, w, t):
    a, b = tau.numerator, tau.denominator
    h = (t - 1) // 2
    return max(2 * a * w, (b - a) * w) <= h


def check_guard2():
    out = {}
    w = 500
    for t in (65537, 1032193):
        h = (t - 1) // 2
        amax = h // (2 * w)
        dmax = h // w
        tmin = F(1, 1 + dmax)
        # brute-force confirm the excursion bound on (u,v,c) grid with u,v <= w for a few tau
        ok_bound = True
        for tau in (F(1, 2), F(1, 66), F(3, 4), F(1, 1 + dmax)):
            a, b = tau.numerator, tau.denominator
            zs = [(a + b) * c - a * (u + v) for u in (1, 2, 250, 499, 500) for v in (1, 2, 250, 499, 500)
                  for c in range(0, min(u, v) + 1)]
            if min(zs) != -2 * a * w or max(zs) != (b - a) * w:
                ok_bound = False
        out[t] = {"half": h, "a_max": amax, "b_minus_a_max": dmax, "tau_min_admissible": str(tmin),
                  "probe_e_j_all_records(tau<=1/500)": guard2_ok(F(1, 500), w, t),
                  "excursion_bound_exact": ok_bound}
        # for each w_min: is any Guard-2-admissible tau > 1/w_min available (tau <= 1, so w_min = 1 is hopeless)?
        # natural choice tau = 1/(w_min - 1): admissible iff (w_min - 2) * w <= half; records with v < tau*w_min
        # (= w_min/(w_min-1), i.e. only v = 1) are then a utility blind spot. Also: does Guard 2 alone force it?
        rows = []
        for wmin in (1, 2, 5, 10, 20, 50, 66, 67, 68, 100, 500):
            exists = guard2_ok(F(1, 1), w, t) and wmin >= 2      # tau = 1 always admissible; need 1 > 1/w_min
            unit = F(1, wmin - 1) if wmin >= 2 else None
            rows.append({"w_min": wmin, "some_admissible_tau_gt_1/w_min": exists,
                         "tau=1/(w_min-1)_admissible": (guard2_ok(unit, w, t) if unit else None),
                         "guard2_alone_implies_tau>1/w_min": tmin > F(1, wmin)})
        out[t]["by_w_min"] = rows
    ok = (out[65537]["tau_min_admissible"] == "1/66" and out[1032193]["tau_min_admissible"] == "1/1033"
          and out[65537]["a_max"] == 32 and out[65537]["b_minus_a_max"] == 65
          and out[1032193]["a_max"] == 516 and out[1032193]["b_minus_a_max"] == 1032
          and not out[65537]["probe_e_j_all_records(tau<=1/500)"]
          and out[1032193]["probe_e_j_all_records(tau<=1/500)"]
          and out[65537]["excursion_bound_exact"] and out[1032193]["excursion_bound_exact"])
    record("4.guard2", "w=500: t=65537 -> a<=32, b-a<=65, min tau 1/66 (tau=1/500 rejected); t=1032193 -> a<=516, "
           "b-a<=1032, min tau 1/1033 (tau=1/500 allowed); Z range exactly [-2aw,(b-a)w]", ok, "exact arithmetic + grid")
    return out


# ---------------------------------------------------------------- section 5a: random binary check
def is_prime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True


def check_binary_check(rng):
    # (i) idempotents mod t: q^2 = q mod t only for q in {0,1} when t prime (exhaustive for all primes < 3000,
    #     t = 65537, t = 1032193); composite counterexample.
    bad = None
    primes = [p for p in range(2, 3000) if is_prime(p)] + [65537, 1032193]
    for p in primes:
        sols = [q for q in range(p) if (q * q - q) % p == 0]
        if sols != [0, 1]:
            bad = {"t": p, "sols": sols[:10]}
            break
    record("5a.i.idempotent_prime", "t prime => q^2 ≡ q (mod t) only for q ∈ {0,1} (no non-binary slot always passes)",
           bad is None, f"{len(primes)} primes incl. 65537, 1032193, exhaustive over Z_t", bad)
    assert is_prime(65537) and is_prime(1032193) and (1032193 - 1) % 16384 == 0
    comp = {}
    for t in (6, 10, 12, 15):
        comp[t] = [q for q in range(t) if (q * q - q) % t == 0]
    record("5a.ii.composite", "Composite t has non-binary idempotents (why primality matters)",
           all(len(s) > 2 for s in comp.values()), "t in {6,10,12,15}", None, note=f"idempotents: {comp}")
    # (iii) false-pass probability for non-binary q with r_j uniform in Z_t: exactly 1/t (exhaustive for small p)
    bad = None
    for p in (5, 7, 11, 13):
        for qv in itertools.product(range(p), repeat=2):
            e = [(x * x - x) % p for x in qv]
            if all(x == 0 for x in e):
                continue
            passes = sum(1 for r in itertools.product(range(p), repeat=2) if sum(ri * ei for ri, ei in zip(r, e)) % p == 0)
            if F(passes, p * p) != F(1, p):
                bad = {"t": p, "q": qv, "pass_prob": str(F(passes, p * p))}
                break
        if bad: break
    record("5a.iii.false_pass_exact", "Non-binary q, r uniform in Z_t^L, t prime: Pr[Σ r_j(q_j²-q_j) ≡ 0] = 1/t exactly",
           bad is None, "t in {5,7,11,13}, L=2, all q, all r (exhaustive)", bad)
    # Monte Carlo at t = 257, L = 64, one bad slot with value 2
    t, L, trials = 257, 64, 200000
    q = [0] * L
    q[3] = 2
    q[10] = 1
    passes = 0
    for _ in range(trials):
        s = sum(rng.randrange(t) * ((x * x - x) % t) for x in q if x not in (0, 1)) % t
        passes += (s == 0)
    rate = passes / trials
    se = math.sqrt((1 / t) * (1 - 1 / t) / trials)
    record("5a.iv.false_pass_mc", f"Monte Carlo t={t}: observed false-pass {rate:.5f} vs 1/t={1/t:.5f}",
           abs(rate - 1 / t) < 4 * se, f"{trials} trials, seed {SEED}", None,
           note=f"for t=65537: 1/t={1/65537:.3e}; t=1032193: 1/t={1/1032193:.3e} (analytic)")
    # (v) if the client knows r before choosing q, it can always pass with a non-binary q
    t = 65537
    r = [rng.randrange(1, t) for _ in range(4)]
    # choose q_0 = 2 (e_0 = 2), solve for e_1 = -r0*e0/r1 mod t, then find q_1 with q1^2-q1 = e_1 (if QR) else retry
    found = None
    for q0 in range(2, 200):
        e0 = (q0 * q0 - q0) % t
        e1 = (-r[0] * e0 * pow(r[1], -1, t)) % t
        # solve q^2 - q - e1 = 0 mod t : disc = 1 + 4 e1
        disc = (1 + 4 * e1) % t
        # Tonelli-Shanks via pow since t = 2^16+1: brute force small search is fine (t small)
        for s in range(t):
            if (s * s) % t == disc:
                q1 = ((1 + s) * pow(2, -1, t)) % t
                if q1 not in (0, 1):
                    found = (q0, q1)
                break
        if found: break
    ok = False
    if found:
        q0, q1 = found
        ok = (r[0] * (q0 * q0 - q0) + r[1] * (q1 * q1 - q1)) % t == 0
    record("5a.v.r_must_be_secret", "If the client learns r before fixing ⟦q⟧, a non-binary q passes with prob. 1 "
           "(so r must be fresh per query and hidden from the client)", ok, "t=65537 constructive",
           None if ok else {"found": found}, note=f"constructed slots (q0,q1)={found}")


# ---------------------------------------------------------------- section 5b: slot simulation
def rot_sum_rows(vec, n, both_rows):
    """Simulate OpenFHE BFV packed layout: 2 rows x n/2; EvalRotate(+k) rotates both rows cyclically;
    row swap = EvalAutomorphism(2n-1)."""
    h = n // 2
    rows = [vec[:h], vec[h:]]
    k = 1
    while k < h:
        rows = [[rw[i] + rw[(i + k) % h] for i in range(h)] for rw in rows]
        k <<= 1
    if both_rows:
        rows = [[rows[0][i] + rows[1][i] for i in range(h)], [rows[1][i] + rows[0][i] for i in range(h)]]
    return rows[0] + rows[1]


def check_slots(rng):
    n = 8192
    results = {}
    a, b = 1, 3
    ok_all = True
    for L in (4096, 8192):
        both = (L == 8192)
        q = [0] * n
        x = [0] * n
        for j in rng.sample(range(L), 40):
            q[j] = 1
        for j in rng.sample(range(L), 55):
            x[j] = 1
        uq, vx = sum(q), sum(x)
        c = sum(qi * xi for qi, xi in zip(q, x))
        Zt = (a + b) * c - a * (uq + vx)
        # depth tracking: q, x fresh (depth 0); ct x ct mult -> depth 1; rotations/additions/plain-scalar keep depth
        prod = [qi * xi for qi, xi in zip(q, x)]          # depth 1
        cvec = rot_sum_rows(prod, n, both)                 # depth 1
        uvec = rot_sum_rows(q, n, both)                    # depth 0  (server-recomputed |q|)
        vvec = rot_sum_rows(x, n, both)                    # depth 0  (server-recomputed |x_i|)
        Z_recomp = [(a + b) * cv - a * (uv + vv) for cv, uv, vv in zip(cvec, uvec, vvec)]
        depth = max(1, 0, 0)
        # baseline: norms encrypted only in slot 0 (as in the v2 OFHE1 feasibility layout)
        e0q = [uq] + [0] * (n - 1)
        e0x = [vx] + [0] * (n - 1)
        Z_slot0 = [(a + b) * cv - a * (uv + vv) for cv, uv, vv in zip(cvec, e0q, e0x)]
        h = n // 2
        used = range(n) if both else range(h)
        unused = [] if both else range(h, n)
        rec = all(Z_recomp[i] == Zt for i in used) and all(Z_recomp[i] == 0 for i in unused)
        base_leak = all(Z_slot0[i] == (a + b) * c for i in used if i != 0) and Z_slot0[0] == Zt
        results[L] = {"Z_true": Zt, "recomputed_norms_all_used_slots_equal_Z": rec,
                      "unused_row_slots_zero": all(Z_recomp[i] == 0 for i in unused),
                      "slot0_norm_layout_other_slots_equal_(a+b)c": base_leak, "mult_depth": depth}
        ok_all = ok_all and rec and base_leak and depth == 1
    record("5b.recompute_norm", "Server-recomputed |q| (and |x_i|) via the same rotations: Z stays depth 1; every used slot "
           "then holds Z itself (row 2 = 0 for L=4096), whereas slot-0-only norms leave (a+b)c in slots 1..n-1",
           ok_all, "plaintext simulation of 2x4096 BFV slot layout, L in {4096, 8192}", None,
           note="Analytic/simulated, NOT run in OpenFHE; |q| equals the true count only if q is binary (needs 5a)")
    # binary-check ciphertext after rotation-sum: all row slots carry the same S (no partial sums leak)
    t = 65537
    q = [0] * n
    for j in rng.sample(range(4096), 30):
        q[j] = 1
    q[7] = 5
    r = [rng.randrange(t) for _ in range(n)]
    s_vec = rot_sum_rows([(ri * ((qi * qi - qi) % t)) % t for ri, qi in zip(r, q)], n, True)
    s_vec = [s % t for s in s_vec]
    okS = len(set(s_vec)) == 1
    record("5a.vi.check_slots_uniform", "Binary-check ciphertext after full rotation-sum: all n slots hold the same S "
           "(key holder decrypting it sees only S: 0 = pass, else a value uniform given hidden r)", okS,
           "simulation n=8192", None)
    return results


# ---------------------------------------------------------------- section 6: Mode A / Mode B
def check_modes(rng):
    N, L, trials = 60, 300, 300
    badA, badB, n = None, None, 0
    for _ in range(trials):
        X = []
        for _i in range(N):
            v = rng.randint(1, 25)
            X.append(set(rng.sample(range(L), v)))
        vmax = max(len(x) for x in X)
        j = rng.randrange(L)
        q = {j}
        t = F(1, vmax + rng.randint(0, 3))
        bits = [1 if F(len(q & x), len(q) + len(x) - len(q & x)) >= t else 0 for x in X]
        col = [1 if j in x else 0 for x in X]
        n += 1
        if (1 if any(bits) else 0) != (1 if any(col) else 0):
            badA = {"j": j, "tau": str(t)}
        if bits != col:
            badB = {"j": j, "tau": str(t)}
        if badA or badB:
            break
    record("6a.modeA_beacon", "Mode A, q=e_j, tau<=1/max_i|x_i|: B_OR = OR_i x_ij (Beacon allele query)",
           badA is None, f"{n} random cohorts N={N}, L={L}", badA)
    record("6b.modeB_column", "Mode B, q=e_j, tau<=1/max_i|x_i|: (b_1..b_N) = column j exactly (N bits in one query)",
           badB is None, f"{n} random cohorts N={N}, L={L}", badB)
    # tau between: only records with v_i <= 1/tau are revealed; others return 0 regardless
    bad = None
    for _ in range(trials):
        X = [set(rng.sample(range(L), rng.randint(1, 25))) for _i in range(N)]
        j = rng.randrange(L)
        t = F(1, rng.randint(2, 24))
        for x in X:
            v = len(x)
            bit = zbit(1, v, 1 if j in x else 0, t)
            exp = (1 if j in x else 0) if v <= 1 / t else 0
            if bit != exp:
                bad = {"tau": str(t), "v": v}
                break
        if bad: break
    record("6c.modeB_partial", "Mode B with tau > 1/max|x_i|: bit = x_ij only on records with |x_i| <= 1/tau; 0 elsewhere "
           "(REV12 T5 qualification of 'N bits')", bad is None, f"{trials} cohorts", bad)
    # Mode A with positive padding on one target: other records can produce false positives
    fp, tot = 0, 0
    t, wmin = F(1, 5), 20
    for _ in range(2000):
        X = [set(rng.sample(range(L), rng.randint(5, 25))) for _i in range(N)]
        tgt = X[0]
        v = len(tgt)
        r = r_min_closed(t, wmin, v)
        if r is None:
            continue
        jj = rng.choice([m for m in range(L) if m not in tgt])          # world x_ij = 0 for target
        R = set(rng.sample(sorted(tgt), r))
        u = max(wmin, r + 1)
        D = set(rng.sample([m for m in range(L) if m not in tgt and m != jj], u - 1 - r))
        q = {jj} | R | D
        others = [1 if zbit(len(q), len(x), len(q & x), t) else 0 for x in X[1:]]
        tot += 1
        fp += 1 if any(others) else 0
    record("6d.modeA_positive_pad", "Mode A + positive padding (target x_ij=0): other records can turn B_OR to 1 "
           "(attack is not clean in Mode A)", fp > 0 or tot == 0, f"{tot} cohorts",
           None, note=f"false-positive B_OR in {fp}/{tot} cohorts (N={N}, |x|∈[5,25], random independent records — SYNTHETIC; "
           "real LD/relatives would change the rate)")


# ---------------------------------------------------------------- REV12b R1 additions (a), (b)
def check_unused_slot_gap(rng):
    """(a) L=4096 < n=8192. If |q| is summed over all n slots (12 rotations + row swap) and the binary check
    only tests q_j in {0,1}, a malicious clinician can put 1s in slots 4096..8191: they pass the check, count
    toward |q| >= w_min, and are guaranteed non-carriers (x has 0 there) -> collision-free zero padding.
    Fix A: sum |q| over row 1 only (12 rotations, no row swap). Fix B: check term (r ⊙ q) ⊙ (q - 1_L), where
    1_L has ones only in slots < L: slot j >= L contributes r_j q_j^2, which is 0 mod t (prime) iff q_j = 0."""
    n, L, t = 8192, 4096, 1032193
    a, b = 1, 10                       # tau = 1/10 > 1/w_min = 1/20 (tau_min policy holds)
    wmin, v = 20, 12
    rr = r_min_closed(F(a, b), wmin, v)            # = 2 known positives needed
    j = 17
    res = {"tau": "1/10", "w_min": wmin, "v": v, "r_known": rr}
    base = rng.sample([m for m in range(L) if m != j], v)   # target's carriers other than j (world 0)
    R = base[:rr]
    for xj in (1, 0):
        x = [0] * n
        supp = (base[:v - 1] + [j]) if xj else base
        for m in supp:
            x[m] = 1
        q = [0] * n
        q[j] = 1
        for m in R:
            q[m] = 1
        for s_ in range(L, L + wmin - 1 - rr):
            q[s_] = 1                  # dummies in the unused row: guaranteed non-carriers, no AF prior needed
        r = [rng.randrange(1, t) for _ in range(n)]
        chk_naive = sum(ri * ((qi * qi - qi) % t) for ri, qi in zip(r, q)) % t
        mask = [1] * L + [0] * (n - L)
        chk_fixB = sum(ri * qi * ((qi - mi) % t) for ri, qi, mi in zip(r, q, mask)) % t
        u_all = rot_sum_rows(q, n, True)[0]           # |q| over all slots (with row swap)
        u_row1 = rot_sum_rows(q, n, False)[0]         # |q| over row 1 only
        vv = sum(x)
        c = sum(qi * xi for qi, xi in zip(q, x))
        res[xj] = {"v": vv, "c": c, "naive_check_passes": chk_naive == 0, "u_all_slots": u_all, "u_row1": u_row1,
                   "passes_wmin_naive": u_all >= wmin, "bit_naive": zbit(u_all, vv, c, F(a, b)),
                   "fixA_passes_wmin": u_row1 >= wmin, "fixB_check_passes": chk_fixB == 0}
    gap = (res[1]["naive_check_passes"] and res[0]["naive_check_passes"] and res[1]["passes_wmin_naive"]
           and res[1]["bit_naive"] == 1 and res[0]["bit_naive"] == 0)
    record("R1a.unused_slot_gap", "L=4096: 1s in unused slots 4096..8191 pass the {0,1} check, count toward |q|>=w_min "
           "(all-slot sum) and are guaranteed non-carrier dummies: positive padding with r=r_min=2 returns x_ij exactly "
           "under tau=1/10 > 1/w_min=1/20, v=12, with zero dummy-collision risk", gap,
           "plaintext slot simulation, t=1032193, both worlds", None if gap else res,
           note="tau_min still blocks c<=1 (2c); the gap removes the collision/FP error of B.2/B.3 dummies and the need for an AF prior")
    fixed = (not res[1]["fixA_passes_wmin"]) and (not res[1]["fixB_check_passes"]) and (not res[0]["fixB_check_passes"])
    record("R1a.fixes", "Fix A (|q| over row 1 only) rejects the query via w_min; Fix B ((r⊙q)⊙(q−1_L)) fails the check",
           fixed, "same query", None if fixed else res)
    return res


def fiat_shamir_grinding():
    """Fiat-Shamir r = H(ct_q, i): the clinician knows q and can compute r itself, so it can re-encrypt the SAME
    non-binary q with fresh randomness (new ct -> new r) and test S = Σ r_j q_j (q_j - m_j) in the clear OFFLINE,
    submitting only a passing ciphertext. Expected trials = t^k, so soundness is computational: k log2 t >= 128.
    Toy demo with t = 257, k = 1, 2: count trials until a pass (ciphertext replaced by a random nonce)."""
    import hashlib
    t, L = 257, 32
    q = [1] * 10 + [0] * (L - 12) + [2, 0]           # one non-binary slot
    m = [1] * L
    res = {}
    rr = random.Random(SEED + 1)
    for k in (1, 2):
        trials_list = []
        for _rep in range(20):
            trials = 0
            while True:
                trials += 1
                nonce = rr.getrandbits(128).to_bytes(16, "big")    # stands for fresh encryption randomness
                ok = True
                for i in range(k):
                    h = hashlib.sha256(nonce + bytes([i])).digest()
                    hr = random.Random(h)
                    r = [hr.randrange(t) for _ in range(L)]
                    if sum(rj * qj * (qj - mj) for rj, qj, mj in zip(r, q, m)) % t:
                        ok = False
                        break
                if ok:
                    break
            trials_list.append(trials)
        res[k] = {"mean_trials": sum(trials_list) / len(trials_list), "t^k": t ** k}
    good = all(0.4 * res[k]["t^k"] < res[k]["mean_trials"] < 2.0 * res[k]["t^k"] for k in res)
    record("R1c.fiat_shamir_grinding", "Fiat-Shamir r=H(⟦q⟧): offline grinding finds a passing non-binary q after ~t^k "
           "re-encryptions -> need k*log2 t >= 128 (t=65537: k=8; t=1032193: k=7)", good,
           "toy t=257, 20 runs per k, SHA-256", None, note=json.dumps(res))
    return res


def soundness_repetitions():
    """(b) k independent checks (fresh r each) -> false pass <= t^-k per query; over B attempts <= B t^-k."""
    out = {}
    for t in (65537, 1032193):
        lg = math.log2(t)
        rows = {}
        for k in (1, 2, 3):
            rows[k] = {"per_query_log2": round(-k * lg, 2), "over_B20_log2": round(math.log2(20) - k * lg, 2)}
        k40 = math.ceil(40 / lg)
        k40B = math.ceil((40 + math.log2(20)) / lg)
        k128 = math.ceil(128 / lg)
        out[t] = {"log2_t": round(lg, 4), "k": rows, "k_for_2^-40_per_query": k40, "k_for_2^-40_over_B=20": k40B,
                  "k_for_fiat_shamir_128": k128, "fs_bits_at_k": round(k128 * lg, 2)}
    ok = (out[65537]["k_for_2^-40_per_query"] == 3 and out[1032193]["k_for_2^-40_per_query"] == 3)
    fs = fiat_shamir_grinding()
    out["fiat_shamir_toy"] = fs
    record("R1b.soundness_k", "k independent checks for false-pass <= 2^-40: t=65537 -> k=3 (2^-48); t=1032193 -> k=3 "
           "(k=2 gives 2^-39.95, just short); also k=3 over B=20 attempts", ok, "exact log2",
           None, note=json.dumps(out))
    return out


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--L", type=int, default=8, help="exhaustive vector length (pairs of all binary vectors)")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    rng = random.Random(SEED)
    t0 = time.time()
    print(f"attack_algebra_check.py — SYNTHETIC — seed {SEED} — exhaustive L={a.L}")
    check_identity(a.L)
    check_probe(10)
    check_zero_padding(a.L)
    check_tau_min_blocks_c1(umax=60, vmax=60)
    check_threshold_lemma(umax=80, vmax=80)
    check_rmin(None, vmax=60)
    check_feasibility_iff(vmax=60)
    check_unique_r_at_wmin(vmax=80)
    check_v1_claims()
    check_blind_spot(umax=60, vmax=40)
    check_v_tolerance()
    check_positive_padding_vectors(3000, rng)
    g2 = check_guard2()
    check_binary_check(rng)
    slots = check_slots(rng)
    check_modes(rng)
    r1a = check_unused_slot_gap(rng)
    r1b = soundness_repetitions()
    table = rmin_table()
    elapsed = time.time() - t0
    npass = sum(r["verdict"] == "PASS" for r in RESULTS)
    print(f"\nSUMMARY: {npass}/{len(RESULTS)} PASS, {len(RESULTS)-npass} FAIL  (elapsed {elapsed:.1f} s)")
    print("Expected FAILs (claims shown to be wrong/incomplete): 2e.tau_min_not_block_c>=2, 3f.v1_any_tau_with_wmin")
    print("\nr_min(tau, w_min, v) — minimum known target positives for one exact query (None = infeasible):")
    print(f"{'tau':>6} {'w_min':>5} " + " ".join(f"v={v:<4}" for v in (5, 12, 32, 60, 100, 238, 500)))
    for t in ("1/2", "1/5", "1/10", "1/20", "1/66"):
        for wmin in (1, 5, 10, 20, 50, 100):
            row = [r for r in table if r["tau"] == t and r["w_min"] == wmin]
            print(f"{t:>6} {wmin:>5} " + " ".join(f"{str(r['r_min']):<6}" for r in row))
    print("\nGuard 2 (w=500):")
    for t, d in g2.items():
        print(f"  t={t}: a<={d['a_max']}, b-a<={d['b_minus_a_max']}, smallest admissible tau={d['tau_min_admissible']}, "
              f"tau=1/500 allowed={d['probe_e_j_all_records(tau<=1/500)']}")
        for row in d["by_w_min"]:
            print(f"     w_min={row['w_min']:>3}: some tau>1/w_min admissible = {row['some_admissible_tau_gt_1/w_min']}, "
                  f"tau=1/(w_min-1) admissible = {row['tau=1/(w_min-1)_admissible']}, "
                  f"Guard2 alone forces tau>1/w_min = {row['guard2_alone_implies_tau>1/w_min']}")
    with open(os.path.join(a.out, "attack_algebra_check_SYNTHETIC_2026-11-27.json"), "w") as fh:
        json.dump({"label": "SYNTHETIC", "seed": SEED, "exhaustive_L": a.L, "elapsed_s": round(elapsed, 1),
                   "python": sys.version.split()[0], "results": RESULTS, "r_min_table": table,
                   "guard2": {str(k): v for k, v in g2.items()},
                   "slot_simulation": {str(k): v for k, v in slots.items()},
                   "R1a_unused_slot": {str(k): v for k, v in r1a.items()}, "R1b_soundness": {str(k): v for k, v in r1b.items()}}, fh, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
