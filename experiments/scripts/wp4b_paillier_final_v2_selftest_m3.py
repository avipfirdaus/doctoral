"""wp4b_paillier_final_v2_selftest_m3.py — REV28 m3 self-test of wp4b_paillier_final_v2.attack_tau() and controls()
(SYNTHETIC only; no benchmark). (a) phi divisible by 5, 7, 11, 13: the v1 candidate list finds nothing, v2 picks k = 17;
(b) phi divisible by every odd prime up to k_max: v2 raises; (c) a real 3072-bit key: controls() runs the REV16b attack.
Run: OMP_NUM_THREADS=1 nice -n 19 ~/.venvs/doctoral-paillier/bin/python -I experiments/scripts/wp4b_paillier_final_v2_selftest_m3.py
"""
import sys, random, math, importlib.util, time
from pathlib import Path
REPO = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('w2', REPO / 'experiments/scripts/wp4b_paillier_final_v2.py')
w2 = importlib.util.module_from_spec(spec); spec.loader.exec_module(w2)
# (a) phi divisible by 5, 7, 11, 13 (the v1 candidates' a+b) -> v1 would skip; v2 picks k = 17
phi = 2 * 5 * 7 * 11 * 13 * 1000003
print('phi div 5,7,11,13 ->', w2.attack_tau(phi))
v1_cands = ((1, 4), (2, 5), (1, 6), (2, 9), (1, 10), (4, 9))
print('v1 candidate list would give', next(((a, b) for a, b in v1_cands if math.gcd(a + b, phi) == 1), None))
# (b) phi divisible by every odd prime up to k_max -> hard error
P = 2
for p in w2.first_primes(1300)[1:]:
    P *= p
try:
    w2.attack_tau(P); print('NO ERROR (bad)')
except RuntimeError as e:
    print('raises RuntimeError:', e)
# (c) real 3072-bit key: controls() runs and the attack checks are present
w2.RAW = None
w2.raw = lambda *a, **k: None
key, _, _ = w2.keygen(3072)
t0 = time.time()
res = w2.controls(key, random.Random(1), None)
print('controls in %.0f s:' % (time.time() - t0), {k: v for k, v in res.items() if k not in ('edge_details',)})
