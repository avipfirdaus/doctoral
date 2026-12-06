#!/usr/bin/env python3
"""
wp4b_paillier_final_v2.py (v2 of wp4b_paillier_final.py; REV28 m3 hard error for the attack control, m6 notation;
the v1 run data were NOT produced by this file; per-query N x mean / machine disclosure: wp4b_paillier_report_v2.py)

wp4b_paillier_final.py — WP4b-A: clinician-key Paillier baseline for C1 on the SAME data, pairs and tau as WP4 v4 (BFV).

PROTOCOL-STEP LOWER BOUND (not an implementation-time lower bound): Python + phe 1.5.0 / gmpy2, no CRT encryption in the
main tables, no packing, no native code. It evaluates [[Z_i]] only; a 1-bit release would need an interactive comparison
(Salem et al., PoPETs 2019, doi:10.2478/popets-2019-0004), which is NOT implemented or measured: the clinician decrypts
the exact Z_i (no output privacy). There is no check that q_j in {0,1} (no zero-knowledge proof, no BFV-style binary check).

Brief: research_management/task_specs/WP4b_A_paillier_final.md (2026-12-06; @avip: "mulai WP4b-A"; |q| summed by the RS;
r^N offline vs online timed apart). Data: REAL 1000G chr22 background (WP1b) + SYNTHETIC ClinVar spike-in (PLA2G6, M = 4,
m = 2, p = 1.0, seed 0) from data/processed/wp4a_spikein_SYNTHETIC_2026-12-06/ (read only; SHA-256 checked before/after).

Roles and steps (Paillier 3072-bit, g = 1 + N, phe key generation):
  Clinician (key holder): encrypts q per locus, C_j = (1 + N)^{q_j} * r_j^N mod N^2, j = 0..L-1 (L ciphertexts, no norm).
        r_j^N is the OFFLINE part (pk-only, data independent); (1 + N q_j) * r_j^N is the ONLINE part.
  RS (holds x_i in plaintext), once per query: [[|q|]] = prod_j C_j (L - 1 mults); gcd([[|q|]], N) = 1  <=>  gcd(C_j, N) = 1
        for every j (one gcd); [[|q|]]^{-1} mod N^2 and [[|q|]]^{-a} (per tau).
  RS per record (pair): [[c_i]] = prod_{j in supp(x_i)} C_j; [[Z_i]] = [[c_i]]^{a+b} * [[|q|]]^{-a} * (1 + N*(-a|x_i| mod N));
        mandatory re-randomisation [[Z_i]] * r_i^N (r_i <- SystemRandom [1, N)), r_i^N precomputed OFFLINE (timed apart),
        the ONLINE part is one multiplication mod N^2.
  Clinician: decrypts Z_i (phe CRT raw_decrypt + signed mapping into [-(N-1)/2, +(N-1)/2], N odd); bit = 1(Z_i >= 0).
Validity assumptions recorded (REV16b §2b, REV18 m5): gcd(N, phi(N)) = 1 (checked with the secret key at key generation;
  in deployment an assumption on a valid public key) and gcd(C_j, N) = 1 (checked by the RS once per query, see above).

Correctness: Z and bit for every test pair and every tau of WP4 v4 (union over t of the v4 tau list per tier x L) equal the
plaintext set-operation reference (Fraction) AND the BFV v4 raw_pairs rows (Z_decrypted, bit_bfv) for every t; every BFV v4
row must be matched exactly once (full run). Guard 2 is not relevant for Paillier (plaintext space Z_N, |Z| << N/2);
the Z range is recorded, and SYNTHETIC edge vectors |q| = |x_i| = 500 are evaluated at the tau that wrap in BFV.
Controls (SYNTHETIC): phe raw_encrypt equivalence of the offline/online split; re-randomisation keeps the plaintext and
changes the ciphertext; dropping one shared position changes Z; without re-randomisation a clinician choosing r_j = p_j
(j-th prime) recovers supp(x_i) from one reply (REV16b), with re-randomisation it does not.

Timing (OMP_NUM_THREADS=1, perf_counter, warm-up samples kept raw with warmup = 1): every sample streamed to gzip CSV.
Machine conditions (governor, swap, loadavg, MemAvailable) recorded automatically per configuration.

Run (repo root; full benchmark only after the coordinator's "CPU kosong, jalankan benchmark"):
  OMP_NUM_THREADS=1 ~/.venvs/doctoral-paillier/bin/python -I experiments/scripts/wp4b_paillier_final.py \
      --data-label SYNTHETIC_spikein_REAL_bg --tiers JPT EAS ALL
Smoke subset (correctness on a few queries/pairs, writes to a smoke_subset/ folder):
  ... --smoke --tiers JPT --max-queries 2 --max-pairs-per-query 15
"""
import argparse
import ast
import csv
import datetime
import gzip
import hashlib
import json
import math
import os
import platform
import random
import resource
import statistics
import sys
import time
from collections import defaultdict
from fractions import Fraction
from importlib.metadata import version
from pathlib import Path

import gmpy2
import phe.util
from phe import paillier

REPO = Path(__file__).resolve().parents[2]
VERSION = "v2"
DATA_LABELS = ("SYNTHETIC_spikein_REAL_bg",)
WP4A_DIR = "data/processed/wp4a_spikein_SYNTHETIC_2026-12-06"
WP1B_DIR = "data/processed/wp1b_carrier_REAL_2026-12-01"
BFV_V4_JSON = ("experiments/results/wp4_bfv_singlekey_REAL_bg_SYNTHETIC_spikein_2026-12-06/"
               "wp4_bfv_singlekey_SYNTHETIC_spikein_REAL_bg_v4_2026-12-06.json")
PRIMARY_T = 1032193        # BFV primary tau for timing is taken from the v4 config at this t
EDGE_TAUS = [(516, 1547), (1, 1033), (517, 1549), (1, 1034), (32, 97), (1, 66), (33, 100), (1, 67), (33, 98)]
SCOPE = ("Clinician-key Paillier evaluation of [[Z_i]] (WP4b-A) = protocol-step lower bound, not an implementation-time "
         "lower bound (phe/gmpy2 in Python, no CRT encryption, no packing). A 1-bit release needs an interactive "
         "comparison (Salem et al., PoPETs 2019, doi:10.2478/popets-2019-0004), not implemented or measured.")
NOT_COVERED = [
    "1-bit release (interactive comparison): not implemented; the clinician decrypts the exact Z_i of every record",
    "malicious clinician: q_j in {0,1} and |q| range are NOT checked (needs O(L) zero-knowledge proofs); no query budget",
    "CRT encryption by the key holder, packing / Damgard-Jurik, native code, multi-core: not used in the main tables",
    "network transfer and protocol framing: sizes are raw fixed-width ciphertext bytes only",
]

# ============================================================================ raw-data sink
RAW_COLS = {
    "timing": ["tier", "L", "operation", "a", "b", "query_row", "record_row", "pair_index", "x_weight", "rep", "warmup", "ms"],
    "pairs": ["tier", "L", "a", "b", "is_primary_tau", "pair_index", "query_row", "record_row", "is_positive_SYNTHETIC",
              "inter_plain", "q_weight", "x_weight", "union_plain", "Z_plain", "Z_paillier", "bit_paillier", "bit_plain_Z",
              "bit_plain_fraction", "bfv_v4_rows", "bfv_v4_t", "bfv_v4_Z_decrypted", "bfv_v4_bit", "Z_match_plain",
              "Z_match_bfv", "bit_match_bfv", "rerandomised"],
    "synthetic": ["tier", "L", "test", "case", "a", "b", "rep", "q_weight", "x_weight", "inter", "Z_plain", "Z_paillier",
                  "bit_paillier", "bit_plain_fraction", "ok", "detail"],
}


class RawSink:
    def __init__(self, od, stem):
        self.paths, self.fh, self.w, self.rows, self.ctx = {}, {}, {}, {}, {}
        for k, cols in RAW_COLS.items():
            self.paths[k] = od / f"{stem}_raw_{k}.csv.gz"
            self.fh[k] = gzip.open(self.paths[k], "wt", newline="", compresslevel=6)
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


def traw(op, ms_val, **kv):
    raw("timing", operation=op, ms=round(ms_val, 6), **kv)


# ============================================================================ machine state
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
    return None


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
    out["cpu_governor"] = read_first("/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor")
    out["cpu_cur_khz"] = read_first("/sys/devices/system/cpu/cpu0/cpufreq/scaling_cur_freq")
    return out


def proc_status():
    out = {}
    try:
        for line in open("/proc/self/status"):
            if line.startswith(("VmHWM", "VmRSS", "Threads")):
                k, v = line.split(":", 1)
                out[k + ("" if k == "Threads" else "_kib")] = int(v.split()[0])
    except OSError:
        pass
    return out


def reset_peak_rss():
    try:
        with open("/proc/self/clear_refs", "w") as fh:
            fh.write("5")
        return True
    except OSError:
        return False


def environment():
    env = {"started": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
           "cpu": read_first("/proc/cpuinfo", "model name"), "logical_cpus": os.cpu_count(),
           "os": platform.platform(), "python": platform.python_version(), "phe": version("phe"),
           "gmpy2": gmpy2.version(), "gmp": gmpy2.mp_version(), "phe_uses_gmpy2": bool(phe.util.HAVE_GMP),
           "OMP_NUM_THREADS": os.environ.get("OMP_NUM_THREADS"), "venv": sys.prefix,
           "hostname_hash": hashlib.sha256(platform.node().encode()).hexdigest()[:12],
           "cpu_max_khz": read_first("/sys/devices/system/cpu/cpu0/cpufreq/cpuinfo_max_freq"),
           "machine_at_start": meminfo()}
    try:
        env["sched_affinity_cpus"] = len(os.sched_getaffinity(0))
    except AttributeError:
        env["sched_affinity_cpus"] = None
    return env


# ============================================================================ inputs (read only)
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


def load_npy_supports(path, L):
    """Minimal .npy reader (no numpy in the Paillier venv): uint8, C order, shape (rows, L), values in {0,1}.
    Returns one sorted support list per row."""
    with open(path, "rb") as fh:
        if fh.read(6) != b"\x93NUMPY":
            raise ValueError(f"{path}: not an .npy file")
        major, _minor = fh.read(2)
        hlen = int.from_bytes(fh.read(2 if major == 1 else 4), "little")
        hdr = ast.literal_eval(fh.read(hlen).decode("latin1"))
        if hdr["descr"] != "|u1" or hdr["fortran_order"] or len(hdr["shape"]) != 2 or hdr["shape"][1] != L:
            raise ValueError(f"{path}: unexpected header {hdr}")
        n_rows = hdr["shape"][0]
        data = fh.read()
    if len(data) != n_rows * L:
        raise ValueError(f"{path}: data length {len(data)} != {n_rows} x {L}")
    supps = []
    for i in range(n_rows):
        row = data[i * L:(i + 1) * L]
        ones = row.count(1)
        if ones + row.count(0) != L:
            raise ValueError(f"{path}: row {i} is not binary")
        s, j = [], row.find(1)
        while j != -1:
            s.append(j)
            j = row.find(1, j + 1)
        supps.append(s)
    return supps


def input_hashes(manifest, tiers, Ls):
    out = {}
    for tier in tiers:
        for L in Ls:
            f = manifest["files"][f"{tier}_L{L}"]
            for k in ("npy", "rows_tsv", "reserved_cols_tsv", "pairs_test_tsv"):
                out[f[k]] = sha256(REPO / f[k])
    out[BFV_V4_JSON] = sha256(REPO / BFV_V4_JSON)
    return out


def load_config(manifest, tier, L, w_max):
    tag = f"{tier}_L{L}"
    f = manifest["files"][tag]
    for k in ("npy", "rows_tsv", "reserved_cols_tsv", "pairs_test_tsv"):
        if sha256(REPO / f[k]) != f[k + "_sha256"]:
            raise RuntimeError(f"{tag}: sha256 mismatch for {f[k]}")
    if f["L"] != L:
        raise ValueError(f"{tag}: manifest L {f['L']} != {L}")
    supps = load_npy_supports(REPO / f["npy"], L)
    rows = read_tsv(REPO / f["rows_tsv"])
    if len(rows) != len(supps) or any(int(r["matrix_row"]) != i or int(r["weight"]) != len(supps[i])
                                      for i, r in enumerate(rows)):
        raise RuntimeError(f"{tag}: rows TSV inconsistent with the matrix")
    for i, s in enumerate(supps):                       # Guard 1 on every indexed record (rejected, never mutated)
        if not 1 <= len(s) <= w_max:
            raise ValueError(f"{tag}: Guard 1 violated by row {i} (|x_i| = {len(s)})")
    pairs = []
    for p in read_tsv(REPO / f["pairs_test_tsv"]):
        pairs.append((int(p["query_row"]), int(p["record_row"]), int(p["is_positive"]), int(p["inter"]), int(p["wq"]),
                      int(p["wd"])))
    if len(set((p[0], p[1]) for p in pairs)) != len(pairs):
        raise RuntimeError(f"{tag}: duplicate (query, record) pair")
    tsv_bad = 0
    for qi, ri, _, inter, wq, wd in pairs:
        tsv_bad += (len(set(supps[qi]) & set(supps[ri])), len(supps[qi]), len(supps[ri])) != (inter, wq, wd)
    return {"tag": tag, "tier": tier, "L": L, "supps": supps, "rows": rows, "pairs": pairs, "tsv_mismatch": tsv_bad,
            "n_rows": len(supps)}


def bfv_reference(bfv_js, tiers, Ls):
    """tau list per tier x L (union over t, roles annotated '@t'), primary tau (v4 primary at t = PRIMARY_T), v4 medians,
    and the v4 raw_pairs rows keyed by (tier, L, a, b, pair_index) -> [(t, Z_decrypted, bit_bfv, query_row, record_row)]."""
    taus, primary, v4cfg = {}, {}, {}
    for c in bfv_js["configs"]:
        key = (c["tier"], c["L"])
        if c["tier"] not in tiers or c["L"] not in Ls:
            continue
        lst = taus.setdefault(key, [])
        for tt in c["taus"]:
            ab = tuple(map(int, tt["tau"].split("/")))
            ent = next((e for e in lst if e["ab"] == ab), None)
            roles = [f"{r} @t={c['t']}" for r in tt["roles"]]
            if ent is None:
                lst.append({"ab": ab, "roles": roles, "t_values": [c["t"]]})
            else:
                ent["roles"] += roles
                ent["t_values"].append(c["t"])
        if c["t"] == PRIMARY_T:
            primary[key] = tuple(map(int, c["primary_tau_for_timing"].split("/")))
        v4cfg[(c["tier"], c["L"], c["t"])] = c
    rows = defaultdict(list)
    path = REPO / bfv_js["raw_files"]["pairs"]["path"]
    if sha256(path) != bfv_js["raw_files"]["pairs"]["sha256"]:
        raise RuntimeError("BFV v4 raw_pairs sha256 differs from its JSON")
    with gzip.open(path, "rt") as fh:
        for r in csv.DictReader(fh):
            if r["tier"] in tiers and int(r["L"]) in Ls:
                rows[(r["tier"], int(r["L"]), int(r["a"]), int(r["b"]), int(r["pair_index"]))].append(
                    (int(r["t"]), int(r["Z_decrypted"]), int(r["bit_bfv"]), int(r["query_row"]), int(r["record_row"])))
    return taus, primary, v4cfg, rows


# ============================================================================ Paillier helpers (raw integers, gmpy2)
def ms(t0):
    return (time.perf_counter() - t0) * 1e3


def signed(m, n):
    return m - n if m > (n - 1) // 2 else m


class Key:
    def __init__(self, pk, sk):
        self.pk, self.sk = pk, sk
        self.N = gmpy2.mpz(pk.n)
        self.N2 = gmpy2.mpz(pk.nsquare)
        self.width = (int(self.N2).bit_length() + 7) // 8      # fixed-width ciphertext bytes

    def rand_r(self):
        return gmpy2.mpz(self.pk.get_random_lt_n())            # SystemRandom, [1, N)

    def rN(self, r):
        return gmpy2.powmod(r, self.N, self.N2)

    def combine(self, m, obf):                                 # (1 + N m) * r^N mod N^2, m in {0,1}
        return (obf * (1 + self.N * m)) % self.N2

    def decrypt_signed(self, ct):
        return signed(self.sk.raw_decrypt(int(ct)), int(self.N))


def keygen(bits):
    t0 = time.perf_counter()
    pk, sk = paillier.generate_paillier_keypair(n_length=bits)
    t = ms(t0)
    if pk.n.bit_length() != bits:
        raise RuntimeError("unexpected modulus size")
    p, q = sk.p, sk.q
    valid = {"gcd_N_phiN_eq_1": math.gcd(pk.n, (p - 1) * (q - 1)) == 1, "p_q_equal_bitlength": p.bit_length() == q.bit_length(),
             "g_eq_N_plus_1": pk.g == pk.n + 1}
    return Key(pk, sk), t, valid


def encrypt_query(key, supp_q, L):
    """Clinician: OFFLINE r_j^N for j = 0..L-1, then ONLINE (1 + N q_j) r_j^N. Returns (cts, t_off, t_on)."""
    t0 = time.perf_counter()
    obf = [key.rN(key.rand_r()) for _ in range(L)]
    t_off = ms(t0)
    qset = set(supp_q)
    t0 = time.perf_counter()
    cts = [key.combine(1 if j in qset else 0, obf[j]) for j in range(L)]
    t_on = ms(t0)
    return cts, t_off, t_on


def rs_per_query(key, cts):
    """RS: [[|q|]] = prod C_j; gcd check; inverse. Returns (ct_norm, inv_norm, gcd_ok, t_sum, t_gcd, t_inv)."""
    N2 = key.N2
    t0 = time.perf_counter()
    acc = cts[0]
    for c in cts[1:]:
        acc = (acc * c) % N2
    t_sum = ms(t0)
    t0 = time.perf_counter()
    gcd_ok = gmpy2.gcd(acc, key.N) == 1                        # p | prod C_j  <=>  p | some C_j
    t_gcd = ms(t0)
    t0 = time.perf_counter()
    inv = gmpy2.invert(acc, N2) if gcd_ok else None
    t_inv = ms(t0)
    return acc, inv, bool(gcd_ok), t_sum, t_gcd, t_inv


def inner(key, cts, supp_x):
    N2 = key.N2
    it = iter(supp_x)
    acc = cts[next(it)]
    for j in it:
        acc = (acc * cts[j]) % N2
    return acc


def affine(key, ct_c, inv_norm_pow_a, a, b, wx):
    """[[Z]] = [[c]]^{a+b} * [[|q|]]^{-a} * (1 + N * (-a|x| mod N)) mod N^2 (no re-randomisation)."""
    N, N2 = key.N, key.N2
    const = 1 + N * ((-a * wx) % N)
    return (gmpy2.powmod(ct_c, a + b, N2) * inv_norm_pow_a % N2) * const % N2


def plain_ref(sq, sx, a, b):
    inter = len(sq & sx)
    union = len(sq | sx)
    z = (a + b) * inter - a * (len(sq) + len(sx))
    bf = int(Fraction(inter, union) >= Fraction(a, b))
    if bf != int(z >= 0):
        raise RuntimeError("division-free identity violated (impossible under Guard 1)")
    return inter, union, z, bf


def stats(vs):
    if not vs:
        return {"n": 0}
    s = sorted(vs)
    n = len(s)
    p95 = _pct(s, 95)
    return {"n": n, "median": round(statistics.median(s), 4), "p95": round(p95, 4), "mean": round(statistics.fmean(s), 4),
            "std": round(statistics.stdev(s), 4) if n > 1 else 0.0, "min": round(s[0], 4), "max": round(s[-1], 4)}


def _pct(s, q):
    """Linear interpolation percentile (same definition as numpy.percentile default)."""
    k = (len(s) - 1) * q / 100.0
    lo, hi = math.floor(k), math.ceil(k)
    return s[lo] + (s[hi] - s[lo]) * (k - lo)


# ============================================================================ SYNTHETIC controls
def first_primes(k):
    out, c = [], 2
    while len(out) < k:
        if all(c % p for p in out if p * p <= c):
            out.append(c)
        c += 1
    return out


def attack_tau(phi, k_max=10000):
    """REV28 m3: tau = 1/(k-1) for the smallest odd prime k >= 5 with gcd(k, phi(N)) = 1 (the (a+b)-th root needs it).
    Raises instead of skipping the REV16b attack control (v1 skipped it silently if 4 fixed candidates all divided phi)."""
    for k in first_primes(1300)[2:]:
        if k > k_max:
            break
        if math.gcd(k, phi) == 1:
            return 1, k - 1
    raise RuntimeError("no tau with gcd(a+b, phi(N)) = 1 found for the REV16b attack control")


def controls(key, rng, args):
    """SYNTHETIC controls; every result also streamed to raw_synthetic. Returns dict of checks + details."""
    res = {}
    N, N2 = key.N, key.N2
    # (1) offline/online split == phe raw_encrypt with the same r
    eq = True
    for m in (0, 1) * 10:
        r = key.rand_r()
        mine = key.combine(m, key.rN(r))
        eq &= int(mine) == key.pk.raw_encrypt(m, r_value=int(r)) and key.sk.raw_decrypt(int(mine)) == m
    res["split_encrypt_equals_phe_raw_encrypt"] = eq
    raw("synthetic", test="control", case="split_encrypt_equals_phe_raw_encrypt", ok=int(eq))
    # small SYNTHETIC instance
    Ls = 200
    sq = sorted(rng.sample(range(Ls), 30))
    others = [j for j in range(Ls) if j not in set(sq)]
    sx = sorted(rng.sample(sq, 8) + rng.sample(others, 12))
    cts, _, _ = encrypt_query(key, sq, Ls)
    ct_n, inv, gok, *_ = rs_per_query(key, cts)
    a, b = 1, 4
    _, _, z_ref, _ = plain_ref(set(sq), set(sx), a, b)
    zc = affine(key, inner(key, cts, sx), gmpy2.powmod(inv, a, N2), a, b, len(sx))
    z1 = key.decrypt_signed(zc)
    rr = (zc * key.rN(key.rand_r())) % N2
    ok = z1 == z_ref and key.decrypt_signed(rr) == z_ref and rr != zc and gok
    res["rerandomise_keeps_plaintext_changes_ciphertext"] = bool(ok)
    raw("synthetic", test="control", case="rerandomise_keeps_plaintext", a=a, b=b, q_weight=len(sq), x_weight=len(sx),
        inter=8, Z_plain=z_ref, Z_paillier=z1, ok=int(ok))
    shared = next(j for j in sx if j in set(sq))
    sx2 = [j for j in sx if j != shared]
    z_drop = key.decrypt_signed(affine(key, inner(key, cts, sx2), gmpy2.powmod(inv, a, N2), a, b, len(sx)))
    res["dropped_shared_position_changes_Z"] = z_drop != z_ref
    raw("synthetic", test="control", case="dropped_shared_position", a=a, b=b, Z_plain=z_ref, Z_paillier=z_drop,
        ok=int(z_drop != z_ref))
    # (2) REV16b structured-randomness attack: clinician sets r_j = p_j (j-th prime); RS sums [[|q|]] itself
    primes = first_primes(Ls)
    phi = (key.sk.p - 1) * (key.sk.q - 1)
    ab = attack_tau(phi)                                       # REV28 m3: never skipped silently (raises instead)
    a, b = ab
    qset = set(sq)
    cts_s = [key.combine(1 if j in qset else 0, key.rN(gmpy2.mpz(primes[j]))) for j in range(Ls)]
    _, inv_s, _, *_ = rs_per_query(key, cts_s)
    P_all = gmpy2.mpz(1)
    for p in primes:
        P_all = P_all * p % N
    e = gmpy2.invert(N, phi)                                # R^N -> R
    root = gmpy2.invert(a + b, phi)                         # (a+b)-th root mod N

    def recover(ct, z):
        RN = ct * gmpy2.invert(1 + N * (z % N), N2) % N2    # = R^N mod N^2
        R = gmpy2.powmod(RN % N, e, N)                       # R mod N
        Y = R * gmpy2.powmod(P_all, a, N) % N                # = prod_{j in x} p_j^{a+b} mod N
        X = gmpy2.powmod(Y, root, N)                         # = prod_{j in x} p_j mod N (if no wrap)
        found = [j for j, p in enumerate(primes) if X % p == 0]
        rem = X
        for j in found:
            rem //= primes[j]
        return found, int(rem)

    zc = affine(key, inner(key, cts_s, sx), gmpy2.powmod(inv_s, a, N2), a, b, len(sx))
    z_plain = plain_ref(set(sq), set(sx), a, b)[2]
    z_no = key.decrypt_signed(zc)
    found_no, rem_no = recover(zc, z_no)
    zc_rr = zc * key.rN(key.rand_r()) % N2
    z_rr = key.decrypt_signed(zc_rr)
    found_rr, rem_rr = recover(zc_rr, z_rr)
    no_rr_leaks = found_no == sx and rem_no == 1
    rr_closes = found_rr != sx or rem_rr != 1
    res["attack_without_rerandomisation_recovers_supp_x"] = no_rr_leaks
    res["attack_with_rerandomisation_fails"] = rr_closes
    res["attack_demo"] = {"L": Ls, "q_weight": len(sq), "x_weight": len(sx), "tau": f"{a}/{b}",
                          "Z_plain": z_plain, "Z_without_rr": z_no, "Z_with_rr": z_rr,
                          "recovered_without_rr": f"{len(found_no)}/{len(sx)} (exact: {no_rr_leaks})",
                          "recovered_with_rr_exact": not rr_closes}
    raw("synthetic", test="attack_REV16b_r_j_eq_p_j", case="without_rerandomisation", a=a, b=b, q_weight=len(sq),
        x_weight=len(sx), Z_plain=z_plain, Z_paillier=z_no, ok=int(no_rr_leaks),
        detail=f"recovered {len(found_no)}/{len(sx)} exact={no_rr_leaks}")
    raw("synthetic", test="attack_REV16b_r_j_eq_p_j", case="with_rerandomisation", a=a, b=b, q_weight=len(sq),
        x_weight=len(sx), Z_plain=z_plain, Z_paillier=z_rr, ok=int(rr_closes),
        detail=f"exact recovery={not rr_closes}")
    # (3) Guard 2 not relevant: SYNTHETIC |q| = |x_i| = 500 at the tau that wrap or bound BFV (L_edge = 1000 loci)
    Le = 1000
    qv = list(range(500))
    pairs = {"disjoint_500_500": list(range(500, 1000)), "identical_500": list(range(500))}
    cts, _, _ = encrypt_query(key, qv, Le)
    _, inv, _, *_ = rs_per_query(key, cts)
    edge_ok, edge = True, []
    for (a, b) in EDGE_TAUS:
        for name, sx in pairs.items():
            _, _, z_ref, bf = plain_ref(set(qv), set(sx), a, b)
            zc = affine(key, inner(key, cts, sx), gmpy2.powmod(inv, a, N2), a, b, len(sx))
            z = key.decrypt_signed(zc * key.rN(key.rand_r()) % N2)
            good = z == z_ref and int(z >= 0) == bf
            edge_ok &= good
            edge.append({"tau": f"{a}/{b}", "pair": name, "Z_plain": z_ref, "Z_paillier": z, "exact": good})
            raw("synthetic", test="edge_guard2_irrelevant_L1000", case=name, a=a, b=b, q_weight=500, x_weight=500,
                inter=len(set(qv) & set(sx)), Z_plain=z_ref, Z_paillier=z, bit_paillier=int(z >= 0), bit_plain_fraction=bf,
                ok=int(good))
    res["edge_vectors_exact_at_bfv_wrapping_taus"] = edge_ok
    res["edge_details"] = edge
    return res


# ============================================================================ optional micro-benchmark (not in main tables)
def crt_rN_microbench(key, reps):
    """Key holder only: r^N mod N^2 via CRT over p^2 and q^2. Reported apart; NOT used in the main tables."""
    p, q = gmpy2.mpz(key.sk.p), gmpy2.mpz(key.sk.q)
    p2, q2 = p * p, q * q
    ep, eq_ = key.N % (p * (p - 1)), key.N % (q * (q - 1))
    p2inv = gmpy2.invert(p2, q2)
    std, crt, ok = [], [], True
    for k in range(reps + 3):
        r = key.rand_r()
        t0 = time.perf_counter(); a = key.rN(r); t_std = ms(t0)
        t0 = time.perf_counter()
        xp, xq = gmpy2.powmod(r, ep, p2), gmpy2.powmod(r, eq_, q2)
        c = xp + p2 * ((xq - xp) * p2inv % q2)
        t_crt = ms(t0)
        ok &= c == a
        w = int(k < 3)
        traw("micro_rN_standard_ms", t_std, rep=k, warmup=w)
        traw("micro_rN_crt_key_holder_ms", t_crt, rep=k, warmup=w)
        if not w:
            std.append(t_std); crt.append(t_crt)
    return {"standard_rN_ms": stats(std), "crt_rN_key_holder_ms": stats(crt), "crt_equals_standard": bool(ok),
            "note": "key holder only (needs p, q); not used in the main tables"}


# ============================================================================ one configuration
def run_config(D, key, taus, primary, bfv_rows, args):
    L, tier = D["L"], D["tier"]
    supps = D["supps"]
    N2 = key.N2
    all_ab = [t["ab"] for t in taus]
    if primary not in all_ab:
        raise RuntimeError(f"{D['tag']}: primary tau {primary} not in the tau list")
    T = defaultdict(list)
    by_q = defaultdict(list)
    for pidx, p in enumerate(D["pairs"]):
        by_q[p[0]].append((pidx,) + p)
    qrows = sorted(by_q)
    if args.max_queries:
        qrows = qrows[:args.max_queries]
    agg = {f"{a}/{b}": {"pairs": 0, "mismatch_Z_plain": 0, "mismatch_bit_fraction": 0, "mismatch_Z_bfv": 0,
                        "mismatch_bit_bfv": 0, "bfv_rows_matched": 0, "pairs_without_bfv_row": 0, "Zmin": None,
                        "Zmax": None, "Z_eq_0": 0, "paillier": {"TP": 0, "FP": 0, "FN": 0, "TN": 0}}
           for (a, b) in all_ab}
    gcd_all = True
    sizes = {"ciphertext_bytes": key.width, "public_key_N_bytes": (int(key.N).bit_length() + 7) // 8,
             "query_ciphertexts": L, "query_bytes": L * key.width, "response_bytes_per_record": key.width,
             "rs_storage_per_record": "x_i in plaintext at the RS (no ciphertext)"}

    # ---- warm-up of every timed path on the first query (kept raw, warmup = 1)
    q0 = qrows[0]
    wl = min(L, args.warmup_query_cts)
    _, t_off, t_on = encrypt_query(key, [j for j in supps[q0] if j < wl], wl)
    traw("warmup_query_encrypt_partial_offline_ms", t_off, query_row=q0, rep=wl, warmup=1)
    traw("warmup_query_encrypt_partial_online_ms", t_on, query_row=q0, rep=wl, warmup=1)

    for qn, qi in enumerate(qrows):
        sq_list = supps[qi]
        if not 1 <= len(sq_list) <= args.w_max:
            raise ValueError(f"Guard 1: |q| = {len(sq_list)}")
        sq = set(sq_list)
        kvq = dict(query_row=qi)
        cts, t_off, t_on = encrypt_query(key, sq_list, L)
        T["clin_query_encrypt_offline_rN_ms"].append(t_off)
        T["clin_query_encrypt_online_ms"].append(t_on)
        T["clin_query_encrypt_total_ms"].append(t_off + t_on)
        traw("clin_query_encrypt_offline_rN_ms", t_off, **kvq)
        traw("clin_query_encrypt_online_ms", t_on, **kvq)
        traw("clin_query_encrypt_total_ms", t_off + t_on, **kvq)
        if qn == 0:      # warm-up of the RS per-query path (raw only)
            for w in range(args.warmup):
                _, _, _, t1, t2, t3 = rs_per_query(key, cts)
                traw("rs_norm_sum_ms", t1, rep=w, warmup=1, **kvq)
                traw("rs_gcd_check_ms", t2, rep=w, warmup=1, **kvq)
                traw("rs_norm_invert_ms", t3, rep=w, warmup=1, **kvq)
        ct_n, inv, gok, t_sum, t_gcd, t_inv = rs_per_query(key, cts)
        gcd_all &= gok
        if not gok:
            raise RuntimeError("gcd(C_j, N) != 1 for some j: invalid query ciphertext")
        if key.decrypt_signed(ct_n) != len(sq_list):               # TEST ONLY (untimed): RS-summed norm is |q|
            raise RuntimeError("RS-summed [[|q|]] does not decrypt to |q|")
        for nm, v in (("rs_norm_sum_ms", t_sum), ("rs_gcd_check_ms", t_gcd), ("rs_norm_invert_ms", t_inv)):
            T[nm].append(v)
            traw(nm, v, **kvq)
        inv_pow = {}
        for (a, b) in all_ab:
            t0 = time.perf_counter()
            inv_pow[(a, b)] = gmpy2.powmod(inv, a, N2)
            tp = ms(t0)
            if (a, b) == primary:
                T["rs_norm_pow_a_primary_ms"].append(tp)
                traw("rs_norm_pow_a_primary_ms", tp, a=a, b=b, **kvq)
            else:
                traw("rs_norm_pow_a_other_tau_ms", tp, a=a, b=b, **kvq)
        tot = t_sum + t_gcd + t_inv + T["rs_norm_pow_a_primary_ms"][-1]
        T["rs_per_query_total_primary_ms"].append(tot)
        traw("rs_per_query_total_primary_ms", tot, a=primary[0], b=primary[1], **kvq)

        recs = by_q[qi][:args.max_pairs_per_query] if args.max_pairs_per_query else by_q[qi]
        a0, b0 = primary
        if qn == 0:      # warm-up of the per-pair path (raw only)
            for w in range(args.warmup):
                pidx, _, ri, *_ = recs[0]
                kvw = dict(a=a0, b=b0, query_row=qi, record_row=ri, pair_index=pidx, rep=w, warmup=1,
                           x_weight=len(supps[ri]))
                t0 = time.perf_counter(); c = inner(key, cts, supps[ri]); t_ip = ms(t0)
                t0 = time.perf_counter(); z = affine(key, c, inv_pow[primary], a0, b0, len(supps[ri])); t_af = ms(t0)
                t0 = time.perf_counter(); o = key.rN(key.rand_r()); t_ro = ms(t0)
                t0 = time.perf_counter(); z = z * o % N2; t_rn = ms(t0)
                t0 = time.perf_counter(); key.decrypt_signed(z); t_d = ms(t0)
                for nm, v in (("rs_inner_product_ms", t_ip), ("rs_affine_Z_primary_ms", t_af),
                              ("rs_rerand_offline_rN_ms", t_ro), ("rs_rerand_online_mul_ms", t_rn),
                              ("clin_decrypt_Z_ms", t_d)):
                    traw(nm, v, **kvw)
        for (pidx, _qi, ri, is_pos, inter_tsv, wq_tsv, wd_tsv) in recs:
            sx_list = supps[ri]
            sx = set(sx_list)
            wx = len(sx_list)
            kvp = dict(a=a0, b=b0, query_row=qi, record_row=ri, pair_index=pidx, x_weight=wx, rep=0, warmup=0)
            t0 = time.perf_counter(); ct_c = inner(key, cts, sx_list); t_ip = ms(t0)
            t0 = time.perf_counter(); zc = affine(key, ct_c, inv_pow[primary], a0, b0, wx); t_af = ms(t0)
            t0 = time.perf_counter(); obf = key.rN(key.rand_r()); t_ro = ms(t0)         # OFFLINE (pk only)
            t0 = time.perf_counter(); zr = zc * obf % N2; t_rn = ms(t0)                  # ONLINE re-randomisation
            t0 = time.perf_counter(); z_primary = key.decrypt_signed(zr); t_d = ms(t0)   # clinician
            for nm, v in (("rs_inner_product_ms", t_ip), ("rs_affine_Z_primary_ms", t_af),
                          ("rs_eval_per_pair_ms", t_ip + t_af), ("rs_rerand_offline_rN_ms", t_ro),
                          ("rs_rerand_online_mul_ms", t_rn), ("rs_online_per_pair_ms", t_ip + t_af + t_rn),
                          ("clin_decrypt_Z_ms", t_d)):
                T[nm].append(v)
                traw(nm, v, **kvp)
            if zr == zc:
                raise RuntimeError("re-randomisation did not change the ciphertext")
            for (a, b) in all_ab:
                inter, union, z_ref, bf = plain_ref(sq, sx, a, b)
                if (inter, len(sq), wx) != (inter_tsv, wq_tsv, wd_tsv):
                    raise RuntimeError(f"pair {pidx}: TSV reference differs from the vectors")
                if (a, b) == primary:
                    z = z_primary
                    rer = 1
                else:      # other tau: affine (+ decrypt) timed raw only; no re-randomisation needed for exactness
                    t0 = time.perf_counter(); zc_o = affine(key, ct_c, inv_pow[(a, b)], a, b, wx); t_ao = ms(t0)
                    t0 = time.perf_counter(); z = key.decrypt_signed(zc_o); t_do = ms(t0)
                    kvo = dict(kvp, a=a, b=b)
                    traw("rs_affine_Z_other_tau_ms", t_ao, **kvo)
                    traw("clin_decrypt_Z_other_tau_ms", t_do, **kvo)
                    rer = 0
                bit = int(z >= 0)
                brows = bfv_rows.get((tier, L, a, b, pidx), [])
                bad_bfv_z = sum(r[1] != z for r in brows)
                bad_bfv_b = sum(r[2] != bit for r in brows)
                if any((r[3], r[4]) != (qi, ri) for r in brows):
                    raise RuntimeError(f"pair {pidx}: BFV v4 row has a different (query, record)")
                g = agg[f"{a}/{b}"]
                g["pairs"] += 1
                g["mismatch_Z_plain"] += int(z != z_ref)
                g["mismatch_bit_fraction"] += int(bit != bf)
                g["mismatch_Z_bfv"] += bad_bfv_z
                g["mismatch_bit_bfv"] += bad_bfv_b
                g["bfv_rows_matched"] += len(brows)
                g["pairs_without_bfv_row"] += int(not brows)
                g["Z_eq_0"] += int(z_ref == 0)
                g["Zmin"] = z_ref if g["Zmin"] is None else min(g["Zmin"], z_ref)
                g["Zmax"] = z_ref if g["Zmax"] is None else max(g["Zmax"], z_ref)
                g["paillier"][("TP" if bit else "FN") if is_pos else ("FP" if bit else "TN")] += 1
                raw("pairs", a=a, b=b, is_primary_tau=int((a, b) == primary), pair_index=pidx, query_row=qi, record_row=ri,
                    is_positive_SYNTHETIC=is_pos, inter_plain=inter, q_weight=len(sq), x_weight=wx, union_plain=union,
                    Z_plain=z_ref, Z_paillier=z, bit_paillier=bit, bit_plain_Z=int(z_ref >= 0), bit_plain_fraction=bf,
                    bfv_v4_rows=len(brows), bfv_v4_t=";".join(str(r[0]) for r in brows),
                    bfv_v4_Z_decrypted=";".join(str(r[1]) for r in brows), bfv_v4_bit=";".join(str(r[2]) for r in brows),
                    Z_match_plain=int(z == z_ref), Z_match_bfv=int(bad_bfv_z == 0 and bool(brows)),
                    bit_match_bfv=int(bad_bfv_b == 0 and bool(brows)), rerandomised=rer)
        print(f"   {D['tag']} query {qn + 1}/{len(qrows)} (row {qi}, |q| = {len(sq_list)}): encrypt {L} ct "
              f"{(t_off + t_on) / 1000:.1f} s (offline {t_off / 1000:.1f} s), {len(recs)} pairs, "
              f"load {os.getloadavg()[0]:.2f}", flush=True)
    return {"tag": D["tag"], "tier": tier, "L": L, "primary_tau_for_timing": f"{primary[0]}/{primary[1]}",
            "taus": [{"tau": f"{a}/{b}", "roles": t["roles"], "bfv_t_values": t["t_values"]}
                     for t in taus for (a, b) in [t["ab"]]],
            "n_queries": len(qrows), "pairs_total_in_tsv": len(D["pairs"]),
            "pairs_evaluated": agg[f"{primary[0]}/{primary[1]}"]["pairs"], "gcd_Cj_N_all_1": gcd_all,
            "tsv_reference_mismatch": D["tsv_mismatch"], "exactness": agg, "sizes": sizes,
            "timing_ms": {k: stats(v) for k, v in T.items()}}


def per_query_formula(cfg, v4cfg, N):
    """Online/offline per query from the medians, for the same N as the BFV v4 formula."""
    tm = cfg["timing_ms"]
    med = lambda k: tm[k]["median"]
    L = cfg["L"]
    online_rs = med("rs_per_query_total_primary_ms") + N * med("rs_online_per_pair_ms")
    out = {"N": N,
           "clinician_query_encrypt_online_ms": round(med("clin_query_encrypt_online_ms"), 1),
           "rs_online_ms": round(online_rs, 1),
           "online_ms_excluding_Z_decrypt": round(med("clin_query_encrypt_online_ms") + online_rs, 1),
           "plus_clinician_Z_decrypt_ms": round(N * med("clin_decrypt_Z_ms"), 1),
           "offline_clinician_rN_ms": round(med("clin_query_encrypt_offline_rN_ms"), 1),
           "offline_rs_rN_ms": round(N * med("rs_rerand_offline_rN_ms"), 1)}
    out["no_precomputation_total_excluding_Z_decrypt_ms"] = round(
        out["online_ms_excluding_Z_decrypt"] + out["offline_clinician_rN_ms"] + out["offline_rs_rN_ms"], 1)
    bfv = {}
    for t, c in sorted(v4cfg.items()):
        if c is None:
            continue
        for v in c["online_per_query_from_medians"].values():
            if v["N"] == N:
                bfv[str(t)] = {"online_ms_excluding_Z_decrypt": v["online_ms_excluding_Z_decrypt"],
                               "plus_key_holder_Z_decrypt_ms": v["plus_key_holder_Z_decrypt_ms"]}
    out["bfv_v4"] = bfv
    out["formula"] = (f"online = clin_encrypt_online(L={L}) + RS[norm sum + gcd + invert + pow a] + N x (inner product + "
                      "affine + rerand online mul); offline = clin L x r^N + RS N x r^N; + N x clinician decrypt")
    return out


# ============================================================================ report
def render_md(js):
    e, p = js["environment"], []
    m0 = e["machine_at_start"]
    w = p.append
    w(f"# WP4b-A — Paillier baseline (clinician key) — {js['data_label']} ({js['version']}, {js['date']})\n")
    w("**PROTOCOL-STEP LOWER BOUND.** " + js["scope"] + "\n")
    w("**Label:** REAL 1000G chr22 background (WP1b, unchanged) + SYNTHETIC ClinVar spike-in (PLA2G6, M = 4, m = 2, p = 1.0, "
      "seed 0) + SYNTHETIC control/edge vectors. Every test query is a SYNTHETIC spike-in case on the REAL background. "
      "Same pairs and τ as WP4 v4 (BFV). Controlled benchmark, not clinical data." +
      (" **SMOKE SUBSET — not for any table.**" if js["args"]["smoke"] else "") + "\n")
    w(f"Script `{js['script']}` (sha256 `{js['script_sha256']}`). {e['cpu']}, {e['logical_cpus']} logical CPUs, "
      f"OMP_NUM_THREADS={e['OMP_NUM_THREADS']}, {e['os']}, Python {e['python']}, phe {e['phe']}, gmpy2 {e['gmpy2']} "
      f"({e['gmp']}), phe uses gmpy2: {e['phe_uses_gmpy2']}. Wall {js['wall_s']} s. Arguments: `{json.dumps(js['args'])}`.\n")
    w(f"Inputs (+ BFV v4 JSON) SHA-256 identical before/after: **{js['inputs_unchanged']}**.\n")
    w("## 1. Key and validity assumptions\n")
    w(f"Modulus {js['key_bits']} bit (≈128-bit security); ciphertext {js['configs'][0]['sizes']['ciphertext_bytes']} B. "
      f"Key generation (phe, {js['keygen_ms']['n']} reps after 1 warm-up): median {js['keygen_ms']['median']} ms, "
      f"p95 {js['keygen_ms']['p95']} ms. Key validity per configuration key: "
      + "; ".join(f"{c['tag']}: {c['key_validity']}" for c in js["configs"]) + ". "
      "gcd(N, φ(N)) = 1 is checked with the secret key (in deployment: assumption of a valid public key); "
      "gcd(C_j, N) = 1 for all j is checked by the RS with ONE gcd on [[|q|]] = ∏ C_j per query: "
      + ", ".join(f"{c['tag']} {c['gcd_Cj_N_all_1']}" for c in js["configs"]) + ".\n")
    w("## 2. Correctness (Paillier vs plaintext Fraction and vs BFV v4 raw_pairs, same pairs and τ)\n")
    w("| tier | L | τ | BFV t | pairs | mismatch Z (plain) | mismatch bit (Fraction) | BFV rows matched | mismatch Z (BFV) | "
      "mismatch bit (BFV) | Z range | Paillier TP/FP/FN/TN |")
    w("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        for t in c["taus"]:
            g = c["exactness"][t["tau"]]
            pc = g["paillier"]
            w(f"| {c['tier']} | {c['L']} | {t['tau']} | {','.join(map(str, t['bfv_t_values']))} | {g['pairs']} | "
              f"{g['mismatch_Z_plain']} | {g['mismatch_bit_fraction']} | {g['bfv_rows_matched']} | {g['mismatch_Z_bfv']} | "
              f"{g['mismatch_bit_bfv']} | [{g['Zmin']}, {g['Zmax']}] | {pc['TP']}/{pc['FP']}/{pc['FN']}/{pc['TN']} |")
    w(f"\nTotal pair × τ evaluations: {js['totals']['pair_tau_evaluations']}; BFV v4 rows matched "
      f"{js['totals']['bfv_rows_matched']} of {js['totals']['bfv_rows_in_scope']} in scope; Z/bit mismatches vs plain "
      f"{js['totals']['mismatch_plain']}, vs BFV {js['totals']['mismatch_bfv']}. Guard 2 is not relevant for Paillier "
      f"(plaintext space Z_N, |Z| ≤ {js['totals']['max_abs_Z']} ≪ N/2).\n")
    w("## 3. SYNTHETIC controls\n")
    cr = js["controls"]
    for k, v in cr.items():
        if k not in ("edge_details", "attack_demo"):
            w(f"- {k}: {'PASS' if v else 'FAIL'}")
    w(f"- REV16b attack demo (r_j = p_j, SYNTHETIC L = 200): {json.dumps(cr.get('attack_demo'))}")
    w("- Edge vectors |q| = |x_i| = 500 (L = 1000, SYNTHETIC), τ that bound or wrap in BFV: " +
      "; ".join(f"{d['tau']} {d['pair']} Z={d['Z_paillier']} ({'exact' if d['exact'] else 'WRONG'})" for d in cr["edge_details"]) + "\n")
    w("## 4. Latency (ms; median / p95 / mean ± std (n); warm-up excluded, kept raw)\n")
    keys = ["clin_query_encrypt_total_ms", "clin_query_encrypt_offline_rN_ms", "clin_query_encrypt_online_ms",
            "rs_norm_sum_ms", "rs_gcd_check_ms", "rs_norm_invert_ms", "rs_norm_pow_a_primary_ms",
            "rs_inner_product_ms", "rs_affine_Z_primary_ms", "rs_eval_per_pair_ms", "rs_rerand_offline_rN_ms",
            "rs_rerand_online_mul_ms", "rs_online_per_pair_ms", "clin_decrypt_Z_ms"]
    w("| tier | L | " + " | ".join(keys) + " |")
    w("|---|---|" + "---|" * len(keys))
    f = lambda s: f"{s['median']} / {s['p95']} / {s['mean']} ± {s['std']} ({s['n']})" if s.get("n") else "–"
    for c in js["configs"]:
        w(f"| {c['tier']} | {c['L']} | " + " | ".join(f(c["timing_ms"].get(k, {})) for k in keys) + " |")
    mb = js.get("micro_crt")
    if mb:
        w(f"\nOptional micro-benchmark (key holder only, NOT in the main tables): r^N standard {mb['standard_rN_ms']['median']} ms "
          f"vs CRT {mb['crt_rN_key_holder_ms']['median']} ms (n = {mb['crt_rN_key_holder_ms']['n']}; equal: {mb['crt_equals_standard']}).\n")
    w("## 5. Paillier vs BFV v4 (per pair and per query, medians; BFV from the v4 JSON, primary τ at t = 1032193)\n")
    w("| tier | L | Paillier RS eval/pair | + rerand online | rerand offline r^N | clin decrypt Z | BFV server_eval_per_pair (t=1032193) | BFV decrypt Z |")
    w("|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        tm, b = c["timing_ms"], c.get("bfv_v4_timing_t1032193", {})
        w(f"| {c['tier']} | {c['L']} | {tm['rs_eval_per_pair_ms']['median']} (p95 {tm['rs_eval_per_pair_ms']['p95']}) | "
          f"{tm['rs_online_per_pair_ms']['median']} (p95 {tm['rs_online_per_pair_ms']['p95']}) | "
          f"{tm['rs_rerand_offline_rN_ms']['median']} | {tm['clin_decrypt_Z_ms']['median']} | "
          f"{b.get('server_eval_per_pair_ms', {}).get('median', '–')} (p95 {b.get('server_eval_per_pair_ms', {}).get('p95', '–')}) | "
          f"{b.get('decrypt_Z_test_only_ms', {}).get('median', '–')} |")
    w("\nPer query (same N as the BFV v4 formula). Paillier online = clinician online encryption + RS per-query steps + "
      "N × (inner product + affine + online re-randomisation); offline = clinician L × r^N + RS N × r^N. BFV online = "
      "query encryption + |q| recompute + k = 3 binary checks + key-holder policy decryption + N × server_eval_per_pair "
      "(v4; BFV has no offline r^N component; its DB encryption is offline and not counted).\n")
    w("| tier | L | N | Paillier online (ms) | + N × decrypt (ms) | offline clin + RS (ms) | no precomputation total (ms) | "
      "BFV online t=1032193 (ms) | + N × decrypt (ms) | BFV online t=65537 (ms) |")
    w("|---|---|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        for v in c["per_query"].values():
            b1, b2 = v["bfv_v4"].get("1032193", {}), v["bfv_v4"].get("65537", {})
            w(f"| {c['tier']} | {c['L']} | {v['N']} | {v['online_ms_excluding_Z_decrypt']} | {v['plus_clinician_Z_decrypt_ms']} | "
              f"{v['offline_clinician_rN_ms']} + {v['offline_rs_rN_ms']} | {v['no_precomputation_total_excluding_Z_decrypt_ms']} | "
              f"{b1.get('online_ms_excluding_Z_decrypt', '–')} | {b1.get('plus_key_holder_Z_decrypt_ms', '–')} | "
              f"{b2.get('online_ms_excluding_Z_decrypt', '–')} |")
    w("\n## 6. Sizes\n")
    w("| tier | L | query (L ciphertexts) | response per record | RS storage per record | BFV query ct | BFV Z ct | BFV per patient |")
    w("|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        s, b = c["sizes"], c.get("bfv_v4_sizes", {})
        kib = lambda x: f"{x / 1024:.1f} KiB" if isinstance(x, (int, float)) else "–"
        w(f"| {c['tier']} | {c['L']} | {kib(s['query_bytes'])} ({s['query_ciphertexts']} × {s['ciphertext_bytes']} B) | "
          f"{s['response_bytes_per_record']} B | plaintext x_i | {kib(b.get('ct_query_vector_bytes'))} | "
          f"{kib(b.get('ct_Z_bytes'))} | {kib(b.get('ct_per_patient_bytes'))} |")
    w("\nPaillier sizes are raw fixed-width integers (no framing); BFV sizes are OpenFHE binary serialisation (v4).\n")
    w("## 7. Who sees what (no new claim; BFV vs additive HE was compared before: EdalatNejad et al., PoPETs 2023, "
      "doi:10.56553/popets-2023-0091, Fig. 8; Titus et al. 2018 [PERLU VERIFIKASI])\n")
    w("| party | Paillier WP4b-A (this run) | BFV C1 single key (WP4 v4) |")
    w("|---|---|---|")
    w("| clinician | holds the key; sees Z_i of EVERY record exactly (score, bounds on c_i and |x_i|, |x_i| mod (a+b); "
      "alleles via 2-query differentials); q_j ∈ {0,1} not enforced | sends [[q]]; sees only what the key holder releases |")
    w("| RS / cloud | holds x_i in plaintext; sees only ciphertexts of q (IND-CPA), learns nothing of q under semi-honest "
      "behaviour; must re-randomise every reply (else supp(x_i) leaks, §3) | cloud sees only ciphertexts |")
    w("| key holder ≠ clinician | n/a (clinician is the key holder) | hospital key holder decrypts |q|, γ and Z_i → learns "
      "c_i for all i and much of q (CLAUDE.md §7 2026-12-01); closed only in J1 |")
    w("| query validity | none (needs O(L) ZK proofs) | k = 3 random binary checks + |q| range (Q30) |")
    w("| output | exact Z_i (Mode B only; 1 bit would need an interactive comparison) | key holder releases the bit |\n")
    w("## 8. Resources and machine state (recorded automatically)\n")
    w(f"Machine at start: governor `{m0.get('cpu_governor')}`, cur {m0.get('cpu_cur_khz')} kHz (max {e.get('cpu_max_khz')}), "
      f"RAM {m0.get('MemTotal_kib', 0) / 1048576:.1f} GiB total, MemAvailable {m0.get('MemAvailable_kib', 0) / 1048576:.1f} GiB, "
      f"swap {m0.get('SwapFree_kib', 0) / 1048576:.2f} of {m0.get('SwapTotal_kib', 0) / 1048576:.1f} GiB free, loadavg "
      f"{m0.get('loadavg_1_5_15')}.\n")
    w("| tier | L | wall (s) | CPU (s) | peak RSS (MiB) | loadavg1 start→end | MemAvailable start→end (GiB) | swap free start→end (GiB) | governor |")
    w("|---|---|---|---|---|---|---|---|---|")
    for c in js["configs"]:
        r = c["resources"]; s0, s1 = r["start"], r["end"]
        w(f"| {c['tier']} | {c['L']} | {r['wall_s']} | {r['process_cpu_s']} | {(r.get('peak_rss_kib') or 0) / 1024:.0f} | "
          f"{s0.get('loadavg_1_5_15', ['?'])[0]}→{s1.get('loadavg_1_5_15', ['?'])[0]} | "
          f"{s0.get('MemAvailable_kib', 0) / 1048576:.1f}→{s1.get('MemAvailable_kib', 0) / 1048576:.1f} | "
          f"{s0.get('SwapFree_kib', 0) / 1048576:.2f}→{s1.get('SwapFree_kib', 0) / 1048576:.2f} | {s0.get('cpu_governor')} |")
    w("\nRaw data (gzip CSV, streamed during the run):\n")
    for k, v in js["raw_files"].items():
        w(f"- `{v['path']}`: {v['data_rows']} rows, sha256 `{v['sha256']}`")
    w("\n## 9. Not covered (written, not claimed closed)\n")
    for t in js["not_covered"]:
        w(f"- {t}")
    w("\n## 10. Automatic checks (all feed the exit code)\n")
    for k, v in js["overall_checks"].items():
        w(f"- {k}: {'SKIPPED (smoke subset)' if v is None else ('PASS' if v else 'FAIL')}")
    w(f"\nExit code: {js['exit_code']}\n")
    return "\n".join(p)


def write_csvs(js, od, stem):
    with open(od / f"{stem}_timing.csv", "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["tier", "L", "operation", "n", "median", "p95", "mean", "std", "min", "max"])
        for c in js["configs"]:
            for k, s in c["timing_ms"].items():
                wr.writerow([c["tier"], c["L"], k] + [s.get(x) for x in ("n", "median", "p95", "mean", "std", "min", "max")])
    with open(od / f"{stem}_exactness.csv", "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["tier", "L", "tau", "bfv_t_values", "pairs", "mismatch_Z_plain", "mismatch_bit_fraction",
                     "bfv_rows_matched", "mismatch_Z_bfv", "mismatch_bit_bfv", "Z_min", "Z_max", "TP", "FP", "FN", "TN"])
        for c in js["configs"]:
            for t in c["taus"]:
                g = c["exactness"][t["tau"]]
                wr.writerow([c["tier"], c["L"], t["tau"], ";".join(map(str, t["bfv_t_values"])), g["pairs"],
                             g["mismatch_Z_plain"], g["mismatch_bit_fraction"], g["bfv_rows_matched"], g["mismatch_Z_bfv"],
                             g["mismatch_bit_bfv"], g["Zmin"], g["Zmax"]] + [g["paillier"][k] for k in ("TP", "FP", "FN", "TN")])
    with open(od / f"{stem}_resources.csv", "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["tier", "L", "wall_s", "process_cpu_s", "peak_rss_kib", "loadavg1_start", "loadavg1_end",
                     "MemAvailable_kib_start", "MemAvailable_kib_end", "SwapFree_kib_start", "SwapFree_kib_end", "governor"])
        for c in js["configs"]:
            r = c["resources"]
            wr.writerow([c["tier"], c["L"], r["wall_s"], r["process_cpu_s"], r.get("peak_rss_kib"),
                         r["start"].get("loadavg_1_5_15", ["?"])[0], r["end"].get("loadavg_1_5_15", ["?"])[0],
                         r["start"].get("MemAvailable_kib"), r["end"].get("MemAvailable_kib"),
                         r["start"].get("SwapFree_kib"), r["end"].get("SwapFree_kib"), r["start"].get("cpu_governor")])


# ============================================================================ main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data-label", required=True, choices=DATA_LABELS)
    ap.add_argument("--manifest", default=f"{WP4A_DIR}/manifest_SYNTHETIC.json")
    ap.add_argument("--tiers", nargs="+", default=["JPT", "EAS", "ALL"], choices=["JPT", "EAS", "ALL"])
    ap.add_argument("--L", type=int, nargs="+", default=[4096, 8192])
    ap.add_argument("--key-bits", type=int, default=3072)
    ap.add_argument("--w-max", type=int, default=500)
    ap.add_argument("--keygen-reps", type=int, default=5)
    ap.add_argument("--warmup", type=int, default=3)
    ap.add_argument("--warmup-query-cts", type=int, default=256, help="ciphertexts encrypted as warm-up of the query path")
    ap.add_argument("--micro-reps", type=int, default=200, help="optional CRT r^N micro-benchmark (0 = off)")
    ap.add_argument("--max-queries", type=int, default=0, help="smoke only: queries per tier x L (0 = all)")
    ap.add_argument("--max-pairs-per-query", type=int, default=0, help="smoke only (0 = all)")
    ap.add_argument("--smoke", action="store_true", help="subset run; output into <out>/smoke_subset/, labelled SMOKE")
    ap.add_argument("--seed", type=int, default=20261206, help="seeds only the SYNTHETIC control vectors")
    ap.add_argument("--out-dir", default=None)
    args = ap.parse_args()
    today = datetime.date.today().isoformat()

    if os.environ.get("OMP_NUM_THREADS") != "1":
        raise SystemExit("set OMP_NUM_THREADS=1")
    if not phe.util.HAVE_GMP:
        raise SystemExit("phe is not using gmpy2")
    if (args.max_queries or args.max_pairs_per_query) and not args.smoke:
        raise SystemExit("--max-queries / --max-pairs-per-query are only allowed with --smoke")
    manifest = json.loads((REPO / args.manifest).read_text())
    if manifest["label"] != args.data_label:
        raise ValueError(f"--data-label {args.data_label} != manifest label {manifest['label']}")
    bfv_js = json.loads((REPO / BFV_V4_JSON).read_text())
    if bfv_js["exit_code"] != 0:
        raise RuntimeError("BFV v4 run did not pass its own checks")

    od = Path(args.out_dir) if args.out_dir else REPO / f"experiments/results/wp4b_paillier_REAL_bg_SYNTHETIC_spikein_{today}"
    if args.smoke:
        od = od / "smoke_subset"
    part = "" if sorted(args.tiers) == ["ALL", "EAS", "JPT"] and sorted(args.L) == [4096, 8192] else \
        "_" + "-".join(args.tiers) + "_L" + "-".join(map(str, args.L))      # a split run never collides with another part
    stem = f"wp4b_paillier_{args.data_label}{'_SMOKE' if args.smoke else ''}{part}_{VERSION}_{today}"
    od.mkdir(parents=True, exist_ok=True)
    if (od / f"{stem}.json").exists():
        raise SystemExit(f"{stem}.json exists; results are never overwritten (bump the version)")

    t_all, cpu_all = time.perf_counter(), time.process_time()
    env = environment()
    before = input_hashes(manifest, args.tiers, args.L)
    print(f"WP4b-A Paillier | phe {env['phe']} | gmpy2 {env['gmpy2']} | OMP={env['OMP_NUM_THREADS']} | governor "
          f"{env['machine_at_start']['cpu_governor']} | load {env['machine_at_start'].get('loadavg_1_5_15')} | "
          f"swap free {env['machine_at_start'].get('SwapFree_kib')} KiB | MemAvailable "
          f"{env['machine_at_start'].get('MemAvailable_kib')} KiB", flush=True)
    data = {(tier, L): load_config(manifest, tier, L, args.w_max) for tier in args.tiers for L in args.L}
    taus, primary, v4cfg, bfv_rows = bfv_reference(bfv_js, args.tiers, args.L)
    print(f"inputs loaded; BFV v4 rows in scope: {sum(len(v) for v in bfv_rows.values())}", flush=True)

    global RAW
    RAW = RawSink(od, stem)
    script = Path(__file__).resolve()
    rng = random.Random(args.seed)
    # ---- key generation timing (1 warm-up + reps)
    kg = []
    for rep in range(args.keygen_reps + 1):
        _, t, _ = keygen(args.key_bits)
        traw("keygen_ms", t, rep=rep, warmup=int(rep == 0))
        if rep:
            kg.append(t)
    ctl_key, _, ctl_valid = keygen(args.key_bits)
    ctl = controls(ctl_key, rng, args)
    micro = crt_rN_microbench(ctl_key, args.micro_reps) if args.micro_reps else None
    print(f"controls: { {k: v for k, v in ctl.items() if k not in ('edge_details',)} }", flush=True)

    js = {"task": "WP4b-A", "data_label": args.data_label, "date": today, "version": VERSION,
          "brief": "research_management/task_specs/WP4b_A_paillier_final.md", "script": os.path.relpath(script, REPO),
          "script_sha256": sha256(script), "args": vars(args), "environment": env, "scope": SCOPE,
          "not_covered": NOT_COVERED, "key_bits": args.key_bits, "keygen_ms": {**stats(kg), "samples": kg},
          "manifest": args.manifest, "manifest_sha256": sha256(REPO / args.manifest),
          "bfv_v4_json": BFV_V4_JSON, "bfv_v4_raw_pairs": bfv_js["raw_files"]["pairs"]["path"],
          "controls_key_validity": ctl_valid, "controls": ctl, "micro_crt": micro, "configs": []}
    for tier in args.tiers:
        for L in args.L:
            D = data[(tier, L)]
            RAW.ctx = {"tier": tier, "L": L}
            start = {**meminfo(), "peak_reset": reset_peak_rss(), **proc_status()}
            t0, c0 = time.perf_counter(), time.process_time()
            key, t_kg, valid = keygen(args.key_bits)
            traw("keygen_config_key_ms", t_kg)
            print(f"{tier} L={L}: {len(D['pairs'])} pairs, taus {[t['ab'] for t in taus[(tier, L)]]}, primary "
                  f"{primary[(tier, L)]}", flush=True)
            cfg = run_config(D, key, taus[(tier, L)], primary[(tier, L)], bfv_rows, args)
            cfg["key_validity"] = valid
            cfg["resources"] = {"wall_s": round(time.perf_counter() - t0, 1),
                                "process_cpu_s": round(time.process_time() - c0, 1), "start": start,
                                "end": {**meminfo(), **proc_status()}, "peak_rss_kib": proc_status().get("VmHWM_kib")}
            c_v4 = {t: v4cfg.get((tier, L, t)) for t in (1032193, 65537)}
            cfg["per_query"] = {nm: per_query_formula(cfg, c_v4, v["N"])
                                for nm, v in c_v4[PRIMARY_T]["online_per_query_from_medians"].items()}
            cfg["bfv_v4_timing_t1032193"] = {k: c_v4[PRIMARY_T]["timing_ms"][k]
                                             for k in ("server_eval_per_pair_ms", "decrypt_Z_test_only_ms", "query_encrypt_ms")}
            cfg["bfv_v4_sizes"] = c_v4[PRIMARY_T]["sizes"]
            js["configs"].append(cfg)
            tm = cfg["timing_ms"]
            print(f"{tier} L={L}: pairs {cfg['pairs_evaluated']}/{cfg['pairs_total_in_tsv']} | mismatch plain/BFV " +
                  ",".join(f"{k}:{g['mismatch_Z_plain']}/{g['mismatch_Z_bfv']}" for k, g in cfg["exactness"].items()) +
                  f" | q_enc {tm['clin_query_encrypt_total_ms']['median'] / 1000:.1f} s, eval/pair "
                  f"{tm['rs_eval_per_pair_ms']['median']} ms, rerand off/on {tm['rs_rerand_offline_rN_ms']['median']}/"
                  f"{tm['rs_rerand_online_mul_ms']['median']} ms, decrypt {tm['clin_decrypt_Z_ms']['median']} ms | "
                  f"wall {cfg['resources']['wall_s']} s", flush=True)
    RAW.close()
    js["wall_s"] = round(time.perf_counter() - t_all, 1)
    js["process_cpu_s"] = round(time.process_time() - cpu_all, 1)
    ru = resource.getrusage(resource.RUSAGE_SELF)
    js["process_end"] = {**proc_status(), "ru_maxrss_kib": ru.ru_maxrss, "ru_majflt": ru.ru_majflt,
                         "ru_nivcsw": ru.ru_nivcsw, "machine": meminfo()}
    js["raw_files"] = {k: {"path": os.path.relpath(p_, REPO) if str(p_).startswith(str(REPO)) else str(p_),
                           "data_rows": RAW.rows[k], "bytes_gz": p_.stat().st_size, "sha256": sha256(p_),
                           "columns": RAW_COLS[k]} for k, p_ in RAW.paths.items()}
    after = input_hashes(manifest, args.tiers, args.L)
    js["inputs_sha256_before"], js["inputs_sha256_after"] = before, after
    js["inputs_unchanged"] = before == after
    ex = [g for c in js["configs"] for g in c["exactness"].values()]
    scope_rows = sum(len(v) for k, v in bfv_rows.items())
    js["totals"] = {"pair_tau_evaluations": sum(g["pairs"] for g in ex),
                    "bfv_rows_matched": sum(g["bfv_rows_matched"] for g in ex), "bfv_rows_in_scope": scope_rows,
                    "mismatch_plain": sum(g["mismatch_Z_plain"] + g["mismatch_bit_fraction"] for g in ex),
                    "mismatch_bfv": sum(g["mismatch_Z_bfv"] + g["mismatch_bit_bfv"] for g in ex),
                    "max_abs_Z": max(max(abs(g["Zmin"]), abs(g["Zmax"])) for g in ex)}
    full = not args.smoke
    checks = {
        "inputs_unchanged": js["inputs_unchanged"],
        "zero_mismatch_vs_plaintext_all_taus": js["totals"]["mismatch_plain"] == 0,
        "zero_mismatch_vs_bfv_v4_all_taus": js["totals"]["mismatch_bfv"] == 0,
        "every_evaluated_pair_has_bfv_rows": all(g["pairs_without_bfv_row"] == 0 for g in ex),
        # None = not applicable to a smoke subset (rendered SKIPPED; does not fail the exit code)
        "every_bfv_v4_row_matched_exactly_once": (js["totals"]["bfv_rows_matched"] == scope_rows) if full else None,
        "all_pairs_evaluated": all(c["pairs_evaluated"] == c["pairs_total_in_tsv"] for c in js["configs"]) if full else None,
        "tsv_reference_consistent": all(c["tsv_reference_mismatch"] == 0 for c in js["configs"]),
        "gcd_Cj_N_all_1": all(c["gcd_Cj_N_all_1"] for c in js["configs"]),
        "key_validity_gcd_N_phiN": all(c["key_validity"]["gcd_N_phiN_eq_1"] for c in js["configs"]) and ctl_valid["gcd_N_phiN_eq_1"],
        "raw_pairs_rows_equal_pair_tau_evaluations": RAW.rows["pairs"] == js["totals"]["pair_tau_evaluations"],
        "raw_timing_one_eval_sample_per_pair": all(c["timing_ms"]["rs_eval_per_pair_ms"]["n"] == c["pairs_evaluated"]
                                                  for c in js["configs"]),
        "micro_crt_equals_standard": (micro is None) or micro["crt_equals_standard"],
    }
    for k, v in ctl.items():
        if isinstance(v, bool):
            checks["control_" + k] = v
    js["overall_checks"] = checks
    js["exit_code"] = 0 if all(v for v in checks.values() if v is not None) else 1
    (od / f"{stem}.json").write_text(json.dumps(js, indent=1, default=str))
    (od / f"{stem}.md").write_text(render_md(js))
    write_csvs(js, od, stem)
    for k, v in checks.items():
        print(f"   {'SKIPPED (smoke subset)' if v is None else ('PASS' if v else 'FAIL')}  {k}")
    print(f"wrote {os.path.relpath(od / (stem + '.json'), REPO)} (+ .md, _timing.csv, _exactness.csv, _resources.csv, "
          f"_raw_*.csv.gz); wall {js['wall_s']} s; exit code {js['exit_code']}", flush=True)
    return js["exit_code"]


if __name__ == "__main__":
    sys.exit(main())
