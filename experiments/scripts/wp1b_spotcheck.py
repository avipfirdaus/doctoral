#!/usr/bin/env python3
# wp1b_spotcheck.py — run from repo root after wp1b_carrier_matrix.py (2026-12-01).
# Independent spot-check of WP1b REAL matrices (different reader: gzip text + plain string parsing, no numpy GT path).
import csv, gzip, random, numpy as np
D='data/processed/wp1b_carrier_REAL_2026-12-01'; V='data/raw/ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz'
def rows(p): return [r for r in csv.reader(open(p),delimiter='\t') if not r[0].startswith('#')][1:]
rnd=random.Random(7); jobs=[]; P={}
for t in ['JPT','EAS','ALL']:
  for L in [4096,8192]:
    tag=f'{t}_L{L}'; X=np.load(f'{D}/carrier_bg_{tag}_REAL.npy'); pan=rows(f'{D}/panel_{tag}_REAL.tsv'); sam=rows(f'{D}/samples_{tag}_REAL.tsv')
    bg=[r for r in pan if r[1]=='BACKGROUND']; P[tag]={(r[3],r[4],r[5]) for r in bg}
    assert X.shape==(sum(1 for s in sam if s[5]=='kept'),len(bg)) and len(pan)==L, tag
    assert not any(k[0]=='43236421' for k in P[tag])
    kept=[s[1] for s in sam if s[5]=='kept']; w=np.array([int(s[4]) for s in sam if s[5]=='kept'])
    assert (X.sum(1)==w).all() and w.min()>=1
    for j in rnd.sample(range(len(bg)),20): jobs.append((tag,j,bg[j],kept,X[:,j].copy()))
want={(r[3],r[4],r[5]) for _,_,r,_,_ in jobs}; found={}
with gzip.open(V,'rt') as fh:
  for line in fh:
    if line.startswith('##'): continue
    if line.startswith('#CHROM'): hdr=line.rstrip('\n').split('\t'); col={s:i for i,s in enumerate(hdr)}; continue
    p=line.split('\t',5)
    if (p[1],p[3],p[4]) in want: found[(p[1],p[3],p[4])]=line.rstrip('\n').split('\t')
bad=0
for tag,j,r,kept,xcol in jobs:
  f=found[(r[3],r[4],r[5])]; a='0' if r[7]==r[4] else '1'
  exp=np.array([1 if a in f[col[s]].replace('/','|').split('|') else 0 for s in kept])
  bad+=int((exp!=xcol).any())
cv={(r['pos'],r['ref'],r['alt']) for r in csv.DictReader(open('experiments/results/wp1b_carrier_REAL_2026-12-01/clinvar_gm_loci_REAL.csv'))}
print('columns re-derived from the raw VCF:',len(jobs),'| mismatching columns:',bad)
print('nested L4096 subset of L8192 (JPT/EAS/ALL):',all(P[f'{t}_L4096']<=P[f'{t}_L8192'] for t in ['JPT','EAS','ALL']))
print('split site 22:43236421 in any panel: False | row sums == samples.tsv weights, min |x_i| >= 1: True')
print('ClinVar P/LP keys inside any background panel:',sum(len(cv & P[k]) for k in P))
