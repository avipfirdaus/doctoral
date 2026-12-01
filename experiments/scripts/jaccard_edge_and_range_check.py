"""Cek (1) kasus tepi ekuivalensi Jaccard vs Z>=0 secara brute-force, (2) rentang Z vs plain_modulus t."""
from fractions import Fraction
from itertools import product


def exact_bit(a, b, p, q):
    inter = sum(x & y for x, y in zip(a, b))
    union = sum(x | y for x, y in zip(a, b))
    if union == 0:
        return None  # J(empty, empty) tidak terdefinisi
    return int(Fraction(inter, union) >= Fraction(p, q))


def z_bit(a, b, p, q):
    ip = sum(x * y for x, y in zip(a, b))
    return int((p + q) * ip - p * (sum(a) + sum(b)) >= 0)


L = 6
vecs = list(product([0, 1], repeat=L))
for (p, q) in [(1, 2), (3, 4), (1, 3), (1, 1)]:
    bad = [(a, b) for a in vecs for b in vecs
           if exact_bit(a, b, p, q) is not None and exact_bit(a, b, p, q) != z_bit(a, b, p, q)]
    undefined = [(a, b) for a in vecs for b in vecs if exact_bit(a, b, p, q) is None]
    print(f"p/q={p}/{q}: pasangan salah (union>0) = {len(bad)} dari {len(vecs) ** 2}; "
          f"kasus union=0 (J tak terdefinisi) = {len(undefined)}, Z_bit pada kasus itu = {z_bit(*undefined[0], p, q)}")

print("\nRentang Z (worst case, vektor padat) vs separuh plain_modulus t:")
print(f"{'p/q':>5} {'L':>6} {'Zmin':>9} {'Zmax':>9} {'aman t=65537':>13} {'aman t=1032193':>15}")
# Zmin = -p*L (bukan -2pL): ip=0 -> support saling lepas -> |q|+|x| <= L. Dikonfirmasi brute-force.
# Gunakan p/q TERREDUKSI (5/10 = 1/2 skalanya 5x lebih besar jika tidak direduksi).
for (p, q) in [(1, 2), (3, 4), (4, 5), (5, 10), (9, 10)]:
    for L in [4096, 8192]:
        zmin = -p * L
        zmax = (q - p) * L
        ok = lambda t: (-(t // 2) <= zmin) and (zmax <= t // 2)
        print(f"{p}/{q:<3} {L:6d} {zmin:9d} {zmax:9d} {str(ok(65537)):>13} {str(ok(1032193)):>15}")
print("\nUntuk vektor langka (|q|,|x| <= 50): |Z| <= (p+q)*50 + 2*p*50; contoh p/q=9/10 ->", 19 * 50 + 2 * 9 * 50)
