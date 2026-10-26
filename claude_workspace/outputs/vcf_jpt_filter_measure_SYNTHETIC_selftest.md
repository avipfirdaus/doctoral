# SELF-TEST pada VCF SINTETIS (bukan data 1000 Genomes) — hanya memvalidasi skrip

Sumber: `python vcf_jpt_filter_measure.py --make-synthetic ...` (30.000 situs, SFS ~1/k, 104 JPT + 20 non-JPT; 3% indel dan 2% multi-alelik disisipkan agar harus dilewati). Seed 42, 5 repeat, w_max 500.
Validasi: ukuran pool filter B (9236) cocok dengan penghitungan independen terpisah; indel/multi-alelik terbuang (biallelic SNP 28.459 dari 30.000).
**Angka di bawah TIDAK boleh dikutip sebagai hasil riset.** Jalankan pada VCF asli untuk angka sebenarnya.

| Filter | pool | L | panel | min | median | mean | max | empty (repeat0) | empty range | >w_max |
|---|---|---|---|---|---|---|---|---|---|---|
| A1_EAS_AF<0.01 | 8909 | 4096 | 4096 | 35 | 59.0 | 58.82 | 81 | 0 | 0-0 | 0 |
| A1_EAS_AF<0.01 | 8909 | 8192 | 8192 | 93 | 117.0 | 117.62 | 142 | 0 | 0-0 | 0 |
| A2_globalAF<0.01 | 9220 | 4096 | 4096 | 44 | 63.5 | 62.53 | 84 | 0 | 0-0 | 0 |
| A2_globalAF<0.01 | 9220 | 8192 | 8192 | 102 | 127.0 | 126.68 | 154 | 0 | 0-0 | 0 |
| B_inSample_MAF<0.01 | 9236 | 4096 | 4096 | 34 | 52.0 | 52.46 | 71 | 0 | 0-0 | 0 |
| B_inSample_MAF<0.01 | 9236 | 8192 | 8192 | 74 | 104.0 | 105.07 | 128 | 0 | 0-0 | 0 |
| C_inSample_MAF<=0.02 | 12913 | 4096 | 4096 | 56 | 75.5 | 75.77 | 100 | 0 | 0-0 | 0 |
| C_inSample_MAF<=0.02 | 12913 | 8192 | 8192 | 127 | 150.5 | 151.27 | 192 | 0 | 0-0 | 0 |

## Cara menjalankan pada data asli (Chr22 Phase 3)
```
python claude_workspace\scripts\vcf_jpt_filter_measure.py ^
  --vcf ALL.chr22.phase3_shapeit2_mvncall_integrated_v5a.20130502.genotypes.vcf.gz ^
  --panel integrated_call_samples_v3.20130502.ALL.panel --pop JPT ^
  --L 4096 8192 --seed 42 --repeats 5 --outdir claude_workspace\outputs
```
Catatan: VCF Chr22 ~1,1 juta rekaman x 2504 kolom; pembacaan Python murni memakan beberapa menit. Jika pool < L, baris ditandai SHORTFALL (semua varian dipakai, L efektif lebih kecil).
Keputusan desain: allele minor ditentukan per definisi (JPT untuk B/C; populasi acuan untuk A1/A2), carrier = ≥1 salinan allele minor; varian monomorfik di JPT dibuang; sampel L varian seragam tanpa pengembalian.
