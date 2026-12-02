#!/usr/bin/env python3
"""
paillier_feasibility.py — PAIL1 small feasibility test of the Paillier baseline (SYNTHETIC data only).

Setting (additive-HE pattern "clinician holds the key", CLAUDE.md §7 2026-11-27):
  clinician : generates the 3072-bit key, sends [[q_j]] for j = 1..L and [[|q|]]
  RS        : holds x_i in PLAINTEXT, computes
                 [[<q,x_i>]] = sum_{j in supp(x_i)} [[q_j]]
                 [[Z_i]]     = (a+b)[[<q,x_i>]] - a[[|q|]] - a|x_i|
              and re-randomises the result ciphertext (r^n) before sending it back
  clinician : decrypts Z_i (signed mapping mod n)

Baseline scope (review REV16, option WP4b-A): clinician-key Paillier evaluation of [[Z_i]] is a LOWER BOUND on
the cost of the additive-HE baseline. A 1-bit release needs an interactive comparison (Salem et al., PoPETs 2019),
which is not implemented or measured here. Therefore the clinician sees the exact Z_i: NO output privacy.
The randomisation rho*Z_i + s was rejected by REV16 and must not be used.
NOT enforced: q_j in {0,1} (no zero-knowledge proof), [[|q|]] consistent with the q_j, query budget.
NOT here: Okamoto-Uchiyama, REAL data, comparison against BFV (that is WP4b).

The seed fixes the synthetic vectors only. Keys and encryption randomness come from phe
(random.SystemRandom) and are intentionally not seeded, so timings and ciphertexts differ per run.

Run (repo root, venv outside the repo):
  OMP_NUM_THREADS=1 ~/.venvs/doctoral-paillier/bin/python -I experiments/scripts/paillier_feasibility.py
"""
import argparse
import datetime
import hashlib
import json
import os
import platform
import random
import statistics
import sys
import time
from fractions import Fraction
from importlib.metadata import version
from math import gcd
from pathlib import Path

import gmpy2
import phe.util
from phe import paillier

REPO = Path(__file__).resolve().parents[2]
DATA_LABEL = "SYNTHETIC"
DATE = "2026-12-01"
STEM = f"paillier_feasibility_{DATA_LABEL}_v2_{DATE}"
DEFAULT_OUT = f"experiments/results/paillier_feasibility_{DATA_LABEL}_{DATE}"

BASELINE_SCOPE = ("Clinician-key Paillier evaluation of [[Z_i]] = lower bound on cost. A 1-bit release needs an "
                  "interactive comparison (Salem et al., PoPETs 2019, doi:10.2478/popets-2019-0004).")
NOT_COVERED = [
    "interactive comparison for the 1-bit release: not implemented, its cost is not measured",
    "protection against a malicious clinician (per-locus zero-knowledge proofs, O(L)): not implemented",
    "output privacy: the clinician decrypts the exact Z_i (rho*Z_i + s was rejected by review REV16; not used)",
]


# ----------------------------------------------------------------------------- guards / reference
def check_tau(a, b):
    if a <= 0 or b <= 0 or a > b or gcd(a, b) != 1:
        raise ValueError(f"tau = {a}/{b} must be a reduced fraction in (0,1]")


def guard1(supp, L, w_max, who):
    if len(set(supp)) != len(supp) or any(j < 0 or j >= L for j in supp):
        raise ValueError(f"{who}: support must hold distinct positions in [0, L)")
    if not 1 <= len(supp) <= w_max:
        raise ValueError(f"Guard 1: |{who}| = {len(supp)} outside [1, {w_max}]")


def plain_reference(supp_q, supp_x, a, b):
    """Plaintext oracle from set operations; the bit comes from the rational Jaccard itself."""
    q, x = set(supp_q), set(supp_x)
    inter, union = len(q & x), len(q | x)
    z = (a + b) * inter - a * (len(q) + len(x))
    return z, int(Fraction(inter, union) >= Fraction(a, b)), inter


# ----------------------------------------------------------------------------- synthetic records
def make_record(rng, supp_q, L, v, c):
    """Record of weight v sharing exactly c positions with the query."""
    q = set(supp_q)
    if not (0 <= c <= min(len(q), v)) or v - c > L - len(q):
        raise ValueError(f"infeasible record: |q|={len(q)}, v={v}, c={c}, L={L}")
    shared = rng.sample(sorted(q), c)
    other = set()
    while len(other) < v - c:
        j = rng.randrange(L)
        if j not in q:
            other.add(j)
    return sorted(set(shared) | other)


def record_specs(rng, u, a, b, v_min, v_max, n_random):
    """(case name, |x_i|, <q,x_i>) list for one query and one tau."""
    specs = []
    for target in (-1, 0, 1):  # boundary: Z_i = (a+b)c - a(u+v) = target
        feasible = []
        for v in range(v_min, v_max + 1):
            num = target + a * (u + v)
            if num % (a + b) == 0 and 0 <= num // (a + b) <= min(u, v):
                feasible.append((v, num // (a + b)))
        if not feasible:
            raise RuntimeError(f"no record gives Z={target} for |q|={u}, tau={a}/{b}")
        v, c = rng.choice(feasible)
        specs.append((f"boundary_Z={target:+d}", v, c))
    specs.append(("disjoint_min_weight", v_min, 0))
    specs.append(("disjoint_max_weight", v_max, 0))
    specs.append(("identical_to_query", u, u))
    for k in range(n_random):
        v = rng.randint(v_min, v_max)
        top = min(u, v)
        if k % 2 == 0:  # near the threshold, so that both bits occur
            c = min(top, max(0, (a * (u + v)) // (a + b) + rng.randint(-3, 3)))
        else:
            c = rng.randint(0, top)
        specs.append((f"random_{k}", v, c))
    return specs


# ----------------------------------------------------------------------------- protocol steps
def rs_eval(ct_q, ct_norm_q, supp_x, a, b):
    """[[Z_i]] before re-randomisation. Uses only public-key operations and plaintext x_i."""
    it = iter(supp_x)
    acc = ct_q[next(it)]
    for j in it:
        acc = acc + ct_q[j]
    return acc * (a + b) + ct_norm_q * (-a) + (-a * len(supp_x))


def signed(m, n):
    return m - n if m > (n - 1) // 2 else m


def to_wire(ct, width):
    # be_secure=True re-randomises only if the ciphertext has not been re-randomised yet.
    return ct.ciphertext(be_secure=True).to_bytes(width, "big")


def from_wire(pk, blob):
    return paillier.EncryptedNumber(pk, int.from_bytes(blob, "big"), 0)


# ----------------------------------------------------------------------------- utilities
def ms(t0, t1):
    return (t1 - t0) / 1e6


def stats(samples):
    return {"n": len(samples), "median": statistics.median(samples), "min": min(samples),
            "max": max(samples), "mean": statistics.fmean(samples)}


def read_first(path, prefix=None):
    try:
        with open(path) as fh:
            for line in fh:
                if prefix is None:
                    return line.strip()
                if line.startswith(prefix):
                    return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return "unknown"


def environment():
    return {
        "started": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
        "cpu": read_first("/proc/cpuinfo", "model name"),
        "logical_cpus": os.cpu_count(),
        "scaling_governor": read_first("/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor"),
        "platform": platform.platform(),
        "python": platform.python_version(),
        "phe": version("phe"),
        "gmpy2": gmpy2.version(),
        "gmp": gmpy2.mp_version(),
        "phe_uses_gmpy2": bool(phe.util.HAVE_GMP),
        "OMP_NUM_THREADS": os.environ.get("OMP_NUM_THREADS"),
        "loadavg_start": list(os.getloadavg()),
    }


def log(msg):
    print(msg, flush=True)


# ----------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--key-bits", type=int, default=3072)
    ap.add_argument("--L", type=int, nargs="+", default=[4096, 8192])
    ap.add_argument("--taus", nargs="+", default=["1/5", "1/10"], help="illustrative only, not a clinical standard")
    ap.add_argument("--query-weights", type=int, nargs="+", default=[20, 59, 120, 180, 250],
                    help="one fully encrypted query per entry and per L (these are the timing repetitions)")
    ap.add_argument("--record-weights", type=int, nargs="+", default=[20, 59, 120, 250],
                    help="|x_i| values for the per-record timing loop")
    ap.add_argument("--v-min", type=int, default=20)
    ap.add_argument("--v-max", type=int, default=250)
    ap.add_argument("--w-max", type=int, default=500)
    ap.add_argument("--random-records", type=int, default=6, help="random records per query and tau")
    ap.add_argument("--keygen-reps", type=int, default=20)
    ap.add_argument("--enc-single-reps", type=int, default=100)
    ap.add_argument("--eval-reps", type=int, default=30)
    ap.add_argument("--decrypt-reps", type=int, default=100)
    ap.add_argument("--seed", type=int, default=20261201)
    ap.add_argument("--out-dir", default=DEFAULT_OUT, help="relative to the repo root, or absolute")
    ap.add_argument("--rerender", metavar="OLD_JSON",
                    help="do not measure: rewrite the scope text of an earlier result into the current version")
    args = ap.parse_args()

    if args.rerender:
        return rerender(args)

    if not phe.util.HAVE_GMP:
        raise SystemExit("phe is not using gmpy2; install gmpy2 in the venv")
    if os.environ.get("OMP_NUM_THREADS") != "1":
        raise SystemExit("set OMP_NUM_THREADS=1 (required by the task specification)")
    if min(args.keygen_reps, args.eval_reps, args.decrypt_reps, args.enc_single_reps, len(args.query_weights)) < 5:
        raise SystemExit("every timing needs at least 5 repetitions")
    taus = []
    for s in args.taus:
        a, b = (int(p) for p in s.split("/"))
        check_tau(a, b)
        taus.append((a, b))

    json_path, md_path = output_paths(args.out_dir)
    out = json_path.parent

    t_start = time.perf_counter()
    env = environment()
    rng = random.Random(args.seed)
    log(f"PAIL1 Paillier feasibility ({DATA_LABEL}) | phe {env['phe']} | gmpy2 {env['gmpy2']} ({env['gmp']}) | "
        f"HAVE_GMP={env['phe_uses_gmpy2']} | OMP_NUM_THREADS={env['OMP_NUM_THREADS']}")
    log(f"CPU: {env['cpu']} | governor={env['scaling_governor']} | load={env['loadavg_start']}")

    # ---- 1. key generation
    keygen = []
    for _ in range(args.keygen_reps):
        t0 = time.perf_counter_ns()
        pk, sk = paillier.generate_paillier_keypair(n_length=args.key_bits)
        keygen.append(ms(t0, time.perf_counter_ns()))
        if pk.n.bit_length() != args.key_bits:
            raise RuntimeError("unexpected modulus size")
    ct_bytes = (pk.nsquare.bit_length() + 7) // 8
    log(f"[1] KeyGen {args.key_bits}-bit x{args.keygen_reps}: median {statistics.median(keygen):.1f} ms "
        f"(range {min(keygen):.1f}-{max(keygen):.1f}); ciphertext {ct_bytes} B")

    enc_single = []
    for k in range(args.enc_single_reps):
        t0 = time.perf_counter_ns()
        pk.encrypt(k & 1)
        enc_single.append(ms(t0, time.perf_counter_ns()))
    log(f"[2] single bit encryption x{len(enc_single)}: median {statistics.median(enc_single):.3f} ms")

    # ---- 2. query encryption + correctness. Repetitions are interleaved over L to spread machine drift.
    for L in args.L:
        if args.v_max + max(args.query_weights) > L:
            raise SystemExit(f"L={L} too small for the requested weights")
    enc_query = {L: [] for L in args.L}
    enc_norm = {L: [] for L in args.L}
    sizes = {}
    pair_rows = []
    negative = {"dropped_position_detected": [], "rerandomised_differs_same_plaintext": []}
    kept = {}  # one encrypted query per L for the per-record timing loop
    for rep, u in enumerate(args.query_weights):
        for L in args.L:
            supp_q = sorted(rng.sample(range(L), u))
            guard1(supp_q, L, args.w_max, "q")
            bits = [0] * L
            for j in supp_q:
                bits[j] = 1
            load0 = os.getloadavg()[0]
            t0 = time.perf_counter_ns()
            ct_q_client = [pk.encrypt(v) for v in bits]
            t1 = time.perf_counter_ns()
            ct_norm_client = pk.encrypt(u)
            t2 = time.perf_counter_ns()
            enc_query[L].append(ms(t0, t1))
            enc_norm[L].append(ms(t1, t2))

            blob = b"".join(to_wire(c, ct_bytes) for c in ct_q_client) + to_wire(ct_norm_client, ct_bytes)
            sizes[L] = {"ciphertexts": L + 1, "query_bytes": len(blob), "response_bytes_per_record": ct_bytes}
            parts = [from_wire(pk, blob[k * ct_bytes:(k + 1) * ct_bytes]) for k in range(L + 1)]
            ct_q, ct_norm = parts[:L], parts[L]
            kept[L] = (supp_q, ct_q, ct_norm)

            n_bad = 0
            for a, b in taus:
                for case, v, c in record_specs(rng, u, a, b, args.v_min, args.v_max, args.random_records):
                    supp_x = make_record(rng, supp_q, L, v, c)
                    guard1(supp_x, L, args.w_max, "x_i")
                    z_ref, bit_ref, inter = plain_reference(supp_q, supp_x, a, b)
                    if inter != c:
                        raise RuntimeError("synthetic record does not have the requested overlap")
                    ct_z = rs_eval(ct_q, ct_norm, supp_x, a, b)
                    ct_z.obfuscate()
                    reply = from_wire(pk, to_wire(ct_z, ct_bytes))
                    z = signed(sk.raw_decrypt(reply.ciphertext(be_secure=False)), pk.n)
                    z_phe = sk.decrypt(reply)  # cross-check with phe's own signed decoding
                    row = {"L": L, "query_rep": rep, "tau": f"{a}/{b}", "case": case, "q_weight": u,
                           "x_weight": v, "overlap": c, "z_ref": z_ref, "z_dec": z, "z_phe": z_phe,
                           "bit_ref": bit_ref, "bit_dec": int(z >= 0)}
                    pair_rows.append(row)
                    n_bad += (z != z_ref) or (z_phe != z_ref) or (int(z >= 0) != bit_ref)

                # negative control: dropping one shared position must change the decrypted value
                supp_x = make_record(rng, supp_q, L, args.v_min + 1, 5)
                shared = next(j for j in supp_x if j in set(supp_q))
                wrong = rs_eval(ct_q, ct_norm, [j for j in supp_x if j != shared], a, b)
                z_wrong = signed(sk.raw_decrypt(wrong.ciphertext(be_secure=False)), pk.n)
                negative["dropped_position_detected"].append(z_wrong != plain_reference(supp_q, supp_x, a, b)[0])
                # control: re-randomisation changes the ciphertext but not the plaintext
                ct_z = rs_eval(ct_q, ct_norm, supp_x, a, b)
                before = ct_z.ciphertext(be_secure=False)
                ct_z.obfuscate()
                after = ct_z.ciphertext(be_secure=False)
                negative["rerandomised_differs_same_plaintext"].append(
                    before != after and sk.raw_decrypt(before) == sk.raw_decrypt(after))
            log(f"[3] rep {rep + 1}/{len(args.query_weights)} L={L} |q|={u}: encrypt {L} ciphertexts "
                f"{ms(t0, t1) / 1000:.2f} s (load {load0:.2f}); mismatching pairs: {n_bad}")

    # ---- 3. per-record evaluation timing
    eval_timing = []
    for L in args.L:
        supp_q, ct_q, ct_norm = kept[L]
        for a, b in taus:
            for v in args.record_weights:
                records = [make_record(rng, supp_q, L, v, min(len(supp_q), v) // 4)
                           for _ in range(args.eval_reps)]
                rs_eval(ct_q, ct_norm, records[0], a, b).obfuscate()  # warm-up
                compute, rerand, total = [], [], []
                for supp_x in records:
                    t0 = time.perf_counter_ns()
                    ct_z = rs_eval(ct_q, ct_norm, supp_x, a, b)
                    t1 = time.perf_counter_ns()
                    ct_z.obfuscate()
                    t2 = time.perf_counter_ns()
                    compute.append(ms(t0, t1))
                    rerand.append(ms(t1, t2))
                    total.append(ms(t0, t2))
                eval_timing.append({"L": L, "tau": f"{a}/{b}", "x_weight": v, "homomorphic_ms": stats(compute),
                                    "rerandomise_ms": stats(rerand), "total_ms": stats(total)})
    log(f"[4] per-record evaluation timed ({len(eval_timing)} settings x {args.eval_reps} records)")

    # ---- 4. decryption timing
    supp_q, ct_q, ct_norm = kept[args.L[0]]
    a, b = taus[0]
    replies = []
    for k in range(args.decrypt_reps):
        v = args.record_weights[k % len(args.record_weights)]
        supp_x = make_record(rng, supp_q, args.L[0], v, min(len(supp_q), v) // (2 + k % 5))
        ct_z = rs_eval(ct_q, ct_norm, supp_x, a, b)
        replies.append((ct_z.ciphertext(be_secure=True), plain_reference(supp_q, supp_x, a, b)[0]))
    sk.raw_decrypt(replies[0][0])  # warm-up
    decrypt, decrypt_ok = [], True
    for c, z_ref in replies:
        t0 = time.perf_counter_ns()
        z = signed(sk.raw_decrypt(c), pk.n)
        decrypt.append(ms(t0, time.perf_counter_ns()))
        decrypt_ok &= z == z_ref
    log(f"[5] decryption x{len(decrypt)}: median {statistics.median(decrypt):.3f} ms")

    # ---- 5. checks
    correctness = []
    for L in args.L:
        for a, b in taus:
            rows = [r for r in pair_rows if r["L"] == L and r["tau"] == f"{a}/{b}"]
            correctness.append({
                "L": L, "tau": f"{a}/{b}", "pairs": len(rows),
                "mismatch_z": sum(r["z_dec"] != r["z_ref"] or r["z_phe"] != r["z_ref"] for r in rows),
                "mismatch_bit": sum(r["bit_dec"] != r["bit_ref"] for r in rows),
                "bit1": sum(r["bit_ref"] for r in rows), "bit0": sum(1 - r["bit_ref"] for r in rows),
                "z_zero": sum(r["z_ref"] == 0 for r in rows),
                "z_min": min(r["z_ref"] for r in rows), "z_max": max(r["z_ref"] for r in rows)})

    def rejected(supp):
        try:
            guard1(supp, args.L[0], args.w_max, "selftest")
        except ValueError:
            return True
        return False

    checks = {
        "zero_mismatch_all_configs": all(c["mismatch_z"] == 0 and c["mismatch_bit"] == 0 for c in correctness),
        "at_least_20_pairs_per_config": all(c["pairs"] >= 20 for c in correctness),
        "both_bits_and_Z0_present": all(c["bit1"] > 0 and c["bit0"] > 0 and c["z_zero"] > 0 for c in correctness),
        "decrypt_timing_values_correct": bool(decrypt_ok),
        "control_dropped_position_detected": all(negative["dropped_position_detected"]),
        "control_rerandomise_keeps_plaintext": all(negative["rerandomised_differs_same_plaintext"]),
        "guard1_rejects_empty_overweight_duplicate": all(
            rejected(s) for s in ([], list(range(args.w_max + 1)), [1, 1])),
    }
    env["loadavg_end"] = list(os.getloadavg())
    env["process_threads_at_end"] = int(read_first("/proc/self/status", "Threads"))
    env["wall_clock_s"] = round(time.perf_counter() - t_start, 1)
    exit_code = 0 if all(checks.values()) else 1

    result = {
        "task": "PAIL1", "data_label": DATA_LABEL, "script": "experiments/scripts/paillier_feasibility.py",
        "environment": env,
        "parameters": {**{k: v for k, v in vars(args).items() if k not in ("out_dir", "rerender")},
                       "modulus_bits": pk.n.bit_length(), "tau_note": "illustrative, not a clinical standard"},
        "keygen_ms": {**stats(keygen), "samples": keygen},
        "encrypt_single_bit_ms": {**stats(enc_single), "samples": enc_single},
        "encrypt_query_ms": {str(L): {**stats(enc_query[L]), "samples": enc_query[L]} for L in args.L},
        "encrypt_norm_ms": {str(L): {**stats(enc_norm[L]), "samples": enc_norm[L]} for L in args.L},
        "per_record_eval": eval_timing,
        "decrypt_ms": {**stats(decrypt), "samples": decrypt},
        "sizes": {"ciphertext_bytes": ct_bytes, "public_modulus_bytes": (pk.n.bit_length() + 7) // 8,
                  "per_L": {str(L): sizes[L] for L in args.L},
                  "note": "fixed-width big-endian integers; no protocol framing; response = one ciphertext"},
        "correctness": correctness, "pairs": pair_rows,
        "checks": checks, "baseline_scope": BASELINE_SCOPE, "not_covered": NOT_COVERED, "exit_code": exit_code,
    }
    out.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(result, indent=1) + "\n")
    md_path.write_text(render_md(result))

    for c in correctness:
        log(f"    L={c['L']} tau={c['tau']}: {c['pairs']} pairs, mismatch Z={c['mismatch_z']} "
            f"bit={c['mismatch_bit']} (bit1={c['bit1']}, bit0={c['bit0']}, Z=0: {c['z_zero']})")
    for name, ok in checks.items():
        log(f"    {'PASS' if ok else 'FAIL'}  {name}")
    log(f"written: {os.path.relpath(json_path, REPO)}")
    log(f"written: {os.path.relpath(md_path, REPO)}")
    log(f"wall clock {env['wall_clock_s']} s | load end {env['loadavg_end']} | "
        f"threads {env['process_threads_at_end']} | exit code {exit_code}")
    return exit_code


def output_paths(out_dir):
    out = Path(out_dir)
    out = out if out.is_absolute() else REPO / out
    json_path, md_path = out / f"{STEM}.json", out / f"{STEM}.md"
    if json_path.exists() or md_path.exists():
        raise SystemExit(f"{STEM}.json/.md already exist; results are never overwritten (use a new version)")
    return json_path, md_path


def rerender(args):
    """Text-only new version: every measured field is copied unchanged from the old JSON."""
    old_path = Path(args.rerender)
    old_path = old_path if old_path.is_absolute() else REPO / old_path
    old = json.loads(old_path.read_text())
    text_keys = {"todo_not_implemented", "baseline_scope", "not_covered", "relabelled_from"}
    new = {k: v for k, v in old.items() if k not in text_keys}
    new.update(baseline_scope=BASELINE_SCOPE, not_covered=NOT_COVERED,
               relabelled_from={"file": old_path.name, "sha256": hashlib.sha256(old_path.read_bytes()).hexdigest(),
                                "note": "scope text only; no new measurement"})
    json_path, md_path = output_paths(args.out_dir)
    json_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json.dumps(new, indent=1) + "\n")
    md_path.write_text(render_md(new))
    reread = json.loads(json_path.read_text())
    measured = [k for k in old if k not in text_keys]
    same = all(reread[k] == old[k] for k in measured)
    log(f"relabelled {old_path.name} -> {json_path.name}; {len(measured)} measured fields identical: {same}")
    log(f"written: {os.path.relpath(md_path, REPO)}")
    return 0 if same else 1


def render_md(r):
    e, p = r["environment"], r["parameters"]
    f = lambda s: f"{s['median']:.3f} | {s['min']:.3f} – {s['max']:.3f} | {s['n']}"
    o = [f"# Paillier feasibility — {r['data_label']} (PAIL1, {DATE})", "",
         "Generated by `experiments/scripts/paillier_feasibility.py`. **SYNTHETIC** binary vectors; not WP4/WP4b.",
         f"**Baseline scope:** {r['baseline_scope']}",
         "The clinician decrypts the exact Z_i, so this evaluation-only baseline has no output privacy.",
         "",
         f"Environment: {e['cpu']}, {e['logical_cpus']} logical CPUs, governor `{e['scaling_governor']}`, "
         f"{e['platform']}, Python {e['python']}, phe {e['phe']}, gmpy2 {e['gmpy2']} ({e['gmp']}), "
         f"phe uses gmpy2: {e['phe_uses_gmpy2']}, OMP_NUM_THREADS={e['OMP_NUM_THREADS']}, "
         f"process threads {e['process_threads_at_end']}, load average start {e['loadavg_start']} / end "
         f"{e['loadavg_end']}, started {e['started']}, wall clock {e['wall_clock_s']} s.", "",
         f"Parameters: modulus {p['modulus_bits']} bit, L = {p['L']}, tau = {', '.join(p['taus'])} (illustrative), "
         f"query weights {p['query_weights']}, record weights {p['v_min']}–{p['v_max']}, w_max = {p['w_max']}, "
         f"seed {p['seed']} (vectors only; cryptographic randomness is not seeded).", "",
         "## Key generation, encryption, decryption (ms)", "",
         "| operation | median | range (min – max) | n |", "|---|---|---|---|",
         f"| KeyGen | {f(r['keygen_ms'])} |",
         f"| encrypt one bit | {f(r['encrypt_single_bit_ms'])} |"]
    for L, s in r["encrypt_query_ms"].items():
        o.append(f"| encrypt query, L = {L} (L ciphertexts) | {f(s)} |")
    for L, s in r["encrypt_norm_ms"].items():
        o.append(f"| encrypt \\|q\\|, L = {L} run | {f(s)} |")
    o += [f"| decrypt one Z_i (CRT + signed mapping) | {f(r['decrypt_ms'])} |", "",
          "## Per-record evaluation at the RS (ms; median, range in brackets)", "",
          "| L | tau | \\|x_i\\| | homomorphic part | re-randomisation (r^n) | total | n |",
          "|---|---|---|---|---|---|---|"]
    g = lambda s: f"{s['median']:.3f} ({s['min']:.3f} – {s['max']:.3f})"
    for row in r["per_record_eval"]:
        o.append(f"| {row['L']} | {row['tau']} | {row['x_weight']} | {g(row['homomorphic_ms'])} | "
                 f"{g(row['rerandomise_ms'])} | {g(row['total_ms'])} | {row['total_ms']['n']} |")
    o += ["", "## Sizes", "",
          f"Ciphertext: **{r['sizes']['ciphertext_bytes']} B**; public modulus {r['sizes']['public_modulus_bytes']} B. "
          f"{r['sizes']['note']}.", "",
          "| L | query ciphertexts (L + 1) | query bytes | query MiB | response per record (B) |",
          "|---|---|---|---|---|"]
    for L, s in r["sizes"]["per_L"].items():
        o.append(f"| {L} | {s['ciphertexts']} | {s['query_bytes']} | {s['query_bytes'] / 2**20:.3f} | "
                 f"{s['response_bytes_per_record']} |")
    o += ["", "## Correctness (decrypted vs plaintext set-operation oracle)", "",
          "| L | tau | pairs | mismatch Z | mismatch bit | bit 1 | bit 0 | Z = 0 | Z range |",
          "|---|---|---|---|---|---|---|---|---|"]
    for c in r["correctness"]:
        o.append(f"| {c['L']} | {c['tau']} | {c['pairs']} | {c['mismatch_z']} | {c['mismatch_bit']} | {c['bit1']} | "
                 f"{c['bit0']} | {c['z_zero']} | [{c['z_min']}, {c['z_max']}] |")
    o += ["", "## Automatic checks (all feed the exit code)", ""]
    o += [f"- {k}: {'PASS' if v else 'FAIL'}" for k, v in r["checks"].items()]
    o += ["", "## Not covered by this baseline", ""]
    o += [f"- {t}" for t in r["not_covered"]]
    if "relabelled_from" in r:
        src = r["relabelled_from"]
        o += ["", f"Text-only version of `{src['file']}` (sha256 `{src['sha256'][:16]}…`): {src['note']}."]
    o += ["", f"Exit code of the measurement run: {r['exit_code']}", ""]
    return "\n".join(o)


if __name__ == "__main__":
    sys.exit(main())
