"""Cek batas Fano untuk rilis 1-bit per kueri pada vektor jarang (MAF rendah).

A = 1-(K+1)/H : bentuk di roadmap SLR; butuh asumsi |X_eff| = 2^H (typical set), jadi heuristik.
B = (H-K-1)/L : Fano ketat dengan alfabet penuh {0,1}^L (rigorous, tetapi lemah).
H dihitung dengan SNP independen (tanpa LD); LD hanya menurunkan H.
"""
import math


def H2(p):
    return -p * math.log2(p) - (1 - p) * math.log2(1 - p)


print("Entropi biner per SNP: p=0.01 ->", round(H2(0.01), 4),
      "| p=1/208 (singleton di JPT, 208 haplotipe) ->", round(H2(1 / 208), 4),
      "| p=0.001 ->", round(H2(0.001), 4))
print()
print(f"{'p':>8} {'L':>7} {'H(bit)':>8} {'K':>5} {'A':>7} {'B':>7}")
for p in [0.01, 1 / 208, 0.001]:
    for L in [4096, 8192, 100000]:
        H = L * H2(p)
        for K in [5, 20, 50, 500]:
            A = max(0.0, 1 - (K + 1) / H)
            B = max(0.0, (H - K - 1) / L)
            print(f"{p:8.4f} {L:7d} {H:8.1f} {K:5d} {A:7.1%} {B:7.1%}")
print()
print("Klaim roadmap: L=100000, h=0.25, K=500 ->", f"{1 - 501 / 25000:.1%}",
      "(h=0.25 bit/SNP setara p~0.0415, bukan MAF<1%)")
