# Annotated VCF example v2: 1000G Phase 3 chr22, first 5 records (values from local converted CSV).
# Header text, QUAL/FILTER and GT cells are illustrative/abridged. Render: rsvg-convert -z 2 -b white -o out.png in.svg
import html, math
W,H=1240,830
G={ 'b':('#E6F1FB','#85B7EB','#0C447C'), 'g':('#EAF3DE','#97C459','#27500A'),
    'a':('#FAEEDA','#EF9F27','#633806'), 'p':('#EEEDFE','#AFA9EC','#3C3489') }
SANS="'DejaVu Sans Condensed','DejaVu Sans',sans-serif"; MONO="'DejaVu Sans Mono',monospace"
CSS=f"""<style>
.m{{font-family:{MONO};font-size:12px;fill:#2C2C2A}}
.mg{{font-family:{MONO};font-size:12px;fill:#888780}}
.mh{{font-family:{MONO};font-size:12px;font-weight:bold}}
.s{{font-family:{SANS};font-size:12px;fill:#5F5E5A}}
.sb{{font-family:{SANS};font-size:13px;font-weight:bold;fill:#2C2C2A}}
.gl{{font-family:{SANS};font-size:13px;font-weight:bold}}
.ti{{font-family:{SANS};font-size:16px;font-weight:bold;fill:#2C2C2A}}
</style>"""
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>{CSS}']
def T(x,y,s,c='m',a='start',rot=None,fill=None):
    tr=f' transform="rotate({rot} {x} {y})"' if rot else ''
    st=f' style="fill:{fill}"' if fill else ''
    o.append(f'<text class="{c}" x="{x}" y="{y}" text-anchor="{a}" dy="0.35em"{tr}{st}>{html.escape(s)}</text>')
def L(x1,y1,x2,y2,c="#888780",w=1):
    o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"/>')
def RECT(x,y,w,h,k=None,rx=4,sw=0.8,stroke=None,fill=None):
    f,s,_=G[k] if k else ('#F1EFE8','#888780','#2C2C2A')
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill or f}" stroke="{stroke or s}" stroke-width="{sw}"/>')
def arrow(x1,y1,x2,y2,c="#444441"):
    L(x1,y1,x2,y2,c,1.2); a=math.atan2(y2-y1,x2-x1); s=7
    p1=(x2-s*math.cos(a-0.45),y2-s*math.sin(a-0.45)); p2=(x2-s*math.cos(a+0.45),y2-s*math.sin(a+0.45))
    o.append(f'<path d="M{p1[0]:.1f} {p1[1]:.1f}L{x2} {y2}L{p2[0]:.1f} {p2[1]:.1f}" fill="none" stroke="{c}" stroke-width="1.2"/>')

T(40,26,"Example: records from the 1000 Genomes Phase 3 chr22 VCF","ti")
T(40,46,"ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz","s")
hdr=['##fileformat=VCFv4.1','##reference=ftp://ftp.1000genomes.ebi.ac.uk/.../hs37d5.fa.gz','##source=1000GenomesPhase3Pipeline',
'##contig=<ID=22,assembly=b37,length=51304566>','##FORMAT=<ID=GT,Number=1,Type=String,Description="Genotype">',
'##INFO=<ID=AC,Number=A,Type=Integer,Description="Total number of alternate alleles ...">',
'##INFO=<ID=AN,Number=1,Type=Integer,Description="Total number of alleles in called genotypes">',
'##INFO=<ID=AF,Number=A,Type=Float,Description="Estimated allele frequency in the range (0,1)">',
'##INFO=<ID=EAS_AF,Number=A,Type=Float,Description="Allele frequency in the EAS populations ...">',
'##INFO=<ID=VT,Number=.,Type=String,Description="indicates what type of variant the line represents">',
'...  (other ## lines abridged)']
y0=74
for i,h in enumerate(hdr): T(70,y0+20*i,h,'mg' if h.startswith('...') else 'm')
yh=y0+20*len(hdr)+22; yb=yh+28; yend=yb+80
# column group bands
bands=[('b',62,236,'Locus'),('g',242,322,'Alleles'),('a',328,806,'Call quality and site annotation'),('p',812,1092,'Genotypes of 2,504 samples')]
for k,x0,x1,lab in bands:
    RECT(x0,yh-14,x1-x0,yend+12-(yh-14),k,6)
    T((x0+x1)/2,yh-28,lab,'gl','middle',fill=G[k][2])
cols=[('CHROM',70,'b'),('POS',130,'b'),('ID',215,'b'),('REF',250,'g'),('ALT',290,'g'),('QUAL',334,'a'),('FILTER',378,'a'),('INFO',442,'a'),
      ('FORMAT',818,'p'),('HG00096',878,'p'),('HG00097',943,'p'),('...',1006,'p'),('NA21144',1030,'p')]
for n,x,k in cols: T(x,yh,'#CHROM' if n=='CHROM' else n,'mh',fill=G[k][2])
rows=[('16050075','A','G','1','0.000199681'),('16050568','C','A','2','0.000399361'),('16050679','G','A','1','0.000199681'),
      ('16050922','T','G','19','0.00379393'),('16051075','G','A','7','0.00139776')]
for i,(p,r,a,ac,af) in enumerate(rows):
    y=yb+20*i
    for x,v in [(70,'22'),(130,p),(215,'.'),(250,r),(290,a),(334,'100'),(378,'PASS'),(442,f'AC={ac};AF={af};AN=5008;...;VT=SNP'),(818,'GT'),(878,'0|0'),(943,'0|0')]: T(x,y,v)
    T(1006,y,'...','mg')
def brk(ya,yb_,label):
    L(54,ya,54,yb_,"#5F5E5A");L(54,ya,59,ya,"#5F5E5A");L(54,yb_,59,yb_,"#5F5E5A"); T(38,(ya+yb_)/2,label,'sb','middle',rot=-90)
brk(y0-10,yh+10,'VCF header'); brk(yb-10,yend+10,'Body')
L(808,y0+14,808,y0+20*10+10,"#5F5E5A");L(803,y0+14,808,y0+14,"#5F5E5A");L(803,y0+20*10+10,808,y0+20*10+10,"#5F5E5A")
T(826,y0+60,"Optional header lines","sb"); T(826,y0+80,"metadata: reference, contig,","s"); T(826,y0+96,"definitions of INFO and FORMAT keys","s")
arrow(822,y0,232,y0); T(826,y0-18,"Mandatory header line","sb")
# explanation cards
cards=[('CHROM','b',["Chromosome name.","Here always 22 (chr22)."]),
('POS','b',["1-based position on the","reference genome (b37/GRCh37)."]),
('ID','b',["Variant name, e.g. an rsID.","'.' = none given; all 5 rows."]),
('REF','g',["Allele in the reference","genome at POS (A, C, G, T)."]),
('ALT','g',["Alternate allele seen in the","samples. Commas = multi-allelic."]),
('QUAL','a',["Phred-scaled confidence of","the call. Phase 3 uses 100."]),
('FILTER','a',["PASS = passed all quality","filters, else the filter name."]),
('INFO','a',["Site-level key=value pairs","split by ';' (AC, AF, EAS_AF...)."]),
('FORMAT','p',["Layout of every sample cell.","GT = genotype only."]),
('HG00096 ... NA21144','p',["One column per person (2,504).","Cell = GT, e.g. 0|1 = 1 alt copy."])]
cw,ch,gx=228,66,12
for i,(n,k,ls) in enumerate(cards):
    x=40+(i%5)*(cw+gx); y=466+(i//5)*(ch+12)
    RECT(x,y,cw,ch,k,6)
    T(x+10,y+15,n,'mh',fill=G[k][2])
    for j,t in enumerate(ls): T(x+10,y+36+16*j,t,'s')
# INFO decoded table
ty=466+2*(ch+12)+14
T(40,ty,"INFO decoded for the same 5 records","sb")
heads=[('POS','position'),('AC','alt allele count'),('AN','alleles total'),('AF','alt frequency'),('EAS_AF','East Asian'),('AMR_AF','Americas'),('AFR_AF','African'),('EUR_AF','European'),('SAS_AF','South Asian'),('VT','variant type')]
data=[('16050075','1','5008','0.000199681','0','0','0','0','0.001','SNP'),('16050568','2','5008','0.000399361','0.002','0','0','0','0','SNP'),
('16050679','1','5008','0.000199681','0.001','0','0','0','0','SNP'),('16050922','19','5008','0.00379393','0.0179','0','0','0','0.001','SNP'),
('16051075','7','5008','0.00139776','0.006','0','0','0','0.001','SNP')]
tw=118; tx0=40; ty0=ty+16
for j,(h,m) in enumerate(heads):
    x=tx0+j*tw; RECT(x,ty0,tw,40,'a',0)
    T(x+tw/2,ty0+14,h,'mh','middle',fill=G['a'][2]); T(x+tw/2,ty0+30,m,'s','middle')
for i,row in enumerate(data):
    for j,v in enumerate(row):
        x=tx0+j*tw; y=ty0+40+i*22
        RECT(x,y,tw,22,None,0,0.6,fill='#FFFFFF'); T(x+tw/2,y+11,v,'m','middle')

tb=ty0+40+5*22+16
o.append('</svg>')
open('vcf_annotated_v5.svg','w').write(''.join(o))
print(tb+110)
