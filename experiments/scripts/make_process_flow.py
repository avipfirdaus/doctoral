W,H=1240,640
NAVY="#1A2238"; BLUE="#0C447C"; GRAY="#6B7280"; LINE="#B8C0CE"; PALE="#F4F6FA"; ZONE="#FAFBFD"
o=[]
def a(s): o.append(s)
def rect(x,y,w,h,fill="#fff",stroke=LINE,sw=1.2,rx=6,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def text(x,y,s,size=12,fill=NAVY,bold=False,anchor="start",mono=False):
    fam="DejaVu Sans Mono" if mono else "DejaVu Sans"
    wt="bold" if bold else "normal"
    s=s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")
    a(f'<text xml:space="preserve" style="white-space:pre" x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{wt}" fill="{fill}" text-anchor="{anchor}">{s}</text>')
def lines(x,y,ls,size=12,fill=NAVY,lh=17,**k):
    for i,l in enumerate(ls): text(x,y+i*lh,l,size,fill,**k)
def arrow(x1,y1,x2,y2,col=NAVY,sw=2):
    a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}" marker-end="url(#ar)"/>')
def badge(x,y,n):
    a(f'<circle cx="{x}" cy="{y}" r="12" fill="{BLUE}"/>'); text(x,y+5,str(n),13,"#fff",True,"middle")

a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
a('<defs><marker id="ar" markerUnits="userSpaceOnUse" markerWidth="11" markerHeight="11" refX="10" refY="5.5" orient="auto"><path d="M0,0 L11,5.5 L0,11 z" fill="#1A2238"/></marker></defs>')
a(f'<rect width="{W}" height="{H}" fill="#fff"/>')

# zones
rect(15,15,650,455,ZONE,LINE,1.2,8)
text(30,38,"INSIDE EACH HOSPITAL",12,BLUE,True); text(205,38,"raw VCF data never leaves this zone",12,GRAY)
rect(680,15,250,455,ZONE,LINE,1.2,8,"6 4")
text(695,38,"CLOUD SERVER",12,BLUE,True); text(695,54,"untrusted: sees only ciphertext",11,GRAY)
rect(945,15,280,455,ZONE,LINE,1.2,8)
text(960,38,"HOSPITAL COMMITTEE",12,BLUE,True); text(960,54,"decryption key split 3-of-3",11,GRAY)

# stage 1: VCF rows
rect(30,70,195,285,"#fff")
badge(46,90,1); text(66,95,"Patient VCF",14,NAVY,True)
text(42,122,"CHROM POS      REF ALT GT",9.5,GRAY,True,mono=True)
for i,r in enumerate(["22  16050075  A   G  0|0","22  16050115  G   A  0|0","22  16050922  T   G  0|1","22  16051075  G   A  0|0"]):
    text(42,142+i*20,r,9.5,NAVY,False,mono=True)
text(42,236,"...",12,GRAY)
lines(42,268,["CHROM POS REF ALT","= where the variant is","GT = what the patient has"],11,NAVY,16)
# stage 2: panel
rect(245,70,195,285,"#fff")
badge(261,90,2); text(281,95,"Match to panel",14,NAVY,True)
text(257,122,"slot  POS       REF>ALT",9.5,GRAY,True,mono=True)
for i,r in enumerate(["0     16050075  A>G","1     16050115  G>A","2     16050922  T>G","3     16051075  G>A"]):
    text(257,142+i*20,r,9.5,NAVY,False,mono=True)
text(257,236,"...",12,GRAY)
lines(257,268,["Same list at every","hospital. A row's","coordinates give its","slot number."],11,NAVY,16)
# stage 3: vector
rect(460,70,190,285,"#fff")
badge(476,90,3); text(496,95,"Bit vector",14,NAVY,True)
bits=[0,0,1,0]
for i,b in enumerate(bits):
    x=475+i*34
    a(f'<rect x="{x}" y="118" width="30" height="30" fill="{BLUE if b else "#fff"}" stroke="{BLUE if b else LINE}" stroke-width="1.5"/>')
    text(x+15,139,str(b),14,"#fff" if b else GRAY,True,"middle",mono=True)
    text(x+15,163,f"s{i}",9,GRAY,False,"middle")
text(615,139,"...",14,GRAY)
lines(475,198,["GT becomes a bit:","0|0 -> 0","0|1, 1|0, 1|1 -> 1"],11,NAVY,16)
lines(475,262,["Also store the count","|x| = number of ones","(here |x| = 1)"],11,NAVY,16)
arrow(225,212,243,212); arrow(440,212,458,212)
# stage 4 bar
arrow(555,357,555,380)
rect(30,382,620,72,PALE,BLUE,1.6,8)
badge(48,402,4); text(68,407,"Encrypt with the public key (BFV/BGV)",14,NAVY,True)
text(48,432,"x and |x| become ciphertext:",12,NAVY)
for i in range(10):
    a(f'<rect x="{262+i*22}" y="418" width="18" height="18" fill="{LINE}" stroke="{GRAY}" stroke-width="0.8"/>')
text(494,432,"unreadable without the key",11,GRAY)
# arrow out to cloud
arrow(650,418,697,418,BLUE,2.4)
text(703,413,"ciphertext only",10.5,BLUE,True)

# cloud
rect(695,75,220,175,"#fff")
badge(711,95,5); text(731,100,"Compute on ciphertext",13,NAVY,True)
lines(707,126,["Overlap <q, x>","Z = (a+b)<q,x>","    - a(|q|+|x|)","(a/b = Jaccard","threshold)"],11,NAVY,16)
rect(695,268,220,88,"#fff")
lines(707,292,["Also receives Enc(q),","Enc(|q|) from the","querying hospital"],11,NAVY,16)
arrow(805,268,805,252)
text(805,455,"every result stays encrypted",11,GRAY,False,"middle")
arrow(915,150,958,150,BLUE,2.4)

# committee
rect(960,75,250,125,"#fff")
badge(976,95,6); text(996,100,"Joint decryption",13,NAVY,True)
lines(972,124,["H1, H2, H3 each hold a key","share. Noise is added and","the result stays as secret","shares, never a plain score."],11,NAVY,16)
rect(960,212,250,95,"#fff")
badge(976,232,7); text(996,237,"MPC sign check",13,NAVY,True)
lines(972,260,["Only the sign of Z is","extracted (Z >= 0 ?)."],11,NAVY,16)
arrow(1085,200,1085,212); arrow(1085,307,1085,326)
rect(960,328,250,128,BLUE,BLUE,1,8)
badge(976,348,8)
a('<circle cx="976" cy="348" r="12" fill="#fff"/>'); text(976,353,"8",13,BLUE,True,"middle")
text(996,353,"Released",13,"#fff",True)
text(1085,396,"1 bit",26,"#fff",True,"middle")
text(1085,424,"b = 1 similar / 0 not similar",11,"#fff",False,"middle")
text(1085,444,"limited by query budget B",10.5,"#CADCFC",False,"middle")

# legend
y0=488
for i,(h,b) in enumerate([("Stays in the hospital",["Raw VCF, CHROM, POS, REF, ALT, GT,","and the plain bit vector"]),("Travels, always encrypted",["x, |x| from each hospital;","q, |q| from the querying hospital"]),("Never decrypted / released",["<q, x> and Z are never decrypted.","Only the 1-bit decision is released."])]):
    x=15+i*412
    rect(x,y0,398,120,PALE,LINE,1,6); a(f'<rect x="{x}" y="{y0}" width="6" height="120" fill="{BLUE}"/>')
    text(x+22,y0+34,h,14,BLUE,True); lines(x+22,y0+62,b,12,NAVY,20)
a('</svg>')
open('process_flow.svg','w').write("\n".join(o))
