// Builds presentations/vcf_understanding/VCF_Understanding_1000G_v2_2026-11-15.pptx
// v2 (2026-11-15): Jaccard slide corrected - Hamming's flaw is size bias in |x|, not zero-inflation (0-0 pairs never enter the distance).
// Setup once:  cd presentations/generators && npm install      (installs pptxgenjs into ./node_modules)
// Run:         node presentations/generators/build_vcf_understanding_deck.js
// Env:  DECK_OUT=<file.pptx> writes elsewhere (e.g. a test copy); PPTX_THEME_JS=<path> overrides the theme helper.
// For a new version, bump _vN_<date> in OUT (CLAUDE.md §5D) instead of overwriting.
const path = require("path");
const os = require("os");
const fs = require("fs");
// Let both this script and the skill's apply_theme.js find pptxgenjs in ./node_modules.
process.env.NODE_PATH = [path.join(__dirname, "node_modules"), process.env.NODE_PATH || ""].filter(Boolean).join(path.delimiter);
require("module").Module._initPaths();
const pptxgen = require("pptxgenjs");

const OUT = process.env.DECK_OUT || path.join(__dirname, "..", "vcf_understanding", "VCF_Understanding_1000G_v2_2026-11-15.pptx");
const FIG = path.join(__dirname, "..", "..", "experiments", "figures");   // fig_*.png live here
const fig = (name) => path.join(FIG, name);

// Theme helper from the synced "pptx" Claude skill, resolved from the current user's home
// (works on Linux /home/vipkas and Windows C:\Users\ubvip alike).
const THEME_JS = process.env.PPTX_THEME_JS || path.join(os.homedir(), ".claude", "skills", "synced",
  "2e932cb3-d906-47d3-9a05-87ec0253307b_636ac387-3e13-402a-bd8d-8e453e1b3935", "pptx", "scripts", "apply_theme.js");
if (!fs.existsSync(THEME_JS)) { console.error("Theme helper not found: " + THEME_JS + "\nSet PPTX_THEME_JS to apply_theme.js of the pptx skill."); process.exit(1); }
const { applyTheme } = require(THEME_JS);

const THEME = { name: "VCF Academic", headFontFace: "Cambria", bodyFontFace: "Calibri",
  colors: { dk1:"1A2238", lt1:"FFFFFF", dk2:"0C447C", lt2:"F3F5F9", accent1:"0C447C", accent2:"4F7F2A",
    accent3:"B7791F", accent4:"3C3489", accent5:"6B7280", accent6:"B3261E", hlink:"0C447C", folHlink:"3C3489" } };

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.theme = { headFontFace: "Cambria", bodyFontFace: "Calibri" };
pres.title = "Understanding VCF Files - 1000 Genomes chr22";
pres.author = "Vipkas Al Hadid Firdaus";
const C = pres.SchemeColor;
const BLUE="0C447C", GRAY="6B7280", INK="1A2238";
const GREEN=BLUE, AMBER=BLUE, PURPLE=BLUE, RED=BLUE;   // monochrome: accent colour only where it carries meaning
const PALE="F4F6FA";
const T = { blue:PALE, green:PALE, amber:PALE, purple:PALE, gray:PALE, red:PALE };
const OK="2E7D32", BAD="B3261E";

pres.defineSlideMaster({ title: "TITLE", background: { color: "0C447C" } });
pres.defineSlideMaster({ title: "CONTENT", background: { color: "FFFFFF" },
  objects: [
    { line: { x:0.6, y:7.0, w:12.13, h:0, line:{ color:"D5DAE3", width:0.75 } } },
    { text: { text: "Understanding VCF Files  |  1000 Genomes Phase 3, chromosome 22", options: { x:0.6, y:7.05, w:9, h:0.3, fontSize:10, color:"6B7280", fontFace:"Calibri", margin:0, isTextBox:true } } },
    { placeholder: { options: { name:"title", type:"title", x:0.6, y:0.3, w:12.13, h:0.9, fontFace:"Cambria", fontSize:26, bold:true, color:"0C447C", valign:"middle", align:"left", margin:0 }, text:"" } },
  ],
  slideNumber: { x:12.2, y:7.05, w:0.53, h:0.3, fontSize:10, color:"6B7280", fontFace:"Calibri", align:"right" } });

const seen=new Set(); function sec(x){ if(!seen.has(x)){ seen.add(x); pres.addSection({title:x}); } }
function slide(title, section, notes) {
  sec(section); const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
  s.addText(title, { placeholder: "title" });
  if (notes) s.addNotes(notes);
  return s;
}
function txt(s, text, o) { s.addText(text, Object.assign({ fontFace:"Calibri", fontSize:14, color:INK, margin:0, valign:"top", isTextBox:true }, o)); }
function card(s, x, y, w, h, head, body, col, tint, o={}) {
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill:{ color:tint }, line:{ color:col, width:1 }, objectName:"card "+head });
  s.addShape(pres.shapes.RECTANGLE, { x, y, w:0.08, h, fill:{ color:col }, line:{ color:col, width:0 } });
  txt(s, head, { x:x+0.25, y:y+0.12, w:w-0.4, h:0.4, fontSize:o.hs||15, bold:true, color:col });
  txt(s, body, { x:x+0.25, y:y+0.55, w:w-0.4, h:h-0.65, fontSize:o.bs||14 });
}
function pill(s, x, y, w, h, text, col, tint, o={}) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius:0.08, fill:{ color:tint }, line:{ color:col, width:1 } });
  txt(s, text, { x, y, w, h, align:"center", valign:"middle", fontSize:o.fs||13, bold:o.bold!==false, color:col });
}
function arrow(s, x1, y, x2, col=GRAY) {
  s.addShape(pres.shapes.LINE, { x:x1, y, w:x2-x1, h:0, line:{ color:col, width:1.75, endArrowType:"triangle" } });
}

// 1 Title
{
  sec("Introduction"); const s = pres.addSlide({ masterName:"TITLE", sectionTitle:"Introduction" });
  txt(s, "Understanding VCF Files", { x:0.9, y:2.0, w:11.5, h:1.0, fontFace:"Cambria", fontSize:44, bold:true, color:"FFFFFF" });
  txt(s, "How genome variant data is stored, read, and selected for encrypted rare-disease patient matching across hospitals", { x:0.9, y:3.15, w:10.5, h:1.0, fontSize:20, color:"CADCFC" });
  s.addShape(pres.shapes.LINE, { x:0.9, y:4.55, w:2.0, h:0, line:{ color:"CADCFC", width:1.5 } });
  txt(s, "Vipkas Al Hadid Firdaus (Student ID 79D26162)\nGraduate School of Environmental, Life, Natural Science and Technology, Okayama University\nNovember 2026", { x:0.9, y:4.8, w:11, h:1.2, fontSize:15, color:"FFFFFF" });
  s.addNotes("Goal of this deck: understand a VCF file using the 1000 Genomes data we have, then see which parts of it are actually needed, and shared in protected form, for similar-patient search.");
}

// 2 Why VCF
{
  const s = slide("A VCF stores only where a person differs from the reference genome", "Background",
   "A human genome is about 3 billion letters, and two people are about 99.9 percent identical. Storing only differences is compact. VCF is the standard text format for those differences.");
  const y=1.6, h=1.15, w=2.7, gap=0.45; let x=0.6;
  const steps=[["Sequencer","Reads DNA as short fragments (FASTQ)",BLUE,T.blue],["Alignment","Fragments placed on the reference genome (BAM)",GREEN,T.green],["Variant calling","Positions that differ from the reference are detected",AMBER,T.amber],["VCF file","One row per variant, one column per person",PURPLE,T.purple]];
  steps.forEach((st,i)=>{ const xx=x+i*(w+gap);
    s.addShape(pres.shapes.RECTANGLE,{x:xx,y,w,h:1.5,fill:{color:st[3]},line:{color:st[2],width:1}});
    txt(s,st[0],{x:xx+0.15,y:y+0.12,w:w-0.3,h:0.4,fontSize:16,bold:true,color:st[2]});
    txt(s,st[1],{x:xx+0.15,y:y+0.6,w:w-0.3,h:0.85,fontSize:13});
    if(i<3) arrow(s,xx+w+0.05,y+0.75,xx+w+gap-0.05);
  });
  txt(s,"Analogy",{x:0.6,y:3.5,w:3,h:0.35,fontSize:16,bold:true,color:BLUE});
  txt(s,"A reference genome is like a published book. Two people each hold a copy with a few typos. A VCF does not copy the whole book; it lists only the typos: the page, the original letter, and the changed letter.",{x:0.6,y:3.9,w:6.0,h:1.6,fontSize:15});
  // reference vs person
  const ref="A C G T T A C G G A T C", per="A C G T C A C G G A T C";
  txt(s,"Reference",{x:7.2,y:3.55,w:1.5,h:0.3,fontSize:12,color:GRAY,bold:true});
  txt(s,ref,{x:8.7,y:3.5,w:4.0,h:0.35,fontFace:"Courier New",fontSize:16});
  txt(s,"Person",{x:7.2,y:4.2,w:1.5,h:0.3,fontSize:12,color:GRAY,bold:true});
  txt(s,per,{x:8.7,y:4.15,w:4.0,h:0.35,fontFace:"Courier New",fontSize:16});
  s.addShape(pres.shapes.LINE,{x:10.45,y:3.9,w:0,h:0.25,line:{color:BAD,width:2,endArrowType:"triangle"}});
  pill(s,7.2,4.85,5.5,0.6,"VCF row:  position 5,  REF = T,  ALT = C",PURPLE,T.purple);
  card(s,0.6,5.75,12.13,1.05,"Why it matters for our research","Hospitals and public projects exchange variants as VCF, so every step of our pipeline starts from reading this file correctly.",BLUE,T.blue,{bs:14});
}

// 3 Three parts
{
  const s = slide("A VCF file has three parts: meta lines, one column header, and data rows", "Background",
   "Lines starting with two hash signs are descriptions. One line with one hash names the columns. Everything after is data. Snippets are abridged from the 1000 Genomes chr22 file.");
  const mono={fontFace:"Courier New",fontSize:11,color:INK,margin:0,isTextBox:true,valign:"top"};
  const rows=[
   {c:BLUE,t:T.blue,h:"1. Meta lines  (start with ##)",d:"Describe the file: format version, reference, and the meaning of every INFO and FORMAT key.",code:"##fileformat=VCFv4.1\n##INFO=<ID=AF,Number=A,Type=Float,Description=\"Estimated allele frequency in the range (0,1)\">\n##contig=<ID=1,assembly=b37,length=249250621>"},
   {c:GREEN,t:T.green,h:"2. Column header  (one line, starts with #)",d:"Names every column. The last 2,504 columns are the people (sample IDs).",code:"#CHROM POS ID REF ALT QUAL FILTER INFO FORMAT HG00096 HG00097 ... NA21144"},
   {c:PURPLE,t:T.purple,h:"3. Data rows  (one per variant)",d:"Position and alleles, summary statistics, then each person's genotype.",code:"22  16050075  .  A  G  100  PASS  AC=1;AF=0.000199681;AN=5008;NS=2504;...  GT  0|0  0|0 ..."}];
  rows.forEach((r,i)=>{ const y=1.45+i*1.8;
    s.addShape(pres.shapes.RECTANGLE,{x:0.6,y,w:12.13,h:1.65,fill:{color:r.t},line:{color:r.c,width:1}});
    s.addShape(pres.shapes.RECTANGLE,{x:0.6,y,w:0.08,h:1.65,fill:{color:r.c},line:{color:r.c,width:0}});
    txt(s,r.h,{x:0.9,y:y+0.1,w:11.5,h:0.35,fontSize:16,bold:true,color:r.c});
    txt(s,r.d,{x:0.9,y:y+0.5,w:11.5,h:0.35,fontSize:13});
    s.addShape(pres.shapes.RECTANGLE,{x:0.9,y:y+0.9,w:11.6,h:0.65,fill:{color:"FFFFFF"},line:{color:"D5DAE3",width:0.75}});
    s.addText(r.code,Object.assign({},mono,{x:1.0,y:y+0.93,w:11.4,h:0.6,valign:"middle"}));
  });
}

// 3b raw view
{
  const s = slide("What you see when you open a VCF: one long text line per variant", "Background",
   "Real lines from the chr22 file, shown with the first sample columns only. Meta lines are in grey. Each real data row has 2,513 columns (9 fixed + 2,504 people), roughly 10 KB per line. Row 10 of the file is a structural variant (CNV) with several ALT values; our baseline uses only biallelic SNPs.");
  const W=[7,10,3,4,4,6,8,43,7,9,9,9,9,4]; const row=(c)=>c.map((v,i)=>v.padEnd(W[i])).join("");
  const G=(x)=>({text:x+"\n",options:{color:GRAY,breakLine:false}});
  const K=(x,b)=>({text:x+"\n",options:{color:INK,bold:!!b}});
  const lines=[
   G("##fileformat=VCFv4.1"),
   G("##FILTER=<ID=PASS,Description=\"All filters passed\">"),
   G("##fileDate=20150218"),
   G("##reference=ftp://ftp.1000genomes.ebi.ac.uk//vol1/ftp/technical/reference/phase2_reference_assembly_sequence/hs37d5.fa.gz"),
   G("##source=1000GenomesPhase3Pipeline"),
   G("##contig=<ID=1,assembly=b37,length=249250621>"),
   G("   ... (252 meta lines in total: contigs, then the ##INFO and ##FORMAT definitions)"),
   G("##INFO=<ID=AC,Number=A,Type=Integer,Description=\"Total number of alternate alleles in called genotypes\">"),
   G("##INFO=<ID=VT,Number=.,Type=String,Description=\"indicates what type of variant the line represents\">"),
   K(row(["#CHROM","POS","ID","REF","ALT","QUAL","FILTER","INFO","FORMAT","HG00096","HG00097","HG00099","HG00100"]),true),
   K(row(["22","16050075",".","A","G","100","PASS","AC=1;AF=0.000199681;AN=5008;...;VT=SNP","GT","0|0","0|0","0|0","0|0"])),
   K(row(["22","16050115",".","G","A","100","PASS","AC=32;AF=0.00638978;AN=5008;...;VT=SNP","GT","0|0","0|0","0|0","0|0"])),
   K(row(["22","16051249",".","T","C","100","PASS","AC=563;AF=0.11242;AN=5008;...;VT=SNP","GT","0|0","1|0","1|0","0|0"]))];
  lines[lines.length-1].options.breakLine=false;
  s.addShape(pres.shapes.RECTANGLE,{x:0.6,y:1.4,w:12.13,h:3.0,fill:{color:PALE},line:{color:"B8C0CE",width:1}});
  s.addText(lines,{x:0.8,y:1.55,w:11.7,h:3.4,fontFace:"Courier New",fontSize:11,margin:0,valign:"top",isTextBox:true,paraSpaceAfter:2});
  const notes=[["252 + 1","meta lines (##) plus one header line (#CHROM)"],["2,513","columns per data row: 9 fixed + 2,504 people"],["about 10 KB","per data row, so a text editor or Excel shows one very wide line"]];
  notes.forEach((nn,i)=>{ const x=0.6+i*4.1;
    txt(s,nn[0],{x,y:4.9,w:3.9,h:0.55,fontFace:"Cambria",fontSize:26,bold:true,color:BLUE});
    txt(s,nn[1],{x,y:5.5,w:3.9,h:0.8,fontSize:14});
  });
}

// 4 dataset
{
  const s = slide("Our dataset: 2,504 people from 26 populations, with 104 Japanese (JPT)", "Background",
   "Phase 3 of the 1000 Genomes Project, release 20130502, chromosome 22. The VCF carries genotypes; the panel file carries who belongs to which population.");
  const stats=[["2,504","people (sample columns)"],["26","populations"],["5","super-populations"],["104","JPT: Japanese in Tokyo"]];
  stats.forEach((st,i)=>{ const x=0.6+i*3.08;
    s.addShape(pres.shapes.RECTANGLE,{x,y:1.5,w:2.9,h:1.4,fill:{color:T.blue},line:{color:BLUE,width:1}});
    txt(s,st[0],{x:x,y:1.6,w:2.9,h:0.7,fontFace:"Cambria",fontSize:36,bold:true,color:BLUE,align:"center"});
    txt(s,st[1],{x:x,y:2.35,w:2.9,h:0.4,fontSize:13,align:"center"});
  });
  card(s,0.6,3.2,5.9,3.5,"File 1: the VCF","ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz\n\nContains: variants on chromosome 22 and the genotype of all 2,504 people.\n\nDoes not contain: which population each person belongs to.\n\nCompressed with bgzip, so it cannot be opened as plain text.",PURPLE,T.purple,{bs:13});
  card(s,6.83,3.2,5.9,3.5,"File 2: the sample panel","integrated_call_samples_v3.20130502.ALL.panel\n\nContains: sample ID, population (e.g. JPT), super-population (e.g. EAS), sex.\n\nUsed to pick the 104 JPT sample IDs; the same IDs are then looked up in the VCF columns.\n\nOne panel serves all chromosomes of this release, so it is downloaded once.",GREEN,T.green,{bs:13});
}

// 5 reading records
{
  const s = slide("Reading real records: one row is one variant, one column is one person", "Reading real data",
   "These are real records taken from the first part of the chr22 file (selected rows, not every consecutive row). The ID column is a dot because no rsID is assigned in this file. Colours group columns by role.");
  s.addImage({ path:fig("fig_vcf_top.png"), x:0.6, y:1.35, w:12.13, h:4.05, altText:"Annotated first records of the chr22 VCF with column groups" });
  card(s,0.6,5.55,3.9,1.3,"Locus","CHROM and POS give the exact place on the genome.",BLUE,T.blue,{bs:13});
  card(s,4.72,5.55,3.9,1.3,"Alleles","REF is the reference letter, ALT the changed one.",GREEN,T.green,{bs:13});
  card(s,8.83,5.55,3.9,1.3,"Genotypes","One cell per person: 0|0, 0|1, 1|0 or 1|1.",PURPLE,T.purple,{bs:13});
}

// 6 dictionary + INFO
{
  const s = slide("Column dictionary and the INFO field decoded", "Reading real data",
   "AC counts alternate alleles among 5,008 chromosomes (2,504 people times two). AF equals AC divided by AN. Rare means AF below 1 percent.");
  s.addImage({ path:fig("fig_vcf_bottom.png"), x:0.6, y:1.35, w:12.13, h:3.66, altText:"Column dictionary and decoded INFO keys" });
  card(s,0.6,5.2,3.9,1.65,"AC and AN","AC = how many copies of ALT are observed. AN = total copies examined (5,008).",AMBER,T.amber,{bs:13});
  card(s,4.72,5.2,3.9,1.65,"AF","AF = AC / AN, the allele frequency in the whole cohort.",AMBER,T.amber,{bs:13});
  card(s,8.83,5.2,3.9,1.65,"Rare variant","We call a variant rare when its frequency is below 1% (AF < 0.01).",RED,T.red,{bs:13});
}

// 7 genotype
{
  const s = slide("Reading a genotype: each person carries two copies of every position", "Reading real data",
   "A chromosome comes in two copies, one from each parent. 0 means the reference letter, 1 means the alternate. The pipe means phased, a slash would mean unphased.");
  const gts=[["0|0","Both copies reference","no variant",0,0,"0"],["0|1","One copy changed","carrier",0,1,"1"],["1|0","One copy changed","carrier",1,0,"1"],["1|1","Both copies changed","carrier",1,1,"1"]];
  gts.forEach((g,i)=>{ const x=0.6+i*3.08, carrier=g[5]==="1"; const col=carrier?PURPLE:GRAY, tint=carrier?T.purple:T.gray;
    s.addShape(pres.shapes.RECTANGLE,{x,y:1.5,w:2.9,h:3.0,fill:{color:tint},line:{color:col,width:1}});
    txt(s,g[0],{x,y:1.6,w:2.9,h:0.6,fontFace:"Courier New",fontSize:30,bold:true,color:col,align:"center"});
    [g[3],g[4]].forEach((v,j)=>{ const yy=2.45+j*0.6;
      txt(s,"copy "+(j+1),{x:x+0.2,y:yy-0.02,w:0.8,h:0.3,fontSize:11,color:GRAY});
      s.addShape(pres.shapes.RECTANGLE,{x:x+1.0,y:yy+0.08,w:1.7,h:0.1,fill:{color:"B8C0CE"},line:{color:"B8C0CE",width:0}});
      s.addShape(pres.shapes.OVAL,{x:x+1.7,y:yy,w:0.26,h:0.26,fill:{color:v?PURPLE:"FFFFFF"},line:{color:v?PURPLE:GRAY,width:1.25}});
    });
    txt(s,g[1],{x,y:3.7,w:2.9,h:0.35,fontSize:13,align:"center",bold:true});
    txt(s,"Carrier bit = "+g[5],{x,y:4.05,w:2.9,h:0.35,fontSize:13,align:"center",color:col,bold:true});
  });
  txt(s,"Filled circle = alternate allele (1). Empty circle = reference allele (0).",{x:0.6,y:4.6,w:12,h:0.3,fontSize:12,color:GRAY});
  card(s,0.6,5.05,5.9,1.8,"Two symbols","| means phased (we know which copy is which). / means unphased. Missing data is written .|.",BLUE,T.blue,{bs:13});
  card(s,6.83,5.05,5.9,1.8,"For our research","We simplify to one bit per position: 0|0 becomes 0, and 0|1, 1|0 or 1|1 become 1 (carrier of a rare variant).",PURPLE,T.purple,{bs:13});
}

// 8 rare chart
{
  const s = slide("Most variants are rare: about 90% have a frequency below 1%", "Reading real data",
   "Computed from the first 8,000 records of chr22 (7,761 biallelic SNPs). This is a sample of the file, not the whole chromosome, so use it as an illustration of the pattern.");
  const labels=["AC = 0","AC = 1 (singleton)","AF < 1%, AC >= 2","AF 1% to 5%","AF >= 5%"];
  s.addChart(pres.charts.BAR,[{name:"Biallelic SNPs",labels,values:[33,3397,3528,351,452]}],{
    x:0.6,y:1.4,w:7.6,h:5.3,barDir:"col",chartColors:[BLUE,PURPLE,PURPLE,GRAY,GRAY],
    showTitle:true,title:"Allele frequency classes (7,761 biallelic SNPs)",titleFontSize:14,titleColor:INK,titleFontFace:"+mn-lt",
    showValue:true,dataLabelPosition:"outEnd",dataLabelFontSize:12,dataLabelFontFace:"+mn-lt",dataLabelColor:INK,
    catAxisLabelFontSize:11,catAxisLabelFontFace:"+mn-lt",catAxisLabelColor:INK,valAxisLabelFontSize:11,valAxisLabelFontFace:"+mn-lt",valAxisLabelColor:GRAY,
    valGridLine:{color:"E1E5EC",size:0.5},catGridLine:{style:"none"},showLegend:false});
  txt(s,"89.65%",{x:8.6,y:1.5,w:4.1,h:0.8,fontFace:"Cambria",fontSize:44,bold:true,color:PURPLE});
  txt(s,"of these SNPs have AF < 1% (the three left bars).",{x:8.6,y:2.35,w:4.1,h:0.6,fontSize:14});
  txt(s,"43.77%",{x:8.6,y:3.25,w:4.1,h:0.8,fontFace:"Cambria",fontSize:44,bold:true,color:BLUE});
  txt(s,"are singletons: seen in only one of 5,008 chromosomes.",{x:8.6,y:4.1,w:4.1,h:0.6,fontSize:14});
  card(s,8.6,5.05,4.13,1.65,"Why this helps","Rare variants are few per person and informative, so they suit a sparse patient vector.",GREEN,T.green,{bs:13});
  txt(s,"Source: first 8,000 records of the chr22 file.",{x:0.6,y:6.72,w:7,h:0.25,fontSize:10,color:GRAY});
}

// 9 panel
{
  const s = slide("Population labels come from the panel file, not from the VCF", "Reading real data",
   "The VCF only has sample IDs. To find JPT people we look them up in the panel, then compute JPT allele frequency as AC_JPT divided by 208 (104 people times 2).");
  s.addImage({ path:fig("fig_panel_jpt.png"), x:2.0, y:1.3, w:9.33, h:4.4, altText:"Joining VCF sample IDs with the panel to derive JPT frequency" });
  card(s,0.6,5.85,12.13,1.0,"Key point","The VCF's EAS_AF refers to all 504 East Asians; JPT frequency must be computed from genotypes.",BLUE,T.blue,{hs:14,bs:13.5});
}

// 9b big picture
{
  const s = slide("The whole process in one picture: from VCF rows to a single yes/no bit", "Rare-disease matching",
   "Read left to right. Steps 1 to 4 happen inside each hospital: VCF rows are matched to the shared panel, turned into a bit vector and encrypted. The cloud computes on ciphertext only. The hospital committee decrypts jointly into secret shares, and an MPC step releases just one bit.");
  s.addImage({ path:fig("fig_process_flow.png"), x:1.47, y:1.4, w:10.4, h:5.37, altText:"Process flow from VCF to encrypted vector to one released bit" });
}

// 10 VCF -> vector
{
  const s = slide("From VCF to a patient vector: keep rare SNPs and turn genotypes into bits", "Rare-disease matching",
   "Step 0 of the pipeline. L is the number of selected rare variants (4096 or 8192). The count of ones is computed once and stored as |x_i|.");
  const steps=[["Select variants","Biallelic SNPs with MAF < 1%, plus planted ClinVar-style pathogenic signatures",BLUE,T.blue],["Match and read","Match each VCF row to the panel by CHROM, POS, REF, ALT; read its GT",GREEN,T.green],["Convert to bits","0|0 becomes 0; any copy of ALT becomes 1",AMBER,T.amber],["Count","|x| = number of ones, pre-computed",PURPLE,T.purple]];
  steps.forEach((st,i)=>{ const x=0.6+i*3.08;
    s.addShape(pres.shapes.RECTANGLE,{x,y:1.5,w:2.75,h:1.7,fill:{color:st[3]},line:{color:st[2],width:1}});
    txt(s,(i+1)+". "+st[0],{x:x+0.15,y:1.6,w:2.45,h:0.4,fontSize:15,bold:true,color:st[2]});
    txt(s,st[1],{x:x+0.15,y:2.05,w:2.45,h:1.1,fontSize:12.5});
    if(i<3) arrow(s,x+2.78,2.35,x+3.05);
  });
  txt(s,"Example: one patient vector (L shown as 16; real L = 4096 or 8192)",{x:0.6,y:3.6,w:12,h:0.35,fontSize:15,bold:true,color:BLUE});
  const bits=[0,0,0,1,0,0,0,0,0,1,0,0,0,0,1,0];
  bits.forEach((b,i)=>{ const x=0.6+i*0.55;
    s.addShape(pres.shapes.RECTANGLE,{x,y:4.1,w:0.5,h:0.6,fill:{color:b?PURPLE:"FFFFFF"},line:{color:b?PURPLE:"B8C0CE",width:1}});
    txt(s,String(b),{x,y:4.1,w:0.5,h:0.6,align:"center",valign:"middle",fontFace:"Courier New",fontSize:16,bold:true,color:b?"FFFFFF":GRAY});
  });
  txt(s,"|x| = 3",{x:9.7,y:4.2,w:3.0,h:0.6,fontSize:20,bold:true,color:PURPLE,fontFace:"Courier New"});
  card(s,0.6,5.1,6.0,1.75,"Ultra-sparse","About 99% of positions are 0. Two different patients still share almost all zeros, so zeros must not count as similarity.",RED,T.red,{bs:13});
  card(s,6.73,5.1,6.0,1.75,"Result","One short binary vector per patient. This vector, not the VCF, is the only thing that gets encrypted.",GREEN,T.green,{bs:13});
}

// 11a mapping example
{
  const s = slide("Step by step: CHROM, POS, REF, ALT choose the slot; GT fills it", "Rare-disease matching",
   "Toy example with real positions from the chr22 file; the genotypes of the patient are invented for illustration. The panel is the agreed list of L rare variants; each entry has a fixed slot number. The hospital matches each VCF row to a panel entry using CHROM, POS, REF and ALT, then writes the carrier bit of GT into that slot. After this step the coordinates are no longer needed and are not sent.");
  const H=(t)=>({text:t,options:{bold:true,color:"FFFFFF",fill:{color:BLUE},fontSize:12,align:"center",valign:"middle"}});
  const c=(t,o={})=>({text:t,options:Object.assign({fontSize:12,align:"center",valign:"middle"},o)});
  txt(s,"A. Shared panel (agreed in advance)",{x:0.6,y:1.4,w:4.6,h:0.35,fontSize:14,bold:true,color:BLUE});
  s.addTable([[H("Slot"),H("CHROM:POS"),H("REF > ALT")],
    [c("0"),c("22:16050075"),c("A > G")],[c("1"),c("22:16050115"),c("G > A")],[c("2"),c("22:16050922"),c("T > G")],[c("3"),c("22:16051075"),c("G > A")],[c("..."),c("..."),c("...")]],
    {x:0.6,y:1.8,w:4.6,colW:[0.9,2.2,1.5],rowH:0.4,border:{type:"solid",pt:0.75,color:"D5DAE3"},fontFace:"Calibri",color:INK});
  txt(s,"B. Patient's VCF rows (toy genotypes; stay in the hospital)",{x:5.6,y:1.4,w:7.1,h:0.35,fontSize:14,bold:true,color:BLUE});
  s.addTable([[H("CHROM"),H("POS"),H("REF"),H("ALT"),H("GT"),H("Panel slot"),H("Bit")],
    [c("22"),c("16050075"),c("A"),c("G"),c("0|0"),c("0"),c("0",{bold:true})],[c("22"),c("16050115"),c("G"),c("A"),c("0|0"),c("1"),c("0",{bold:true})],[c("22"),c("16050922"),c("T"),c("G"),c("0|1"),c("2"),c("1",{bold:true,color:BLUE})],[c("22"),c("16051075"),c("G"),c("A"),c("0|0"),c("3"),c("0",{bold:true})],[c("..."),c("..."),c("..."),c("..."),c("..."),c("..."),c("...")]],
    {x:5.6,y:1.8,w:7.13,colW:[0.9,1.3,0.8,0.8,0.9,1.43,1.0],rowH:0.4,border:{type:"solid",pt:0.75,color:"D5DAE3"},fontFace:"Calibri",color:INK});
  txt(s,"C. Vector x: slot i holds the bit of panel entry i",{x:0.6,y:4.4,w:6,h:0.35,fontSize:14,bold:true,color:BLUE});
  const bits=[0,0,1,0];
  bits.forEach((b,i)=>{ const x=0.6+i*0.7;
    s.addShape(pres.shapes.RECTANGLE,{x,y:4.85,w:0.6,h:0.55,fill:{color:b?BLUE:"FFFFFF"},line:{color:b?BLUE:"B8C0CE",width:1}});
    txt(s,String(b),{x,y:4.85,w:0.6,h:0.55,align:"center",valign:"middle",fontFace:"Courier New",fontSize:16,bold:true,color:b?"FFFFFF":GRAY});
    txt(s,"slot "+i,{x,y:5.42,w:0.7,h:0.25,fontSize:10,color:GRAY});
  });
  txt(s,"...",{x:3.45,y:4.85,w:0.6,h:0.55,fontSize:18,color:GRAY,valign:"middle"});
  arrow(s,4.2,5.12,5.3);
  pill(s,5.4,4.82,3.3,0.62,"Encrypt (BFV/BGV) + send",BLUE,"FFFFFF");
  txt(s,"Only this ciphertext leaves the hospital.",{x:8.9,y:4.9,w:3.8,h:0.5,fontSize:13,color:INK,bold:true,valign:"middle"});
  card(s,0.6,5.8,6.0,1.05,"Locate: CHROM + POS + REF + ALT","Decide which slot a row belongs to. Used once, locally; the slot number replaces the coordinates.",BLUE,PALE,{bs:12.5,hs:14});
  card(s,6.73,5.8,6.0,1.05,"Value: GT","Becomes the bit written in that slot. This is the only patient-specific content that is encrypted.",BLUE,PALE,{bs:12.5,hs:14});
}

// 11b field roles
{
  const s = slide("Which VCF fields are used for what, and what happens to each", "Rare-disease matching",
   "Needed to build the vector: CHROM, POS, REF, ALT (locate the slot) and GT (value). Optional fields help design or quality control. Ignored fields do not change similarity. Nothing from the VCF is sent as plain text; only the ciphertext leaves.");
  const H=(t)=>({text:t,options:{bold:true,color:"FFFFFF",fill:{color:BLUE},fontSize:13,valign:"middle"}});
  const R=(a,role,what,out,strong)=>[{text:a,options:{bold:true,fontSize:12}},{text:role,options:Object.assign({bold:true,color:strong?BLUE:GRAY,fontSize:12,align:"center"},strong?{fill:{color:"DCE8F5"}}:{})},{text:what,options:{fontSize:12}},{text:out,options:{fontSize:12,bold:true,align:"center",color:strong?BLUE:GRAY}}];
  const rows=[[H("VCF field"),H("Role"),H("What happens to it (inside the hospital)"),H("What leaves")],
   R("CHROM + POS + REF + ALT","LOCATE","Matched to the shared panel; gives the slot number of the variant","Nothing as text; the slot number only fixes where the bit sits",true),
   R("GT (genotype)","VALUE","Converted to a carrier bit (0 or 1) and written in the slot","Encrypted bit inside the ciphertext",true),
   R("INFO: AF / EAS_AF","OPTIONAL","Design time: choose rare variants (< 1%) for the panel","Nothing"),
   R("ID (rsID)","OPTIONAL","Label for annotation (e.g. ClinVar); empty in this file","Nothing"),
   R("QUAL, FILTER","OPTIONAL","Quality control before building vectors","Nothing"),
   R("INFO: DP, AA, other keys","IGNORED","Does not change similarity","Nothing"),
   R("Phase (| vs /), ## meta lines","IGNORED","Matching needs only presence of the ALT allele","Nothing")];
  s.addTable(rows,{x:0.6,y:1.4,w:12.13,colW:[2.9,1.3,4.93,3.0],rowH:[0.4,0.7,0.7,0.62,0.62,0.62,0.62,0.62],border:{type:"solid",pt:0.75,color:"D5DAE3"},fontFace:"Calibri",color:INK,valign:"middle",margin:[0.04,0.1,0.04,0.1]});
  txt(s,"The panel (list of L variants) is shared in advance; a patient's own variant coordinates are never sent.",{x:0.6,y:6.4,w:12.1,h:0.4,fontSize:12.5,color:GRAY});
}

// 12 why not all
{
  const s = slide("Why share only a few fields, and never the whole VCF", "Rare-disease matching",
   "A VCF is an almost complete record of a person's genome. Sending less is both safer and faster, and the method needs nothing more than the carrier bits.");
  const w=3.9,h=2.35;
  const cs=[["1. Privacy","The full VCF identifies a person and also reveals relatives and disease risk.",RED,T.red],
   ["2. Rare variants identify","Rare changes are nearly unique; neighbouring variants are correlated (LD), so hidden values can be inferred.",RED,T.red],
   ["3. Common variants add no signal","Most people share them, so they do not separate patients with different diseases.",AMBER,T.amber],
   ["4. Encrypted capacity is limited","One ciphertext holds 4,096 or 8,192 slots, so we must send a short vector, not millions of rows.",BLUE,T.blue],
   ["5. Speed and cost","Fewer fields means fewer ciphertexts, less network traffic, and low-depth computation.",BLUE,T.blue]];
  cs.forEach((c,i)=>{ const col=i%3,row=Math.floor(i/3); card(s,0.6+col*(w+0.215),1.45+row*(h+0.2),w,h,c[0],c[1],c[2],c[3],{bs:13.5}); });
  s.addShape(pres.shapes.RECTANGLE,{x:8.9,y:4.0,w:3.83,h:2.35,fill:{color:BLUE},line:{color:BLUE,width:0}});
  txt(s,"Principle",{x:9.15,y:4.15,w:3.4,h:0.4,fontSize:15,bold:true,color:"CADCFC"});
  txt(s,"Share the minimum needed to answer one question: is this patient similar enough?",{x:9.15,y:4.65,w:3.4,h:1.6,fontSize:16,color:"FFFFFF"});
}

// 13 Jaccard
{
  const s = slide("Similarity counts shared rare variants only, with no division needed", "Rare-disease matching",
   "Hamming distance grows with how many variants a patient carries, so a patient who shares nothing can look closer than one who shares a lot. Jaccard divides the overlap by the union. Cross-multiplication removes the division, which encrypted integer arithmetic cannot do.");
  card(s,0.6,1.45,6.0,2.1,"Jaccard similarity","J(q, x) = <q, x> / ( |q| + |x| - <q, x> )\n\n<q, x> = rare variants both have\n|q|, |x| = rare variants of each patient",BLUE,T.blue,{bs:14});
  card(s,6.73,1.45,6.0,2.1,"Division-free test  J >= a/b","Z = (a + b) * <q, x>  -  a * ( |q| + |x| )\n\nMatch if Z >= 0.\nOnly one multiplication layer is needed.",PURPLE,T.purple,{bs:14});
  const H=(t)=>({text:t,options:{bold:true,color:"FFFFFF",fill:{color:BLUE},fontSize:13,align:"center"}});
  const c=(t,o={})=>({text:t,options:Object.assign({fontSize:13,align:"center"},o)});
  s.addTable([[H("Example (threshold a/b = 1/2)"),H("<q, x>"),H("|q|"),H("|x|"),H("J"),H("Z"),H("Result")],
    [c("Patient A",{align:"left",bold:true}),c("2"),c("3"),c("3"),c("0.50"),c("3*2 - 1*6 = 0"),c("Match",{bold:true,color:OK})],
    [c("Patient B",{align:"left",bold:true}),c("1"),c("3"),c("4"),c("0.17"),c("3*1 - 1*7 = -4"),c("No match",{bold:true,color:BAD})]],
    {x:0.6,y:3.8,w:12.13,colW:[3.4,1.2,1.0,1.0,1.2,2.6,1.73],rowH:[0.42,0.45,0.45],border:{type:"solid",pt:0.75,color:"D5DAE3"},fontFace:"Calibri",color:INK,valign:"middle"});
  card(s,0.6,5.5,12.13,1.35,"Consequence for what we send","Z needs |x| as well as the overlap, so each hospital also encrypts the single number |x| per patient. Why not Hamming: distance = |q| + |x| - 2<q, x>. Query with 20 variants: a patient with 5 unshared variants gets distance 25, one sharing 15 of 60 gets 50 (J = 0.23), so Hamming ranks the unrelated patient closer.",GREEN,T.green,{bs:13.5});
}

// 14 flow
{
  const s = slide("What travels where: encrypted vectors out, a single yes/no bit back", "Rare-disease matching",
   "The cloud computes on ciphertext and cannot read it. The decryption key is split among the hospitals (3-of-3). Noise flooding hides the real score; the MPC step reveals only the sign bit.");
  const bx=[["Hospitals H1, H2, H3","Keep raw VCF.\nSend encrypted x and |x|.",GREEN,T.green],["Cloud server","Computes overlap and Z on ciphertext.\nSees no plaintext.",GRAY,T.gray],["Hospital committee","Joint decryption into secret shares (with added noise); MPC extracts the sign.",PURPLE,T.purple],["Querying hospital","Receives only b = 1 (similar) or 0.",BLUE,T.blue]];
  bx.forEach((b,i)=>{ const x=0.6+i*3.08;
    s.addShape(pres.shapes.RECTANGLE,{x,y:1.6,w:2.75,h:2.3,fill:{color:b[3]},line:{color:b[2],width:1}});
    txt(s,b[0],{x:x+0.15,y:1.7,w:2.45,h:0.6,fontSize:15,bold:true,color:b[2]});
    txt(s,b[1],{x:x+0.15,y:2.35,w:2.45,h:1.5,fontSize:12.5});
    if(i<3) arrow(s,x+2.78,2.75,x+3.05);
  });
  const lab=["encrypted vectors","ciphertext scores","1 bit"];
  lab.forEach((l,i)=>{ txt(s,l,{x:0.6+i*3.08+2.0,y:3.95,w:2.3,h:0.3,fontSize:11,color:GRAY,italic:true,align:"center"}); });
  card(s,0.6,4.5,4.0,1.9,"Never leaves a hospital","Raw VCF, genotype matrix, patient identity, plaintext vectors.",RED,T.red,{bs:13.5});
  card(s,4.67,4.5,4.0,1.9,"Never decrypted","The overlap <q, x> and the score Z. They exist only as ciphertext or as secret shares.",AMBER,T.amber,{bs:13.5});
  card(s,8.73,4.5,4.0,1.9,"Released","One bit per decision, with a query budget B to limit repeated probing.",GREEN,T.green,{bs:13.5});
}

// 15 classification
{
  const s = slide("Data classification: what stays local, what is encrypted, what is public", "Rare-disease matching",
   "The variant panel is a design choice: it reveals which variants are in scope but not who carries them. This should be stated explicitly in the paper.");
  const H=(t)=>({text:t,options:{bold:true,color:"FFFFFF",fill:{color:BLUE},fontSize:13,valign:"middle"}});
  const R=(a,b,st,col,tint)=>[{text:a,options:{fontSize:12.5,bold:true}},{text:b,options:{fontSize:12.5}},{text:st,options:{fontSize:12.5,bold:true,color:BLUE,align:"center"}}];
  s.addTable([[H("Item"),H("What it is"),H("Status")],
   R("Raw VCF (CHROM, POS, REF, ALT, GT, ...)","Full records; coordinates are turned into slot numbers locally","Local only",RED,T.red),
   R("x_i and |x_i|","Patient bit vector (slot i = panel entry i) and its count","Encrypted (BFV/BGV)",GREEN,T.green),
   R("q and |q|","Query patient's vector and count","Encrypted",GREEN,T.green),
   R("Panel (L variants, slot order)","Which variant each slot stands for; no patient data","Agreed in advance, shared",AMBER,T.amber),
   R("Threshold a/b, parameters","Similarity cut-off, scheme settings","Public",BLUE,T.blue),
   R("Secret key","Needed to decrypt","Split among hospitals",PURPLE,T.purple),
   R("<q, x_i> and Z_i","Overlap and score","Never decrypted",RED,T.red),
   R("b_i","Match yes/no","Released (1 bit, within budget B)",GREEN,T.green)],
   {x:0.6,y:1.4,w:12.13,colW:[3.2,5.2,3.73],rowH:[0.4,0.58,0.58,0.58,0.58,0.58,0.58,0.58,0.58],border:{type:"solid",pt:0.75,color:"D5DAE3"},fontFace:"Calibri",color:INK,valign:"middle",margin:[0.04,0.1,0.04,0.1]});
}

// 16 tools
{
  const s = slide("Practical rules and tools for working with VCF files", "Practice",
   "Typical commands: bcftools view -i 'INFO/AF<0.01' file.vcf.gz, bcftools query -f '%CHROM %POS[ %GT]'. Always keep the index file next to the bgzip file.");
  card(s,0.6,1.45,5.9,2.5,"Do","Keep the file compressed (bgzip) with its .tbi index.\nUse tools that stream the file.\nCheck sample IDs against the panel.\nRecord the release version (v5b).",GREEN,T.green,{bs:13.5});
  card(s,6.83,1.45,5.9,2.5,"Avoid","Opening the file in Excel or Word: it is millions of rows by 2,504 columns.\nDecompressing everything to disk.\nMixing reference builds (b37 vs b38).",RED,T.red,{bs:13.5});
  const H=(t)=>({text:t,options:{bold:true,color:"FFFFFF",fill:{color:BLUE},fontSize:13}});
  s.addTable([[H("Tool"),H("Use")],
    [{text:"bcftools",options:{bold:true}},"Filter, query, and extract fields from VCF"],
    [{text:"PLINK",options:{bold:true}},"Allele frequencies, population statistics"],
    [{text:"cyvcf2 / pysam",options:{bold:true}},"Read VCF from Python scripts"],
    [{text:"VEP / GATK",options:{bold:true}},"Annotation and variant calling (upstream, not in our pipeline)"]],
    {x:0.6,y:4.25,w:12.13,colW:[3.0,9.13],rowH:[0.38,0.5,0.5,0.5,0.5],border:{type:"solid",pt:0.75,color:"D5DAE3"},fontSize:13,fontFace:"Calibri",color:INK,valign:"middle",margin:[0.04,0.1,0.04,0.1]});
}

// 17 summary
{
  const s = slide("Summary and next steps", "Practice",
   "Close by restating that only the carrier bits and counts are needed, and that these leave the hospital only in encrypted form.");
  const pts=[["VCF = list of differences","Rows are variants, columns are people, GT cells are genotypes."],["Rare variants are the signal","About 90% of variants are below 1% frequency; zeros carry no information."],["Only a few fields are needed","CHROM, POS, REF, ALT and GT become x and |x|; everything else stays out."],["Only a bit is released","Vectors travel encrypted; the result is one match bit."]];
  pts.forEach((p,i)=>{ const y=1.45+i*0.98;
    s.addShape(pres.shapes.OVAL,{x:0.6,y:y+0.05,w:0.6,h:0.6,fill:{color:BLUE},line:{color:BLUE,width:0}});
    txt(s,String(i+1),{x:0.6,y:y+0.05,w:0.6,h:0.6,align:"center",valign:"middle",fontSize:18,bold:true,color:"FFFFFF"});
    txt(s,p[0],{x:1.45,y:y,w:5.4,h:0.4,fontSize:16,bold:true,color:BLUE});
    txt(s,p[1],{x:1.45,y:y+0.4,w:5.4,h:0.5,fontSize:13});
  });
  card(s,7.3,1.45,5.43,3.9,"Next steps","Build the JPT rare-variant vectors from chr22.\nDecide the variant list shared across hospitals.\nBenchmark BFV inner product versus MP-SPDZ.",PURPLE,T.purple,{bs:14});
}

(async()=>{ await pres.writeFile({fileName:OUT}); await applyTheme(OUT,THEME); console.log("ok"); })();
