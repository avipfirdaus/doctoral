# Figure 2: where JPT comes from = VCF (genotypes) + .panel (population labels), joined by sample ID.
# Panel rows/counts are read from the local integrated_call_samples_v3.20130502.ALL.panel (copy: panel_copy.tsv).
import html, math, collections
W,H=1240,585
G={'g':('#EAF3DE','#97C459','#27500A'),'a':('#FAEEDA','#EF9F27','#633806'),'p':('#EEEDFE','#AFA9EC','#3C3489')}
SANS="'DejaVu Sans Condensed','DejaVu Sans',sans-serif"; MONO="'DejaVu Sans Mono',monospace"
CSS=f"""<style>
.m{{font-family:{MONO};font-size:12px;fill:#2C2C2A}}
.mg{{font-family:{MONO};font-size:12px;fill:#888780}}
.mh{{font-family:{MONO};font-size:12px;font-weight:bold}}
.s{{font-family:{SANS};font-size:12px;fill:#5F5E5A}}
.sb{{font-family:{SANS};font-size:13px;font-weight:bold;fill:#2C2C2A}}
.ti{{font-family:{SANS};font-size:16px;font-weight:bold;fill:#2C2C2A}}
</style>"""
rows=[l.split('\t') for l in open('panel_copy.tsv').read().splitlines()[1:] if l.strip()]
jpt=[r for r in rows if r[1]=='JPT']; eas=collections.Counter(r[1] for r in rows if r[2]=='EAS')
assert len(rows)==2504 and len(jpt)==104 and sum(eas.values())==504
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#fff"/>{CSS}']
def T(x,y,s,c='m',a='start',fill=None):
    st=f' style="fill:{fill}"' if fill else ''
    o.append(f'<text class="{c}" x="{x}" y="{y}" text-anchor="{a}" dy="0.35em"{st}>{html.escape(s)}</text>')
def L(x1,y1,x2,y2,c="#888780",w=1): o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"/>')
def R(x,y,w,h,k=None,rx=0,sw=0.8,fill=None,stroke=None):
    f,s,_=G[k] if k else ('#FFFFFF','#B4B2A9','#2C2C2A')
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill or f}" stroke="{stroke or s}" stroke-width="{sw}"/>')
def arrow(x1,y1,x2,y2,c="#444441",both=False):
    L(x1,y1,x2,y2,c,1.3); a=math.atan2(y2-y1,x2-x1); s=7
    def head(x,y,a):
        p1=(x-s*math.cos(a-0.45),y-s*math.sin(a-0.45)); p2=(x-s*math.cos(a+0.45),y-s*math.sin(a+0.45))
        o.append(f'<path d="M{p1[0]:.1f} {p1[1]:.1f}L{x} {y}L{p2[0]:.1f} {p2[1]:.1f}" fill="none" stroke="{c}" stroke-width="1.3"/>')
    head(x2,y2,a)
    if both: head(x1,y1,a+math.pi)

T(40,26,"Where JPT comes from: two files joined by sample ID","ti")
T(40,46,"The VCF holds genotypes only. Population labels (GBR, JPT, ...) live in the separate .panel file.","s")
# Card A: VCF
R(40,70,540,262,'p',8); T(56,90,"File 1: VCF (.vcf.gz)","sb",fill=G['p'][2]); T(56,108,"one column per person, named by sample ID; no population label","s")
cols=['HG00096','HG00097','...','NA18939','NA18940','...','NA21144']; cw=[72,72,36,72,72,36,72]
x=62; xs=[]
for n,w in zip(cols,cw): xs.append((x,w)); x+=w+4
for (x,w),n in zip(xs,cols):
    hot=n in('NA18939','NA18940')
    if n=='...': T(x+w/2,148,'...','mg','middle'); [T(x+w/2,148+28*(i+1),'...','mg','middle') for i in range(3)]; continue
    R(x,134,w,28,'a' if hot else None,3 if hot else 0,fill=None if hot else '#FFFFFF',stroke='#EF9F27' if hot else '#AFA9EC')
    T(x+w/2,148,n,'mh','middle',fill=G['a'][2] if hot else G['p'][2])
    for i in range(3):
        R(x,134+28*(i+1),w,28,'a' if hot else None,0,fill=None if hot else '#FFFFFF',stroke='#EF9F27' if hot else '#AFA9EC')
        T(x+w/2,148+28*(i+1),'GT','m','middle')
T(56,262,"Genotype cells (GT) sit under each ID.","s"); T(56,282,"Nothing here says which IDs are Japanese.","s")
T(56,306,"Highlighted IDs = the JPT people, found only through File 2.","s",fill=G['a'][2])
# Card B: panel
bx=660; R(bx,70,540,262,'g',8); T(bx+16,90,"File 2: .panel (integrated_call_samples_v3...panel)","sb",fill=G['g'][2]); T(bx+16,108,"one row per person: sample, pop, super_pop, gender","s")
cx=[bx+16,bx+146,bx+246,bx+376]; cwid=[130,100,130,120]
heads=['sample','pop','super_pop','gender']
for i,h in enumerate(heads): R(cx[i],122,cwid[i],22,'g',0,fill='#D9EBC0'); T(cx[i]+8,133,h,'mh',fill=G['g'][2])
show=[rows[0],rows[1],None,jpt[0],jpt[1],None,rows[-1]]
for k,r in enumerate(show):
    y=144+22*k
    hot=r is not None and r[1]=='JPT'
    for i in range(4):
        R(cx[i],y,cwid[i],22,'a' if hot else None,0,fill=None if hot else '#FFFFFF',stroke='#EF9F27' if hot else '#B4B2A9')
        T(cx[i]+8,y+11,('...' if r is None and i==0 else ('' if r is None else r[i])),'mg' if r is None else 'm')
T(bx+16,318,f"{len(rows):,} rows in total; {len(jpt)} have pop = JPT.","s",fill=G['g'][2])
# link
T(620,176,"same","s",'middle'); T(620,190,"sample","s",'middle'); T(620,204,"ID","s",'middle'); arrow(588,224,652,224,both=True)
# Steps
T(40,366,"How the JPT frequency is derived","sb")
steps=[('g',"1. Filter the .panel",["pop = JPT","result: 104 sample IDs (NA18939 ... NA19091)"]),
       ('p',"2. Take those columns from the VCF",["keep the 104 JPT sample columns","drop the other 2,400 columns"]),
       ('a',"3. Count ALT alleles per variant",["AC_JPT = ALT alleles among the 104 people","AF_JPT = AC_JPT / 208  (104 people x 2 alleles)"])]
for i,(k,t,ls) in enumerate(steps):
    x=40+i*414; R(x,382,360,84,k,8); T(x+14,402,t,'sb',fill=G[k][2])
    for j,l in enumerate(ls): T(x+14,428+18*j,l,'s')
arrow(402,424,452,424); arrow(816,424,866,424)
R(40,490,1188,72,'a',8)
T(54,510,"AF_JPT is a new number you compute. It is not stored in the VCF.","sb",fill=G['a'][2])
T(54,532,"EAS_AF inside the VCF mixes five populations: EAS 504 = "+" + ".join(f"{k} {eas[k]}" for k in ['CHB','JPT','CHS','CDX','KHV'])+".","s")
T(54,550,"So EAS_AF > 0 only says a variant may occur in JPT. Steps 1-3 confirm it.","s")
o.append('</svg>')
open('vcf_panel_jpt.svg','w').write(''.join(o))
