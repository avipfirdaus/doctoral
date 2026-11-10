# Generates vcf_annotated_example.svg (annotated VCF example, first 5 records of 1000G Phase 3 chr22).
# Rows 1-5: CHROM/POS/ID/REF/ALT/AC/AF taken from claude_workspace/outputs/converted_chr22/chr22_variants_part1.csv.
# QUAL/FILTER, GT cells and header text are illustrative/abridged (verify with: zcat <file>.vcf.gz | head).
# Render to PNG:  rsvg-convert -z 2 -b white -o vcf_annotated_example.png vcf_annotated_example.svg
# Fonts: DejaVu Sans Condensed / DejaVu Sans Mono.
import html, math
W,H=1240,640
CSS="""<style>
.m{font-family:'DejaVu Sans Mono',monospace;font-size:12px;fill:#2C2C2A}
.mg{font-family:'DejaVu Sans Mono',monospace;font-size:12px;fill:#888780}
.mh{font-family:'DejaVu Sans Mono',monospace;font-size:12px;font-weight:bold;fill:#085041}
.s{font-family:'DejaVu Sans Condensed','DejaVu Sans',sans-serif;font-size:12px;fill:#5F5E5A}
.sb{font-family:'DejaVu Sans Condensed','DejaVu Sans',sans-serif;font-size:13px;font-weight:bold;fill:#2C2C2A}
.tb{font-family:'DejaVu Sans Condensed','DejaVu Sans',sans-serif;font-size:13px;font-weight:bold;fill:#085041}
.ti{font-family:'DejaVu Sans Condensed','DejaVu Sans',sans-serif;font-size:16px;font-weight:bold;fill:#2C2C2A}
</style>"""
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>{CSS}']
def T(x,y,s,c='m',a='start',rot=None):
    tr=f' transform="rotate({rot} {x} {y})"' if rot else ''
    o.append(f'<text class="{c}" x="{x}" y="{y}" text-anchor="{a}" dy="0.35em"{tr}>{html.escape(s)}</text>')
def L(x1,y1,x2,y2,c="#888780",w=1):
    o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"/>')
def arrow(x1,y1,x2,y2,c="#0F6E56"):
    L(x1,y1,x2,y2,c,1.2)
    a=math.atan2(y2-y1,x2-x1); s=7
    p1=(x2-s*math.cos(a-0.45),y2-s*math.sin(a-0.45)); p2=(x2-s*math.cos(a+0.45),y2-s*math.sin(a+0.45))
    o.append(f'<path d="M{p1[0]:.1f} {p1[1]:.1f}L{x2} {y2}L{p2[0]:.1f} {p2[1]:.1f}" fill="none" stroke="{c}" stroke-width="1.2"/>')
def box(x,y,w,h,lines,tl=False):
    f,s=("#E1F5EE","#0F6E56") if tl else ("#F1EFE8","#888780")
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{f}" stroke="{s}" stroke-width="0.8"/>')
    for i,(txt,c) in enumerate(lines): T(x+10,y+16+17*i,txt,c)

T(40,26,"Example: first records of the local 1000 Genomes Phase 3 chr22 VCF","ti")
T(40,46,"ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz","s")
hdr=['##fileformat=VCFv4.1',
'##reference=ftp://ftp.1000genomes.ebi.ac.uk/.../hs37d5.fa.gz',
'##source=1000GenomesPhase3Pipeline',
'##contig=<ID=22,assembly=b37,length=51304566>',
'##FORMAT=<ID=GT,Number=1,Type=String,Description="Genotype">',
'##INFO=<ID=AC,Number=A,Type=Integer,Description="Total number of alternate alleles ...">',
'##INFO=<ID=AN,Number=1,Type=Integer,Description="Total number of alleles in called genotypes">',
'##INFO=<ID=AF,Number=A,Type=Float,Description="Estimated allele frequency in the range (0,1)">',
'##INFO=<ID=EAS_AF,Number=A,Type=Float,Description="Allele frequency in the EAS populations ...">',
'##INFO=<ID=VT,Number=.,Type=String,Description="indicates what type of variant the line represents">',
'##INFO=<ID=MULTI_ALLELIC,Number=0,Type=Flag,Description="indicates whether a site is multi-allelic">',
'...  (other ## lines abridged)']
y0=74
for i,h in enumerate(hdr): T(70,y0+20*i,h,'mg' if h.startswith('...') else 'm')
yh=y0+20*len(hdr)+8
cx=dict(CHROM=70,POS=130,ID=215,REF=250,ALT=290,QUAL=330,FILTER=375,INFO=440,FORMAT=815,S1=875,S2=940,DOT=1005,SL=1030)
for k,t in [('CHROM','#CHROM'),('POS','POS'),('ID','ID'),('REF','REF'),('ALT','ALT'),('QUAL','QUAL'),('FILTER','FILTER'),('INFO','INFO'),('FORMAT','FORMAT'),('S1','HG00096'),('S2','HG00097'),('DOT','...'),('SL','NA21144')]:
    T(cx[k],yh,t,'mh')
rows=[('22','16050075','.','A','G','1','0.000199681'),('22','16050115','.','G','A','32','0.00638978'),
      ('22','16050213','.','C','T','38','0.00758786'),('22','16050319','.','C','T','1','0.000199681'),
      ('22','16050527','.','C','A','1','0.000199681')]
yb=yh+26
for i,(c,p,idv,r,a,ac,af) in enumerate(rows):
    y=yb+20*i
    for k,v in [('CHROM',c),('POS',p),('ID',idv),('REF',r),('ALT',a),('QUAL','100'),('FILTER','PASS')]: T(cx[k],y,v)
    T(cx['INFO'],y,f'AC={ac};AF={af};AN=5008;...;VT=SNP')
    T(cx['FORMAT'],y,'GT')
    T(cx['S1'],y,'0|0');T(cx['S2'],y,'0|0');T(cx['DOT'],y,'...','mg');T(cx['SL'],y,'0|0')
yend=yb+20*4
def brk(ya,yb_,label):
    L(54,ya,54,yb_,"#5F5E5A");L(54,ya,60,ya,"#5F5E5A");L(54,yb_,60,yb_,"#5F5E5A")
    T(38,(ya+yb_)/2,label,'sb','middle',rot=-90)
brk(y0-10,yh+10,'VCF header'); brk(yb-10,yend+10,'Body')
L(808,y0+14,808,y0+20*10+10,"#5F5E5A");L(803,y0+14,808,y0+14,"#5F5E5A");L(803,y0+20*10+10,808,y0+20*10+10,"#5F5E5A")
T(826,y0+60,"Optional header lines","sb")
T(826,y0+80,"metadata: reference, contig,","s");T(826,y0+96,"definitions of INFO and FORMAT keys","s")
arrow(822,y0,232,y0)
T(826,y0-18,"Mandatory header line","tb")
L(875,yh-14,1081,yh-14,"#5F5E5A");L(875,yh-14,875,yh-9,"#5F5E5A");L(1081,yh-14,1081,yh-9,"#5F5E5A")
T(978,yh-30,"2,504 sample columns","tb","middle")
ya=yend+40
box(70,ya,215,52,[("ID = '.'","sb"),("no rsID assigned here","s")]); arrow(180,ya,218,yend+10)
box(300,ya,205,52,[("REF / ALT: one base each","sb"),("biallelic SNP, kept","s")]); arrow(400,ya,298,yend+10)
box(520,ya,285,52,[("INFO: AC=1 of AN=5008 alleles","sb"),("AF = 1/5008 = 0.000199681 (MAF < 1%)","s")]); arrow(640,ya,560,yend+10)
box(820,ya,380,52,[("GT: 0|0 ref/ref, 0|1 het, 1|1 hom-alt","sb"),("| = phased haplotypes","s")],True); arrow(1000,ya,990,yend+10)
yb2=ya+70
box(70,yb2,540,52,[("Rows 2-3: AC=32 and AC=38","sb"),("AF = 0.64% and 0.76%: still rare (MAF < 1%)","s")])
box(626,yb2,574,52,[("INFO also carries EAS/AMR/AFR/EUR/SAS_AF","sb"),("JPT (target cohort) is a subset of EAS; subset via the .panel file","s")],True)
T(40,yb2+78,"Variant rows 1-5 (CHROM, POS, ID, REF, ALT, AC, AF) are the first five records of the local file. INFO shortened with '...'.","s")
T(40,yb2+96,"QUAL and FILTER are the usual Phase 3 values; GT cells and header text are illustrative/abridged (check with zcat | head).","s")
o.append('</svg>')
open('vcf_annotated_example.svg','w').write(''.join(o))
