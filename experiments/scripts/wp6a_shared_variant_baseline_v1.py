#!/usr/bin/env python3
"""
wp6a_shared_variant_baseline_v1.py — plaintext baseline "shares >= k rare variants" (c_i = <q, x_i> >= k) versus the
calibrated Jaccard rule I(Z_i >= 0) at the Youden tau, on the SAME test pairs as WP4a v2 (2026-12-07).

Controlled benchmark with a synthetic ClinVar spike-in on real 1000G carrier vectors
(REAL 1000G chr22 background + SYNTHETIC spike-in; label SYNTHETIC_spikein_REAL_bg).

Why: the calibrated Youden tau is very small (about 1/32 ... 1/219), so Z_i >= 0 is close to "shares >= 1 rare variant".
This script measures how close, without changing any WP4a sampling, split, planting or calibration.

How the WP4a pairs are reproduced
---------------------------------
The WP4a v2 script (experiments/scripts/wp4a_plaintext_similarity_v2.py) is imported as a library and NOT modified;
its SHA-256 must equal the one recorded in the WP4a v2 JSON (software.script_sha256). The functions load_real,
build_signatures, global_split, choose_cases, plant_pattern, reserved_block, auc, average_precision, calibrate and
apply_tau are called with the same base seed, RNG streams and loop order as WP4a v2 main(). Two reproduction checks
must pass for every (config, tier, L, seed) or the run stops:
  R1  AUC / AUPRC of Jaccard, cosine, -Hamming and norm-only on the test split equal the WP4a auc_runs CSV (|diff| <= 1e-12);
  R2  the Youden and F1 tau (both t) of the WP4a tau_runs CSV, applied with apply_tau() to the reproduced test pairs,
      give exactly the CSV's test_TP / test_FP / test_FN / test_TN.

Measured on the test split (20 seeds x 3 tiers x 2 L x 5 configurations; primary = PLA2G6_M4_m2_p100)
  * c_i as a continuous score: AUC, AUPRC;
  * fixed rules c_i >= 1 and c_i >= 2: TP/FP/FN/TN, TPR, FPR, precision, F1;
  * calibrated integer rule c_i >= k*, k* chosen on the CALIBRATION split by the same objective (Youden, then F1;
    ties -> smaller k), applied to the test split (fair comparison with the calibrated tau);
  * decision disagreement between I(Z_i >= 0) at the WP4a tau and I(c_i >= 1) (and c_i >= 2): fraction of test pairs,
    split into "Z rule says match, c rule says no" and the reverse, and separately on positive and negative pairs.
    Note: Z_i >= 0 implies c_i >= 1 whenever |q| >= 1 (Guard 1), so "Z = 1, c >= 1 = 0" must be 0 (checked).

Usage (repo root):
  OMP_NUM_THREADS=1 nice -n 19 python3 experiments/scripts/wp6a_shared_variant_baseline_v1.py \
      --outdir experiments/results/wp6a_shared_variant_baseline_SYNTHETIC_spikein_REAL_bg_2026-12-07
  python3 experiments/scripts/wp6a_shared_variant_baseline_v1.py --selftest
"""
import argparse
import csv
import datetime
import hashlib
import importlib.util
import json
import os
import platform
import statistics
import sys
import time

import numpy as np

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
LABEL = "SYNTHETIC_spikein_REAL_bg"
WP4A_SCRIPT = "experiments/scripts/wp4a_plaintext_similarity_v2.py"
WP4A_DIR = "experiments/results/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg_v2_2026-12-06"
WP4A_JSON = f"{WP4A_DIR}/wp4a_plaintext_SYNTHETIC_spikein_REAL_bg.json"
WP4A_AUC = f"{WP4A_DIR}/wp4a_auc_runs_SYNTHETIC_spikein_REAL_bg.csv"
WP4A_TAU = f"{WP4A_DIR}/wp4a_tau_runs_SYNTHETIC_spikein_REAL_bg.csv"
WP4A_CASES = f"{WP4A_DIR}/wp4a_cases_SYNTHETIC_spikein_REAL_bg.csv"
EXPORT_DIR = "data/processed/wp4a_spikein_SYNTHETIC_2026-12-06"
T_MAIN = 1032193
K_MAX = 10          # candidate k for the calibrated rule c >= k: 1..K_MAX


def die(msg):
    raise RuntimeError(msg)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def rel(p):
    return os.path.relpath(p, REPO)


def load_wp4a(expected_sha):
    path = os.path.join(REPO, WP4A_SCRIPT)
    got = sha256_file(path)
    if got != expected_sha:
        die(f"WP4a v2 script sha256 {got} != recorded {expected_sha}")
    spec = importlib.util.spec_from_file_location("wp4a_v2", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod, got


def confusion(pred, y):
    TP = int((pred & y).sum()); FP = int((pred & ~y).sum())
    FN = int((~pred & y).sum()); TN = int((~pred & ~y).sum())
    return {"TP": TP, "FP": FP, "FN": FN, "TN": TN,
            "TPR": TP / (TP + FN) if TP + FN else float("nan"),
            "FPR": FP / (FP + TN) if FP + TN else float("nan"),
            "precision": TP / (TP + FP) if TP + FP else float("nan"),
            "F1": 2 * TP / (2 * TP + FP + FN) if (2 * TP + FP + FN) else float("nan")}


def calibrate_k(inter, y, objective):
    """k* in 1..K_MAX maximising the objective of c >= k on the calibration pairs (ties -> smaller k)."""
    best = None
    for k in range(1, K_MAX + 1):
        c = confusion(inter >= k, y)
        obj = c["TPR"] - c["FPR"] if objective == "Youden" else (0.0 if c["F1"] != c["F1"] else c["F1"])
        obj = round(obj, 12)
        if best is None or obj > best[0]:
            best = (obj, k)
    return best[1], best[0]


def disagreement(zbit, cbit, y):
    n = len(y)
    z1c0 = zbit & ~cbit
    z0c1 = ~zbit & cbit
    return {"n_pairs": n, "n_disagree": int((z1c0 | z0c1).sum()), "n_Z1_c0": int(z1c0.sum()), "n_Z0_c1": int(z0c1.sum()),
            "n_pos": int(y.sum()), "n_disagree_pos": int(((z1c0 | z0c1) & y).sum()),
            "n_neg": int((~y).sum()), "n_disagree_neg": int(((z1c0 | z0c1) & ~y).sum())}


def quart(xs):
    xs = sorted(float(x) for x in xs if x == x)
    if len(xs) < 2:
        return {"median": xs[0] if xs else None, "q1": None, "q3": None, "min": xs[0] if xs else None,
                "max": xs[-1] if xs else None, "n": len(xs)}
    q1, q2, q3 = statistics.quantiles(xs, n=4, method="inclusive")
    return {"median": q2, "q1": q1, "q3": q3, "min": xs[0], "max": xs[-1], "n": len(xs),
            "mean": statistics.fmean(xs), "sd": statistics.stdev(xs)}


def selftest():
    rng = np.random.default_rng(3)
    y = rng.random(200) < 0.2
    inter = rng.integers(0, 5, 200)
    c = confusion(inter >= 1, y)
    if c["TP"] + c["FN"] != int(y.sum()) or c["FP"] + c["TN"] != int((~y).sum()):
        die("confusion totals")
    # brute-force calibrate_k
    for obj in ("Youden", "F1"):
        k, v = calibrate_k(inter, y, obj)
        vals = []
        for kk in range(1, K_MAX + 1):
            cc = confusion(inter >= kk, y)
            vals.append(round(cc["TPR"] - cc["FPR"] if obj == "Youden" else (cc["F1"] if cc["F1"] == cc["F1"] else 0.0), 12))
        if vals.index(max(vals)) + 1 != k or max(vals) != v:
            die("calibrate_k vs brute force")
    # Z >= 0 implies c >= 1 for |q| >= 1
    wq = rng.integers(1, 50, 5000); wd = rng.integers(1, 50, 5000)
    inter2 = np.minimum(rng.integers(0, 10, 5000), np.minimum(wq, wd))
    for a, b in ((1, 219), (1, 32), (1, 2), (3, 4)):
        Z = (a + b) * inter2 - a * (wq + wd)
        if ((Z >= 0) & (inter2 < 1)).any():
            die("Z >= 0 with c = 0")
    d = disagreement(np.array([1, 0, 1, 0], bool), np.array([1, 1, 0, 0], bool), np.array([1, 1, 0, 0], bool))
    if (d["n_disagree"], d["n_Z1_c0"], d["n_Z0_c1"], d["n_disagree_pos"], d["n_disagree_neg"]) != (2, 1, 1, 1, 1):
        die("disagreement counts")
    print("SELFTEST OK: confusion totals, calibrate_k vs brute force (Youden, F1), Z>=0 => c>=1 on 20,000 random pairs, "
          "disagreement counts.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--outdir")
    a = ap.parse_args()
    if a.selftest:
        selftest()
        return
    if not a.outdir:
        die("--outdir required")
    t0 = time.time()
    outdir = os.path.join(REPO, a.outdir)
    os.makedirs(outdir, exist_ok=True)
    wj = json.load(open(os.path.join(REPO, WP4A_JSON)))
    if wj["label"] != LABEL:
        die("WP4a JSON label mismatch")
    W, wp4a_sha = load_wp4a(wj["software"]["script_sha256"])
    params = wj["params"]
    if int(params["base_seed"]) != W.BASE_SEED or int(params["reserved_R"]) != 64:
        die("WP4a base seed / reserved R differ from the library constants")
    seeds = int(params["seeds"])
    n_cases = int(params["n_cases_per_split"])
    real_dir = os.path.join(REPO, wj["inputs"]["real_dir"])
    loci_csv = os.path.join(REPO, wj["inputs"].get("loci_csv",
                            "experiments/results/wp1b_carrier_REAL_2026-12-01/clinvar_gm_loci_REAL.csv"))

    input_paths = [os.path.join(REPO, p) for p in (WP4A_JSON, WP4A_AUC, WP4A_TAU, WP4A_CASES)] + [loci_csv]
    in_hash = {rel(p): sha256_file(p) for p in input_paths}

    man, R, data, cv, real_hashes = W.load_real(real_dir)     # checks REAL sha256 against manifest_REAL.json
    sigs = W.build_signatures(cv, loci_csv)
    all_samples = data["ALL_L8192"]["all_samples"]
    if len(all_samples) != 2504:
        die("expected 2504 samples")

    # WP4a reference rows
    auc_ref = {}
    for r in csv.DictReader(open(os.path.join(REPO, WP4A_AUC))):
        auc_ref[(r["config"], r["tier"], int(r["L"]), int(r["seed"]), r["split"], r["metric"])] = (float(r["AUC"]), float(r["AUPRC"]))
    tau_ref = {}
    for r in csv.DictReader(open(os.path.join(REPO, WP4A_TAU))):
        if r["a"] in ("", "None"):
            continue
        tau_ref[(r["config"], r["tier"], int(r["L"]), int(r["seed"]), r["objective"], int(r["t"]))] = r
    case_ref = {}
    for r in csv.DictReader(open(os.path.join(REPO, WP4A_CASES))):
        case_ref.setdefault((int(r["seed"]), r["tier"]), []).append((r["sample"], r["split"]))

    bg = {}
    for tag, d in data.items():
        Xf = np.asarray(d["Xb"], dtype=np.float32)
        w = np.asarray(d["Xb"], dtype=np.uint8).sum(1).astype(np.int64)
        bg[tag] = {"Xf": Xf, "w": w}

    runs = []           # per (config, tier, L, seed) on the test split
    n_r1 = n_r2 = 0
    seed0_export_check = {}
    for seed in range(seeds):
        split = W.global_split(all_samples, seed)
        for tier in W.TIERS:
            cases = W.choose_cases(data, tier, split, seed, n_cases)
            case_ids = cases["calib"] + cases["test"]
            if sorted((c, sp) for sp in ("calib", "test") for c in cases[sp]) != sorted(case_ref[(seed, tier)]):
                die(f"case list differs from WP4a cases CSV: seed {seed} {tier}")
            for L in W.LS:
                tag = f"{tier}_L{L}"
                d = data[tag]
                kept = d["kept"]
                N = len(kept)
                row_of = {x["sample"]: i for i, x in enumerate(kept)}
                sp_arr = np.array([split[x["sample"]] for x in kept])
                case_rows_idx = np.array([row_of[c] for c in case_ids])
                is_case = np.zeros(N, bool)
                is_case[case_rows_idx] = True
                Gbg = (bg[tag]["Xf"][case_rows_idx] @ bg[tag]["Xf"].T).astype(np.int64)
                wbg = bg[tag]["w"]
                for ci, (name, s) in enumerate(sigs.items()):
                    pat = W.plant_pattern(s, case_ids, seed, tier, ci)
                    Rm, _, _ = W.reserved_block(s, d, cv[tier], pat)
                    Rf = Rm.astype(np.int64)
                    inter_all = Gbg + Rf[case_rows_idx] @ Rf.T
                    w_all = wbg + Rf.sum(1)
                    per = {}
                    for sp in ("calib", "test"):
                        qi = [k for k, c in enumerate(case_ids) if split[c] == sp]
                        recs = np.nonzero(sp_arr == sp)[0]
                        I, Wq, Wd, Y, Q, REC = [], [], [], [], [], []
                        for k in qi:
                            qrow = case_rows_idx[k]
                            rr = recs[recs != qrow]
                            I.append(inter_all[k, rr]); Wq.append(np.full(len(rr), w_all[qrow]))
                            Wd.append(w_all[rr]); Y.append(is_case[rr]); Q.append(np.full(len(rr), qrow)); REC.append(rr)
                        per[sp] = tuple(np.concatenate(v) for v in (I, Wq, Wd, Y, Q, REC))
                    It, Wqt, Wdt, Yt, Qt, RECt = per["test"]
                    Ic, _, _, Yc, _, _ = per["calib"]
                    # R1: reproduce WP4a test AUC/AUPRC exactly
                    sc = W.pair_scores(It, Wqt, Wdt)
                    for met in W.METRICS:
                        ref = auc_ref[(name, tier, L, seed, "test", met)]
                        got = (W.auc(sc[met], Yt), W.average_precision(sc[met], Yt))
                        if abs(got[0] - ref[0]) > 1e-12 or abs(got[1] - ref[1]) > 1e-12:
                            die(f"R1 AUC/AUPRC mismatch {name} {tag} seed {seed} {met}: {got} vs {ref}")
                        n_r1 += 1
                    # seed-0 primary: test pairs equal the exported WP4 pairs file
                    if s["primary"] and seed == 0:
                        pf = os.path.join(REPO, EXPORT_DIR, f"pairs_test_seed0_{tag}_{name}_{LABEL}.tsv")
                        rows = [l.rstrip("\n").split("\t") for l in open(pf) if not l.startswith("#")][1:]
                        exp = np.array(rows, dtype=np.int64)
                        mine = np.stack([Qt, RECt, Yt.astype(np.int64), It, Wqt, Wdt], 1)
                        key = lambda m: m[np.lexsort((m[:, 1], m[:, 0]))]
                        if not np.array_equal(key(exp), key(mine)):
                            die(f"seed-0 test pairs differ from exported WP4 pairs: {tag}")
                        seed0_export_check[tag] = {"file": rel(pf), "sha256": sha256_file(pf), "pairs": int(len(exp)),
                                                   "identical": True}
                        in_hash[rel(pf)] = seed0_export_check[tag]["sha256"]
                    base = {"config": name, "primary": bool(s["primary"]), "tier": tier, "L": L, "seed": seed,
                            "n_pos": int(Yt.sum()), "n_neg": int((~Yt).sum())}
                    row = dict(base)
                    row["AUC_c"] = W.auc(It, Yt)
                    row["AUPRC_c"] = W.average_precision(It, Yt)
                    row["AUC_jaccard"] = float(W.auc(sc["jaccard"], Yt))
                    for k in (1, 2):
                        cc = confusion(It >= k, Yt)
                        row.update({f"c_ge{k}_{kk}": v for kk, v in cc.items()})
                    for objective in ("Youden", "F1"):
                        kstar, cobj = calibrate_k(Ic, Yc, objective)
                        cc = confusion(It >= kstar, Yt)
                        row[f"c_cal_{objective}_k"] = kstar
                        row.update({f"c_cal_{objective}_{kk}": v for kk, v in cc.items()})
                        for tmod in W.T_MODS:
                            ref = tau_ref.get((name, tier, L, seed, objective, tmod))
                            pre = f"jac_{objective}_t{tmod}"
                            if ref is None:
                                row[f"{pre}_a"] = None
                                continue
                            aa, bb = int(ref["a"]), int(ref["b"])
                            te = W.apply_tau(aa, bb, It, Wqt, Wdt, Yt)
                            for kk in ("TP", "FP", "FN", "TN"):
                                if te[kk] != int(ref[f"test_{kk}"]):
                                    die(f"R2 mismatch {name} {tag} seed {seed} {objective} t={tmod} {kk}")
                            n_r2 += 1
                            row.update({f"{pre}_a": aa, f"{pre}_b": bb, f"{pre}_TPR": te["TPR"], f"{pre}_FPR": te["FPR"],
                                        f"{pre}_precision": te["precision"], f"{pre}_F1": te["F1"]})
                            Z = (aa + bb) * It - aa * (Wqt + Wdt)
                            zbit = Z >= 0
                            for k in (1, 2):
                                dd = disagreement(zbit, It >= k, Yt)
                                if k == 1 and dd["n_Z1_c0"] != 0:
                                    die("Z >= 0 with c = 0 (Guard 1 violated?)")
                                row.update({f"dis_{objective}_t{tmod}_c{k}_{kk}": v for kk, v in dd.items()})
                    runs.append(row)
        print(f"seed {seed} done ({time.time() - t0:.1f} s)", flush=True)

    for path, h in real_hashes.items():
        if sha256_file(path) != h:
            die(f"REAL file changed during run: {path}")
    for p in input_paths:
        if sha256_file(p) != in_hash[rel(p)]:
            die(f"input changed during run: {rel(p)}")

    # ------------------------------------------------------------------ aggregate
    configs = list(sigs)
    prim = [n for n, s_ in sigs.items() if s_["primary"]][0]
    summary = {}
    for name in configs:
        for tier in W.TIERS:
            for L in W.LS:
                rr = [r for r in runs if r["config"] == name and r["tier"] == tier and r["L"] == L]
                S = {"n_seeds": len(rr)}
                for key in ("AUC_c", "AUPRC_c", "AUC_jaccard",
                            "c_ge1_TPR", "c_ge1_FPR", "c_ge1_precision", "c_ge1_F1",
                            "c_ge2_TPR", "c_ge2_FPR", "c_ge2_precision", "c_ge2_F1",
                            "c_cal_Youden_TPR", "c_cal_Youden_FPR", "c_cal_F1_TPR", "c_cal_F1_FPR"):
                    S[key] = quart([r[key] for r in rr])
                S["c_cal_Youden_k_counts"] = {str(k): sum(r["c_cal_Youden_k"] == k for r in rr) for k in range(1, K_MAX + 1)
                                              if any(r["c_cal_Youden_k"] == k for r in rr)}
                S["c_cal_F1_k_counts"] = {str(k): sum(r["c_cal_F1_k"] == k for r in rr) for k in range(1, K_MAX + 1)
                                          if any(r["c_cal_F1_k"] == k for r in rr)}
                S["AUC_c_minus_jaccard"] = quart([r["AUC_c"] - r["AUC_jaccard"] for r in rr])
                for objective in ("Youden", "F1"):
                    for tmod in W.T_MODS:
                        pre = f"jac_{objective}_t{tmod}"
                        ok = [r for r in rr if r.get(f"{pre}_a") is not None]
                        S[pre] = {"n_seeds": len(ok), "TPR": quart([r[f"{pre}_TPR"] for r in ok]),
                                  "FPR": quart([r[f"{pre}_FPR"] for r in ok]), "F1": quart([r[f"{pre}_F1"] for r in ok])}
                        for k in (1, 2):
                            dk = f"dis_{objective}_t{tmod}_c{k}"
                            tot = {kk: sum(r[f"{dk}_{kk}"] for r in ok) for kk in
                                   ("n_pairs", "n_disagree", "n_Z1_c0", "n_Z0_c1", "n_pos", "n_disagree_pos", "n_neg", "n_disagree_neg")}
                            S[dk] = {"pooled": tot,
                                     "pooled_pct": 100 * tot["n_disagree"] / tot["n_pairs"] if tot["n_pairs"] else None,
                                     "pooled_pct_pos": 100 * tot["n_disagree_pos"] / tot["n_pos"] if tot["n_pos"] else None,
                                     "pooled_pct_neg": 100 * tot["n_disagree_neg"] / tot["n_neg"] if tot["n_neg"] else None,
                                     "per_seed_pct": quart([100 * r[f"{dk}_n_disagree"] / r[f"{dk}_n_pairs"] for r in ok]),
                                     "n_seeds_zero_disagreement": sum(r[f"{dk}_n_disagree"] == 0 for r in ok)}
                summary[f"{name}|{tier}|L{L}"] = S

    # ------------------------------------------------------------------ write
    script_path = os.path.abspath(__file__)
    script_sha = sha256_file(script_path)
    csv_path = os.path.join(outdir, f"wp6a_shared_variant_baseline_runs_{LABEL}.csv")
    fields = list(runs[0].keys())
    for r in runs:
        for k in r:
            if k not in fields:
                fields.append(k)
    with open(csv_path, "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
        wr.writeheader()
        for r in runs:
            wr.writerow({k: r.get(k) for k in fields})
    out = {
        "label": LABEL,
        "description": "Controlled benchmark with a synthetic ClinVar spike-in on real 1000G carrier vectors: plaintext "
                       "baseline c_i = <q,x_i> >= k vs calibrated Jaccard I(Z_i >= 0) on the WP4a v2 test pairs.",
        "date": datetime.date.today().isoformat(),
        "software": {"python": platform.python_version(), "numpy": np.__version__,
                     "script": rel(script_path), "script_sha256": script_sha,
                     "wp4a_library": WP4A_SCRIPT, "wp4a_library_sha256": wp4a_sha, "argv": sys.argv[1:],
                     "OMP_NUM_THREADS": os.environ.get("OMP_NUM_THREADS"), "runtime_s": round(time.time() - t0, 1)},
        "inputs_sha256": in_hash,
        "real_sha256_before_after_unchanged": {rel(p): h for p, h in real_hashes.items()},
        "reproduction_checks": {
            "R0_case_lists_equal_wp4a_cases_csv": True,
            "R1_test_auc_auprc_equal_wp4a_auc_runs": n_r1,
            "R2_test_confusion_equal_wp4a_tau_runs": n_r2,
            "R3_seed0_primary_test_pairs_equal_exported_wp4_pairs": seed0_export_check},
        "params": {"seeds": seeds, "n_cases_per_split": n_cases, "configs": configs, "primary": prim,
                   "split_used": "test (calibration split only for k* of the calibrated c rule)",
                   "fixed_rules": ["c_i >= 1", "c_i >= 2"], "calibrated_rule": f"c_i >= k*, k* in 1..{K_MAX} on calibration split",
                   "tau_source": f"{WP4A_TAU} (objective Youden/F1, t in {list(W.T_MODS)}); C1 main = Youden, t = {T_MAIN}",
                   "stats": "median [Q1, Q3] over seeds = statistics.quantiles(method='inclusive') (same as C1 table generator); "
                            "disagreement pooled over seeds = sum(disagreeing pairs) / sum(pairs)"},
        "summary": summary,
        "files": {"runs_csv": rel(csv_path)},
    }
    jpath = os.path.join(outdir, f"wp6a_shared_variant_baseline_{LABEL}.json")
    with open(jpath, "w") as fh:
        json.dump(out, fh, indent=1, sort_keys=False)
    write_md(out, os.path.join(outdir, f"wp6a_shared_variant_baseline_{LABEL}.md"), W.TIERS, W.LS, prim, configs)
    print(f"R1 checks {n_r1}, R2 checks {n_r2}; wrote {rel(jpath)} ({time.time() - t0:.1f} s)")


def fq(q, d=3):
    if q["median"] is None:
        return "n/a"
    if q["q1"] is None:
        return f"{q['median']:.{d}f}"
    return f"{q['median']:.{d}f} [{q['q1']:.{d}f}, {q['q3']:.{d}f}]"


def write_md(out, path, tiers, Ls, prim, configs):
    S = out["summary"]
    L_ = []
    L_.append("# WP6a — Baseline \"shares ≥ k rare variants\" vs calibrated Jaccard (plaintext)")
    L_.append("")
    L_.append(f"**Label:** `{out['label']}` — controlled benchmark with a synthetic ClinVar spike-in on real 1000G carrier vectors "
              "(REAL 1000G chr22 background + SYNTHETIC PLA2G6/ARSA spike-in).  ")
    L_.append(f"**Date:** {out['date']}. **Script:** `{out['software']['script']}` (sha256 `{out['software']['script_sha256']}`), "
              f"imports `{out['software']['wp4a_library']}` unchanged (sha256 `{out['software']['wp4a_library_sha256']}`). "
              f"Runtime {out['software']['runtime_s']} s, `OMP_NUM_THREADS={out['software']['OMP_NUM_THREADS']}`.")
    L_.append("")
    rc = out["reproduction_checks"]
    L_.append("## Reproduction of the WP4a test pairs")
    L_.append(f"- R0: case lists equal the WP4a cases CSV for every seed and tier.")
    L_.append(f"- R1: {rc['R1_test_auc_auprc_equal_wp4a_auc_runs']:,} test AUC/AUPRC values (4 metrics × 5 configurations × "
              "3 tiers × 2 L × 20 seeds) equal the WP4a `auc_runs` CSV (|diff| ≤ 1e-12).")
    L_.append(f"- R2: {rc['R2_test_confusion_equal_wp4a_tau_runs']:,} test confusion matrices (WP4a τ, Youden/F1 × both t) "
              "equal the WP4a `tau_runs` CSV exactly.")
    r3 = ", ".join("{}: {:,}".format(k, v["pairs"]) for k, v in rc["R3_seed0_primary_test_pairs_equal_exported_wp4_pairs"].items())
    L_.append(f"- R3: seed-0 primary test pairs equal the exported WP4 pair files ({r3} pairs).")
    L_.append("")
    L_.append(f"## Primary configuration `{prim}` — test split, 20 seeds, median [Q1, Q3]")
    L_.append("")
    L_.append("Jaccard τ = WP4a Youden τ at t = 1032193 (the τ of the C1 retrieval table). c_i = ⟨q, x_i⟩ = number of shared rare "
              "variants (background + reserved slots).")
    L_.append("")
    L_.append("| Tier, L | AUC Jaccard | AUC c_i | Jaccard@τ TPR | Jaccard@τ FPR | c≥1 TPR | c≥1 FPR | c≥2 TPR | c≥2 FPR | "
              "Disagree Z vs c≥1 (pooled %) | of which on positives / negatives (%) |")
    L_.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for t in tiers:
        for L in Ls:
            s = S[f"{prim}|{t}|L{L}"]
            j = s[f"jac_Youden_t1032193"]
            dd = s["dis_Youden_t1032193_c1"]
            L_.append(f"| {t}, L={L} | {fq(s['AUC_jaccard'])} | {fq(s['AUC_c'])} | {fq(j['TPR'], 2)} | {fq(j['FPR'], 2)} | "
                      f"{fq(s['c_ge1_TPR'], 2)} | {fq(s['c_ge1_FPR'], 2)} | {fq(s['c_ge2_TPR'], 2)} | {fq(s['c_ge2_FPR'], 2)} | "
                      f"{dd['pooled_pct']:.2f} ({dd['pooled']['n_disagree']:,}/{dd['pooled']['n_pairs']:,}) | "
                      f"{dd['pooled_pct_pos']:.2f} / {dd['pooled_pct_neg']:.2f} |")
    L_.append("")
    L_.append("Disagreement = pairs where I(Z_i ≥ 0) ≠ I(c_i ≥ 1). Every disagreement is \"c_i ≥ 1 but Z_i < 0\" "
              "(Z_i ≥ 0 implies c_i ≥ 1 under Guard 1; checked: 0 pairs with Z_i ≥ 0 and c_i = 0).")
    L_.append("")
    L_.append("### Calibrated integer rule c_i ≥ k* (k* chosen on the calibration split, Youden)")
    L_.append("")
    L_.append("| Tier, L | k* counts over seeds | TPR | FPR | Disagree Z vs c≥2 (pooled %) |")
    L_.append("|---|---|---|---|---|")
    for t in tiers:
        for L in Ls:
            s = S[f"{prim}|{t}|L{L}"]
            dd = s["dis_Youden_t1032193_c2"]
            L_.append(f"| {t}, L={L} | {s['c_cal_Youden_k_counts']} | {fq(s['c_cal_Youden_TPR'], 2)} | {fq(s['c_cal_Youden_FPR'], 2)} | "
                      f"{dd['pooled_pct']:.2f} |")
    L_.append("")
    L_.append("## All configurations (test split, median over 20 seeds)")
    L_.append("")
    L_.append("| Config | Tier, L | AUC Jaccard | AUC c_i | ΔAUC (c − J) median [Q1, Q3] | Disagree Z(Youden, t=1032193) vs c≥1 (%) |")
    L_.append("|---|---|---|---|---|---|")
    for name in configs:
        for t in tiers:
            for L in Ls:
                s = S[f"{name}|{t}|L{L}"]
                L_.append(f"| {name} | {t}, L={L} | {fq(s['AUC_jaccard'])} | {fq(s['AUC_c'])} | {fq(s['AUC_c_minus_jaccard'])} | "
                          f"{s['dis_Youden_t1032193_c1']['pooled_pct']:.2f} |")
    L_.append("")
    L_.append("## Reading")
    L_.append("")
    L_.append("- This is a plaintext analysis on the same pairs as WP4a; no BFV or latency run. The numbers are a finding for the "
              "Discussion: if c_i ≥ 1 performs like Jaccard at the calibrated τ, the calibrated threshold sits in the "
              "\"shares ≥ 1–2 rare variants\" regime (the mechanism behind the strict-policy trade-off).")
    L_.append("- c_i alone is the size-unnormalised inner product; the AUC comparison shows whether the union normalisation of "
              "Jaccard adds ranking power beyond counting shared variants.")
    L_.append("- Inputs (sha256) and the full per-run table: see the JSON and CSV in this folder.")
    with open(path, "w") as fh:
        fh.write("\n".join(L_) + "\n")


if __name__ == "__main__":
    main()
