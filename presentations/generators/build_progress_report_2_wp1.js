// Builds presentations/progress_report/Progress_Report_2_v5_2026-11-24.pptx
// v5 (2026-11-24): fixes 1-4 of internal_review/reviews/review_PR2_v4_v1_2026-11-24.md (gnomAD row: correlation is not a
// bias test, separate not-found / non-PASS / usable denominators, |x_i| difference not causal, exact-match / overlap / licence
// limits, review status, decision on loci without a usable reference, historical log labels on slide 26) + C1 overhead wording.
// v4 (2026-11-24): fixes 1-5 of internal_review/reviews/review_PR2c_v1_2026-11-24.md (folded A1/A2 filters + carrier
// orientation, provenance/replication wording, MAC units, budget vs metadata, one-ciphertext scope) + gnomAD sensitivity row
// (experiments/results/maf_external_reference_REAL_2026-11-24/, not yet reviewed).
// v3 (2026-11-24): REV3 fixes 1-6 (internal_review/reviews/review_PR2_deck_v1_2026-11-24.md) + MAF validation slide
// (experiments/results/maf_validation_REAL_2026-11-24/maf_validation_REAL.md).
// WP1 progress report: rare-variant (MAF) measurement on real 1000 Genomes chr22 v5b.
// All numbers come from experiments/results/wp1_maf_REAL_2026-11-15/vcf_{jpt,eas,all}_filter_measure.md/.csv (repeat 0 = .md table; ranges over 5 repeats from .csv).
// Setup once:  cd presentations/generators && npm install
// Run:         node presentations/generators/build_progress_report_2_wp1.js
// Env: DECK_OUT=<file.pptx> writes elsewhere; PPTX_THEME_JS=<path> overrides the theme helper.
// For a new version, bump _vN_<date> in OUT (CLAUDE.md §5D) instead of overwriting.
const path = require("path");
const os = require("os");
const fs = require("fs");
process.env.NODE_PATH = [path.join(__dirname, "node_modules"), process.env.NODE_PATH || ""].filter(Boolean).join(path.delimiter);
require("module").Module._initPaths();
const pptxgen = require("pptxgenjs");

const ROOT = path.join(__dirname, "..", "..");
const OUT = process.env.DECK_OUT || path.join(ROOT, "presentations", "progress_report", "Progress_Report_2_v5_2026-11-24.pptx");
const PROC = path.join(ROOT, "experiments", "figures", "process_log_2026-11-15");
const proc = (n) => path.join(PROC, n);
const PROC2 = path.join(ROOT, "experiments", "figures", "process_log_2026-11-24");

const THEME_JS = process.env.PPTX_THEME_JS || path.join(os.homedir(), ".claude", "skills", "synced",
  "2e932cb3-d906-47d3-9a05-87ec0253307b_636ac387-3e13-402a-bd8d-8e453e1b3935", "pptx", "scripts", "apply_theme.js");
if (!fs.existsSync(THEME_JS)) { console.error("Theme helper not found: " + THEME_JS); process.exit(1); }
const { applyTheme } = require(THEME_JS);

const THEME = { name: "VCF Academic", headFontFace: "Cambria", bodyFontFace: "Calibri",
  colors: { dk1:"1A2238", lt1:"FFFFFF", dk2:"0C447C", lt2:"F3F5F9", accent1:"0C447C", accent2:"4F7F2A",
    accent3:"B7791F", accent4:"3C3489", accent5:"6B7280", accent6:"B3261E", hlink:"0C447C", folHlink:"3C3489" } };

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.theme = { headFontFace: "Cambria", bodyFontFace: "Calibri" };
pres.title = "WP1 - Rare-variant measurement on 1000 Genomes chr22";
pres.author = "Vipkas Al Hadid Firdaus";

const BLUE = "0C447C", GRAY = "6B7280", INK = "1A2238", PALE = "F4F6FA", LINE = "D5DAE3";
const GREEN = "4F7F2A", AMBER = "B7791F", RED = "B3261E";

pres.defineSlideMaster({ title: "TITLE", background: { color: BLUE } });
pres.defineSlideMaster({ title: "CONTENT", background: { color: "FFFFFF" },
  objects: [
    { line: { x: 0.6, y: 7.0, w: 12.13, h: 0, line: { color: LINE, width: 0.75 } } },
    { text: { text: "WP1 Progress Report  |  Real 1000 Genomes chr22 v5b (REAL data)", options: { x: 0.6, y: 7.05, w: 9, h: 0.3, fontSize: 10, color: GRAY, fontFace: "Calibri", margin: 0, isTextBox: true } } },
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.3, w: 12.13, h: 0.9, fontFace: "Cambria", fontSize: 26, bold: true, color: BLUE, valign: "middle", align: "left", margin: 0 }, text: "" } },
  ],
  slideNumber: { x: 12.2, y: 7.05, w: 0.53, h: 0.3, fontSize: 10, color: GRAY, fontFace: "Calibri", align: "right" } });

const seen = new Set();
function sec(x) { if (!seen.has(x)) { seen.add(x); pres.addSection({ title: x }); } }
function slide(title, section, notes) {
  sec(section);
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
  s.addText(title, { placeholder: "title" });
  if (notes) s.addNotes(notes);
  return s;
}
function txt(s, text, o) { s.addText(text, Object.assign({ fontFace: "Calibri", fontSize: 14, color: INK, margin: 0, valign: "top", isTextBox: true }, o)); }
function card(s, x, y, w, h, head, body, col, o = {}) {
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color: PALE }, line: { color: col, width: 1 } });
  s.addShape(pres.shapes.RECTANGLE, { x, y, w: 0.08, h, fill: { color: col }, line: { color: col, width: 0 } });
  txt(s, head, { x: x + 0.25, y: y + 0.12, w: w - 0.4, h: 0.4, fontSize: o.hs || 15, bold: true, color: col });
  txt(s, body, { x: x + 0.25, y: y + 0.55, w: w - 0.4, h: h - 0.65, fontSize: o.bs || 14 });
}
function bullets(items, size = 16) {
  return items.map((t) => ({ text: t, options: { bullet: { indent: 18 }, paraSpaceAfter: 8, fontSize: size } }));
}
const TBL_HEAD = (t) => ({ text: t, options: { bold: true, color: "FFFFFF", fill: { color: BLUE }, fontSize: 12, align: "center", valign: "middle" } });
const TBL = (t, o = {}) => ({ text: t, options: Object.assign({ fontSize: 12, color: INK, align: "center", valign: "middle" }, o) });

// ---------- 1. Title ----------
{
  sec("Introduction");
  const s = pres.addSlide({ masterName: "TITLE", sectionTitle: "Introduction" });
  txt(s, "Defining “rare” on real data", { x: 0.9, y: 1.9, w: 11.5, h: 1.0, fontFace: "Cambria", fontSize: 44, bold: true, color: "FFFFFF" });
  txt(s, "Progress report 2 · WP1: rare-variant (MAF < 1%) measurement on 1000 Genomes Phase 3, chromosome 22 (v5b)", { x: 0.9, y: 3.0, w: 11.2, h: 1.0, fontSize: 20, color: "CADCFC" });
  s.addShape(pres.shapes.LINE, { x: 0.9, y: 4.4, w: 2.0, h: 0, line: { color: "CADCFC", width: 1.5 } });
  txt(s, "Vipkas Al Hadid Firdaus\nGraduate School of Environmental, Life, Natural Science and Technology, Okayama University\n24 November 2026 (v5)", { x: 0.9, y: 4.65, w: 11, h: 1.3, fontSize: 15, color: "FFFFFF" });
  s.addNotes("WP1 result: a measured definition of rare variants on the real VCF, and one decision for the supervisor.");
}

// ---------- 2. Why WP1 ----------
{
  const s = slide("Why WP1: fix what “rare” means before benchmarking", "Motivation",
    "Encryption benchmarks depend on how many carriers each patient has. Measure that first on real data.");
  card(s, 0.6, 1.4, 3.85, 3.0, "1  Definition", "In 104 people (208 haplotypes), MAF < 1% means at most 2 copies. It can be computed, but the resolution is coarse. A larger reference set helps.", BLUE);
  card(s, 4.74, 1.4, 3.85, 3.0, "2  Guards", "Guard 1 needs 1 ≤ |q| and 1 ≤ |x_i| (queries and indexed records). Guard 2 needs the plain modulus t to hold every signed Z_i: it depends on the weights AND on a, b of τ = a/b.", BLUE);
  card(s, 8.88, 1.4, 3.85, 3.0, "3  Decision", "Choose the filter and the panel rule L. Those choices set the vector sizes for every later benchmark (C1, J1). A decision is needed before WP4 and WP7.", AMBER);
}

// ---------- 3. Data ----------
{
  const s = slide("Data: 1000 Genomes Phase 3, chromosome 22 (v5b)", "Data",
    "Same VCF for all tiers. JPT is contained in EAS, so the EAS run is a sensitivity test, not an independent replication.");
  const rows = [
    [TBL_HEAD("Item"), TBL_HEAD("Value")],
    [TBL("File"), TBL("ALL.chr22.phase3_shapeit2_mvncall_integrated_v5b.20130502.genotypes.vcf.gz", { align: "left" })],
    [TBL("Size / checksum"), TBL("205,612,353 B  ·  MD5 afdf383a… (index cc305093…)", { align: "left" })],
    [TBL("Reference / format"), TBL("GRCh37, VCF v4.1, 2,504 samples", { align: "left" })],
    [TBL("Records read"), TBL("1,103,547  →  1,055,454 biallelic SNPs", { align: "left" })],
    [TBL("Tiers (sample panel)"), TBL("JPT 104  ·  EAS 504 (JPT + CHB + CHS + CDX + KHV)  ·  ALL 2,504", { align: "left" })],
    [TBL("Role of each tier"), TBL("JPT: C1 cohort. EAS: sensitivity to a larger reference. ALL: planned 3-hospital split (Year 1, J1).", { align: "left" })],
  ];
  s.addTable(rows, { x: 0.6, y: 1.4, w: 12.13, colW: [3.0, 9.13], border: { type: "solid", color: LINE, pt: 0.75 }, rowH: 0.55, fontFace: "Calibri" });
  txt(s, "Source: WP1 measurement on the VCF above, run 2026-11-15 (numbers REAL).", { x: 0.6, y: 6.2, w: 12, h: 0.4, fontSize: 12, color: GRAY });
}

// ---------- 4. Pipeline and filters ----------
{
  const s = slide("Pipeline: four candidate rules for “rare”", "Method",
    "Pool = SNPs passing the rule within each tier. A random panel of L variants is then drawn from the pool, 5 times, seed 42.");
  const steps = [["1,055,454", "biallelic SNPs"], ["155,475 / 304,669 / 1,051,673", "polymorphic in JPT / EAS / ALL"], ["4 filters", "pool per tier, see table"], ["L ∈ {4096, 8192}", "random panel from pool"], ["0 / 1 carrier", "1 = carries the minor allele of the filter's reference"]];
  const bw = 2.25, gap = 0.22;
  steps.forEach((st, i) => {
    const x = 0.6 + i * (bw + gap);
    s.addShape(pres.shapes.RECTANGLE, { x, y: 1.4, w: bw, h: 1.45, fill: { color: PALE }, line: { color: BLUE, width: 1 } });
    txt(s, st[0], { x: x + 0.1, y: 1.5, w: bw - 0.2, h: 0.65, fontSize: 14, bold: true, color: BLUE, align: "center", valign: "middle" });
    txt(s, st[1], { x: x + 0.1, y: 2.2, w: bw - 0.2, h: 0.55, fontSize: 11, color: GRAY, align: "center", valign: "middle" });
    if (i < steps.length - 1) s.addShape(pres.shapes.LINE, { x: x + bw + 0.02, y: 2.12, w: gap - 0.04, h: 0, line: { color: GRAY, width: 1.5, endArrowType: "triangle" } });
  });
  const rows = [
    [TBL_HEAD("Filter"), TBL_HEAD("Rule"), TBL_HEAD("Pool JPT"), TBL_HEAD("Pool EAS"), TBL_HEAD("Pool ALL")],
    [TBL("A1  EAS_AF"), TBL("min(EAS_AF, 1 − EAS_AF) < 0.01 (INFO; 504 EAS of this VCF)", { align: "left" }), TBL("51,673"), TBL("198,241"), TBL("945,245")],
    [TBL("A2  global AF"), TBL("min(AF, 1 − AF) < 0.01 (INFO; 2,504 samples of this VCF)", { align: "left" }), TBL("56,571"), TBL("190,983"), TBL("880,724")],
    [TBL("B   in-sample"), TBL("minor allele freq. in tier < 0.01", { align: "left" }), TBL("51,056"), TBL("198,241"), TBL("880,724")],
    [TBL("C   in-sample"), TBL("minor allele freq. in tier ≤ 0.02", { align: "left" }), TBL("62,261"), TBL("210,808"), TBL("917,634")],
  ];
  s.addTable(rows, { x: 0.6, y: 3.3, w: 12.13, colW: [2.2, 4.53, 1.8, 1.8, 1.8], border: { type: "solid", color: LINE, pt: 0.75 }, rowH: 0.5, fontFace: "Calibri" });
  txt(s, "All filters: the locus must be polymorphic in the tier; frequencies are folded, min(f, 1 − f). If the minor allele is REF, 0/0 and 0/1 → 1 and 1/1 → 0. A1 = B in EAS and A2 = B in ALL, locus by locus: consistent with INFO computed from the same samples (slide 9), so not an independent reference.", { x: 0.6, y: 5.85, w: 12.13, h: 0.9, fontSize: 12, color: INK });
}

// ---------- 5. Chart ----------
{
  const s = slide("Median active variants |x_i| per filter, tier and panel size", "Results",
    "Medians from repeat 0 (REAL). Weight roughly doubles from L = 4096 to 8192. Tiers differ because the pools differ, not because of patient count.");
  const cats = ["A1 EAS_AF", "A2 global", "B in-sample", "C in-sample"];
  const chartOpts = (title) => ({
    x: 0, y: 0, w: 6.0, h: 4.6, barDir: "col", barGrouping: "clustered",
    chartColors: [BLUE, GREEN, AMBER], showValue: true, dataLabelFormatCode: "#,##0.#", dataLabelFontSize: 10, dataLabelColor: INK,
    showLegend: true, legendPos: "b", legendFontSize: 12, legendFontFace: "Calibri",
    catAxisLabelFontSize: 11, valAxisLabelFontSize: 10, valAxisMaxVal: 180, valAxisMinVal: 0,
    valGridLine: { color: "E5E7EB", size: 0.5 }, showTitle: true, title, titleFontSize: 14, titleColor: INK,
    catAxisLabelColor: INK, valAxisLabelColor: GRAY,
  });
  const jpt4 = [60.5, 85.0, 47.0, 62.5], eas4 = [16.0, 24.0, 16.0, 21.0], all4 = [16.0, 6.0, 6.0, 8.0];
  const jpt8 = [125.0, 166.0, 97.0, 127.0], eas8 = [32.0, 47.0, 31.0, 44.0], all8 = [35.0, 12.0, 13.0, 16.0];
  const series = (a, b, c) => [
    { name: "JPT (N=104)", labels: cats, values: a },
    { name: "EAS (N=504)", labels: cats, values: b },
    { name: "ALL (N=2,504)", labels: cats, values: c },
  ];
  s.addChart(pres.charts.BAR, series(jpt4, eas4, all4), Object.assign(chartOpts("L = 4096"), { x: 0.6, y: 1.35, w: 5.9, h: 4.9 }));
  s.addChart(pres.charts.BAR, series(jpt8, eas8, all8), Object.assign(chartOpts("L = 8192"), { x: 6.83, y: 1.35, w: 5.9, h: 4.9, valAxisMaxVal: 180 }));
  txt(s, "Medians (REAL, repeat 0): JPT 47–166, all tiers 6–166. Guard 1 needs |x_i| ≥ 1; w_max = 500 bounds the weights. Full min–max on the next slide.", { x: 0.6, y: 6.35, w: 12.13, h: 0.5, fontSize: 12, color: GRAY });
}

// ---------- 6. Full table ----------
{
  const s = slide("Full numbers: min–max of |x_i| and empty records", "Results",
    "Min–max and empty counts from repeat 0. Empty ranges are over the 5 repeats (CSV).");
  const H = (t) => TBL_HEAD(t);
  const rr = (filt, tier, a, b, c, d) => [TBL(filt, { align: "left" }), TBL(tier), TBL(a), TBL(b), TBL(c), TBL(d)];
  const rows = [
    [H("Filter"), H("Tier"), H("L = 4096: median (min–max)"), H("L = 8192: median (min–max)"), H("Empty L=4096 (5 repeats)"), H("Empty L=8192 (5 repeats)")],
    rr("A1 EAS_AF", "JPT", "60.5 (40–92)", "125 (76–172)", "0", "0"),
    rr("A1 EAS_AF", "EAS", "16 (4–41)", "32 (11–77)", "0", "0"),
    rr("A1 EAS_AF", "ALL", "16 (0–89)", "35 (0–164)", "20 (20–26)", "2 (1–2)"),
    rr("A2 global AF", "JPT", "85 (53–121)", "166 (110–238)", "0", "0"),
    rr("A2 global AF", "EAS", "24 (6–44)", "47 (23–68)", "0", "0"),
    rr("A2 global AF", "ALL", "6 (0–33)", "12 (0–55)", "17 (8–17)", "1 (0–1)"),
    rr("B in-sample <1%", "JPT", "47 (24–81)", "97 (59–154)", "0", "0"),
    rr("B in-sample <1%", "EAS", "16 (4–35)", "31 (5–76)", "0", "0"),
    rr("B in-sample <1%", "ALL", "6 (0–34)", "13 (1–52)", "20 (7–24)", "0 (0–1)"),
    rr("C in-sample ≤2%", "JPT", "62.5 (37–95)", "127 (81–199)", "0", "0"),
    rr("C in-sample ≤2%", "EAS", "21 (7–44)", "44 (12–94)", "0", "0"),
    rr("C in-sample ≤2%", "ALL", "8 (0–48)", "16 (1–85)", "1 (0–2)", "0"),
  ];
  s.addTable(rows, { x: 0.6, y: 1.3, w: 12.13, colW: [2.3, 1.1, 2.9, 2.9, 1.46, 1.47], border: { type: "solid", color: LINE, pt: 0.75 }, rowH: 0.36, fontFace: "Calibri" });
  txt(s, "Maximum |x_i| across all runs = 238 (JPT, A2, L = 8192), below w_max = 500. This holds for the tested random panels only; |q| is not yet measured.", { x: 0.6, y: 6.6, w: 12.13, h: 0.35, fontSize: 12, color: INK });
}

// ---------- 7. Guards ----------
{
  const s = slide("Guards 1 and 2 on real data", "Results",
    "Guard 1: queries and indexed records must have at least one variant. Only ALL produces empty records. Guard 2 is a condition on the weights AND on a, b of tau; the WP1 weights alone do not prove it. The '0 mismatches' of the encrypted run is a target, not a result.");
  card(s, 0.6, 1.4, 5.9, 5.3, "Guard 1: non-empty vectors", "Empty records occur only in ALL, not in JPT or EAS (C1 tiers).\n\nALL, L = 4096: 20 (A1), 17 (A2), 20 (B), 1 (C) empty records at repeat 0; 0–26 over 5 repeats.\n\nALL, L = 8192: 2, 1, 0, 0 at repeat 0; 0–2 over 5 repeats.\n\nProposal: drop only the empty records (|x_i| = 0) from the ALL index. Queries also need |q| ≥ 1.", AMBER, { bs: 14 });
  card(s, 6.83, 1.4, 5.9, 5.3, "Guard 2: plaintext modulus t", "Conditions: |q|, |x_i| ≤ w and τ = a/b reduced, with a bounded denominator. Then\n−2aw ≤ Z_i ≤ (b−a)w.\nCheck: max(2aw, (b−a)w) ≤ (t−1)/2.\n\nτ = 1/20, w = 500 → [−1,000; 9,500]: fits t = 65,537 (limit 32,768).\nτ = 1/100, w = 500 → max 49,500: fails for t = 65,537.\nτ = 999/1000 → min −999,000: fails even for t = 1,032,193 (limit 516,096).\n\nWP1 shows record weights ≤ 238 for these panels only. Re-check after the panel and spike-in are fixed, and for every τ used.", BLUE, { bs: 13 });
}

// ---------- 8. Finding ----------
{
  const s = slide("Finding: two filters coincide, and the panel rule drives weight", "Findings",
    "EAS A1 and B select the same loci; ALL A2 and B select the same loci. Checked locus by locus on 24 Nov (next slide). Likely cause: the INFO frequencies match counts from the same samples, so A1/A2 are not independent references for EAS and ALL.");
  card(s, 0.6, 1.4, 5.9, 2.4, "A1 = B in EAS (same loci)", "198,241 loci in both pools, 0 differ (locus lists compared). Medians 16 / 32 (A1) and 16 / 31 (B): the panels are drawn separately. EAS_AF matches the frequency in the same 504 samples.", BLUE, { bs: 14 });
  card(s, 6.83, 1.4, 5.9, 2.4, "A2 = B in ALL (same loci)", "880,724 loci in both pools, 0 differ (locus lists compared). Medians 6 / 12 (A2) and 6 / 13 (B). The global AF matches the frequency in the same 2,504 samples.", BLUE, { bs: 14 });
  card(s, 0.6, 4.1, 12.13, 2.6, "Panel rule L is the main driver", "Weight roughly doubles from L = 4096 to L = 8192 in every row. Random panels give medians of 6–166 (JPT 47–166), depending on the tier and the filter.\n\nCLAUDE.md: the panel rule must reserve slots for ClinVar spike-in loci (WP4a). A random panel alone does not guarantee this.", AMBER, { bs: 15 });
}

// ---------- 9. MAF validity check (REAL, 2026-11-24) ----------
{
  const s = slide("Is the MAF definition valid? Four checks + external reference (REAL)", "Findings",
    "Source: experiments/results/maf_validation_REAL_2026-11-24/maf_validation_REAL.md. 120 of 120 WP1 summary rows match (pool size, min/median/mean/max, empty, > w_max); panel loci and per-person vectors were not compared one by one. The parser was checked only on this VCF. Run time 2 min 19 s, measured with /usr/bin/time. Row 5 is the gnomAD sensitivity check (experiments/results/maf_external_reference_REAL_2026-11-24/ + addendum v1). It was reviewed on 24 Nov (internal_review/reviews/review_maf_external_reference_v1_2026-11-24.md); the wording here follows that review, the script itself is unchanged. Percentages are of the pool; 'usable' = PASS with AF and AN > 0.");
  const L = (t, o = {}) => TBL(t, Object.assign({ align: "left", fontSize: 11 }, o));
  const rows = [
    [TBL_HEAD("Check"), TBL_HEAD("Result (1000G chr22 v5b, biallelic SNPs)"), TBL_HEAD("Meaning")],
    [L("1  INFO vs recomputed", { bold: true }), L("INFO/AC equals the count from the 2,504 samples at 1,055,454 of 1,055,454 loci. INFO/AF and INFO/EAS_AF differ only by print rounding (0 loci beyond rounding)."), L("Consistent with AF / EAS_AF computed from the same 1000G samples (strong evidence; provenance not checked in primary docs). Not an independent reference.")],
    [L("2  Same loci, not only same counts", { bold: true }), L("EAS: A1 = B (198,241 loci, 0 differ). ALL: A2 = B (880,724, 0 differ). JPT: A1 ∩ B = 44,445; 7,228 only in A1, 6,611 only in B."), L("Equality holds for the actual locus lists, not only for the counts.")],
    [L("3  AF > 0.5 (minor = REF)", { bold: true }), L("23,615 SNPs have AF > 0.5. Filters use min(f, 1 − f); the carrier is the minor allele of the filter's reference, so REF is the carrier at 0.06–1.1% of pool loci (JPT A1: 228)."), L("REF-minor loci: 0/0 and 0/1 → 1, 1/1 → 0. Same orientation for every patient and query.")],
    [L("4  Resolution (MAC = allele copies)", { bold: true }), L("Panel L = 8192, repeat 0. JPT A1: 69.8% of loci with 1 copy, 16.3% with 2. EAS A1: 65.3% / 13.9%. ALL A2: 51.6% / 13.2%. ALL A1: 7.5% of loci have > 50 copies in ALL (≥ 1% of 5,008)."), L("≈ 86% of JPT A1 loci have ≤ 2 copies, so ≤ 2 carriers. In ALL, A1 admits loci that are not rare in ALL.")],
    [L("5  External reference (gnomAD v2.1.1 genomes, ≈ 780 EAS; sensitivity analysis, reviewed)", { bold: true, color: AMBER }), L("Exact POS/REF/ALT match (CHROM/build not checked in code). JPT A1: 41.5% not found, 3.2% non-PASS, 55.4% usable; ALL A2: 39.4% / 2.2% / 58.3%. Rare → not rare, usable loci only, one direction: JPT A1 2,747 / 28,613 (9.6%), EAS A1 4.6%, ALL A2 1.9%. Pearson 0.99 (ALT AF, 681,864 usable SNPs).", { fontSize: 10.5 }), L("High correlation on matched loci only; agreement near the 1% cut-off not validated. Different reference, sample overlap unknown. Not found ≠ AF 0 or false call. jMorp: @avip.", { fontSize: 10.5 })],
  ];
  s.addTable(rows, { x: 0.6, y: 1.35, w: 12.13, colW: [2.5, 5.9, 3.73], border: { type: "solid", color: LINE, pt: 0.75 }, rowH: [0.4, 0.95, 0.8, 0.95, 0.95, 1.35], fontFace: "Calibri" });
}

// ---------- 10. Decision ----------
{
  const s = slide("Decisions from WP1 (gate a and two more)", "Decision",
    "Decisions 1-3 of the six listed on the last decision slide. Recommendations, not yet approved.");
  card(s, 0.6, 1.4, 12.13, 2.1, "Decision 1 (gate a): rare-variant filter — provisional recommendation (chr22)", "JPT and EAS: A1 = min(EAS_AF, 1 − EAS_AF) < 0.01; ALL: A2 = min(AF, 1 − AF) < 0.01; locus polymorphic in the tier; carrier = minor allele of that reference. The frequencies are consistent with the same 1000G samples (EAS 504 / global 2,504): not independent, not a clinical validation. For JPT, A1 adds resolution (1,008 vs 208 haplotypes). gnomAD = sensitivity analysis (reviewed; slide 9).", BLUE, { bs: 13 });
  card(s, 0.6, 3.75, 5.9, 2.9, "Decision 2: empty records in ALL", "Recommendation: drop only the records with |x_i| = 0 from the ALL index (0–26 per run at L = 4096, 0–2 at L = 8192). ALL itself stays in the benchmark.", AMBER, { bs: 14 });
  card(s, 6.83, 3.75, 5.9, 2.9, "Decision 3: panel rule L", "Recommendation: reserve slots for ClinVar spike-in loci, fixed before the carrier matrix is built and before the data is split.", AMBER, { bs: 14 });
}

// ---------- 11. Next steps ----------
{
  const s = slide("Next steps", "Next steps", "Next steps depend on the decisions. The WP1 script is pure Python; its ALL run time was not logged, so 'about 46 min' is an unverified estimate. The new numpy check read the VCF for all three tiers in 2 min 19 s (measured).");
  const items = [
    ["1  Carrier matrices", "Not yet done: build the carrier matrix once with numpy into data/processed/. WP1 ALL time was not logged (≈46 min = estimate); the numpy check took 2 min 19 s."],
    ["2  WP4a (C1 evaluation)", "Plant ClinVar spike-ins (SYNTHETIC on REAL background), compare ROC / PR for Jaccard, Hamming, cosine and gene-level Jaccard, calibrate τ on separate data."],
    ["3  BFV benchmark on real data", "Current BFV benchmark is still SYNTHETIC. Re-run on REAL carrier matrices once decisions 1–3 are made."],
    ["4  Query weights and Guard 2", "Measure |q|, then check max(2aw, (b−a)w) ≤ (t−1)/2 for every τ = a/b that will be used."],
    ["5  External reference", "gnomAD v2.1.1 check reviewed 24 Nov (slide 9). Still open: CHROM/build check, paired shared-locus comparison, MAF difference near 1%. jMorp: @avip."],
  ];
  items.forEach((it, i) => {
    const y = 1.35 + i * 1.08;
    card(s, 0.6, y, 12.13, 0.98, it[0], it[1], i === 0 ? BLUE : GRAY, { hs: 14, bs: 12 });
  });
}

// ---------- PR2b: Next - similarity search process (plaintext -> encrypted) ----------
// Illustration numbers are hand calculations (Penjelasan_Similarity_Search_v3_2026-11-24.md §4 and §6), NOT results.
const ILL = "Illustration (hand calculation), not a result";
{
  const s = slide("Roadmap: WP1 to J1, plaintext before encrypted", "Next: similarity search",
    "Plaintext first gives the answer key, the threshold, and the clinical metrics. The encrypted run must match it exactly.");
  const steps = [
    ["WP1 + MAF check", "done (REAL)", "Vector sizes, rare-variant filter, and validity check on 1000G chr22 v5b", GRAY],
    ["Panel L + spike-in", "decision needed", "Choose L, reserve slots for ClinVar loci, build labelled cases (SYNTHETIC)", AMBER],
    ["WP4a: plaintext", "next", "Similarity search without encryption: ROC / PR, calibrate τ", BLUE],
    ["WP4: BFV (C1)", "after WP4a", "Encrypted run must be identical to plaintext; measure cost", BLUE],
    ["J1: MPC, 3 hospitals", "later", "Target: 1-bit release via noise-flooded shares + MP-SPDZ", GRAY],
  ];
  const bw = 2.25, gap = 0.22;
  steps.forEach((st, i) => {
    const x = 0.6 + i * (bw + gap);
    s.addShape(pres.shapes.RECTANGLE, { x, y: 1.6, w: bw, h: 2.9, fill: { color: PALE }, line: { color: st[3], width: 1.25 } });
    txt(s, st[0], { x: x + 0.12, y: 1.75, w: bw - 0.24, h: 0.7, fontSize: 15, bold: true, color: st[3], align: "center", valign: "middle" });
    txt(s, st[1], { x: x + 0.12, y: 2.5, w: bw - 0.24, h: 0.4, fontSize: 12, bold: true, color: INK, align: "center" });
    txt(s, st[2], { x: x + 0.12, y: 2.95, w: bw - 0.24, h: 1.4, fontSize: 13, color: INK, align: "center" });
    if (i < steps.length - 1) s.addShape(pres.shapes.LINE, { x: x + bw + 0.02, y: 3.05, w: gap - 0.04, h: 0, line: { color: GRAY, width: 1.5, endArrowType: "triangle" } });
  });
  card(s, 0.6, 4.85, 12.13, 1.9, "Why plaintext comes first", "1) It is the answer key for the encrypted run.   2) Sensitivity, PPV and ROC are computed without encryption effects.   3) Calibrating τ is most practical in plaintext on labelled data (in C1 the key holder does see Z; in J1 Z is never opened).   4) The gap between plaintext and encrypted time is the computational overhead of encryption in this benchmark setting (C1 opens Z, so it is not the cost of a privacy guarantee).", BLUE, { bs: 14 });
}
// ---------- 1A: clinical practice vs this research (Penjelasan_Similarity_Search_v3, §1A) ----------
const TBV = "[to be verified]";
{
  const s = slide("How clinicians search vs how this research does", "Next: similarity search",
    "Left: an illustrative scheme of matchmaking by gene and symptoms, from general knowledge; to be verified against primary sources. Right: this research, with C1 and J1 kept apart.");
  const colW = 5.9, bh = 0.78, gp = 0.17;
  const col = (x, head, colr, items) => {
    txt(s, head, { x, y: 1.3, w: colW, h: 0.4, fontSize: 16, bold: true, color: colr, align: "center" });
    items.forEach((t, i) => {
      const y = 1.8 + i * (bh + gp);
      s.addShape(pres.shapes.RECTANGLE, { x, y, w: colW, h: bh, fill: { color: PALE }, line: { color: colr, width: 1.25 } });
      txt(s, t, { x: x + 0.15, y, w: colW - 0.3, h: bh, fontSize: 13, color: INK, align: "center", valign: "middle" });
      if (i < items.length - 1) s.addShape(pres.shapes.LINE, { x: x + colW / 2, y: y + bh, w: 0, h: gp, line: { color: GRAY, width: 1.5, endArrowType: "triangle" } });
    });
  };
  col(0.6, "Clinical matchmaking: illustrative scheme " + TBV, GRAY, [
    "Candidate gene + symptom list (HPO terms)",
    "Find other patients with the same gene: match / no match",
    "Rank candidates by symptom similarity",
    "Doctors read the list and contact each other (patient consent)",
    "Confirm outside the system: clinic, lab",
  ]);
  col(6.83, "This research", BLUE, [
    "Rare-variant vector of the patient (0/1)",
    "Variant-level Jaccard computed encrypted (gene level added in J1)",
    "C1: the key holder decrypts Z and reads its sign (no privacy claim)",
    "J1 target: Z is never opened; only 1 bit is released",
    "A 'yes' leads to contact through the normal clinical route",
  ]);
  txt(s, "HPO = Human Phenotype Ontology (standard symptom terms). Clinical tool and network names (Matchmaker Exchange, GeneMatcher, Exomiser, Phenomizer, LIRICAL): " + TBV + ".", { x: 0.6, y: 6.55, w: 12.13, h: 0.4, fontSize: 11, color: GRAY });
}
{
  const s = slide("Side by side: input, output, privacy, goal", "Next: similarity search",
    "C1 and J1 are separate columns: in C1 the key holder reads Z, so C1 makes no privacy claim. The 1-bit output is the J1 target, under the J1 threat model.");
  const L = (t) => TBL(t, { align: "left", fontSize: 11 });
  const rows = [
    [TBL_HEAD("Aspect"), TBL_HEAD("Clinical (illustrative) " + TBV), TBL_HEAD("C1 (single key)"), TBL_HEAD("J1 (3 hospitals, target)")],
    [L("Input"), L("candidate gene + HPO symptoms"), L("0/1 rare-variant vector, no symptoms"), L("same as C1")],
    [L("Unit of matching"), L("gene"), L("variant position"), L("variant position + gene-level Jaccard")],
    [L("Output"), L("ranked list with scores"), L("key holder reads the integer Z, then its sign"), L("1 bit (Mode A: any match? Mode B: this record?)")],
    [L("Privacy"), L("profile opened to the network"), L("no privacy claim (Z is visible to the key holder)"), L("no party sees Z (semi-honest); budget B limits the number of answers; Mode B reveals which record matched; metadata threats still open")],
    [L("Goal"), L("find a second patient for a diagnosis or a new gene"), L("correctness (= plaintext) and cost"), L("encrypted multi-hospital search; leakage limits still to be defined and measured")],
  ];
  s.addTable(rows, { x: 0.6, y: 1.35, w: 12.13, colW: [1.7, 3.2, 3.3, 3.93], border: { type: "solid", color: LINE, pt: 0.75 }, rowH: [0.45, 0.6, 0.6, 0.75, 1.15, 0.75], fontFace: "Calibri" });
  txt(s, "C1 evaluates variant-level Jaccard as a minimal encryption-friendly metric. Gene-level Jaccard reuses the same protocol with fewer slots, but it is not identical to “same candidate gene” matching.", { x: 0.6, y: 6.1, w: 12.13, h: 0.7, fontSize: 13, color: INK });
}
{
  const s = slide("Why different, and how the two connect", "Next: similarity search",
    "Bridges are plans or hypotheses, not results. 1000G releases no phenotype; that does not mean every donor is healthy.");
  card(s, 0.6, 1.4, 4.6, 5.3, "Why not copy the doctor's way", "1. The focus is cryptography: compute similarity without opening the data. Variant-level Jaccard fits encryption (depth 1, no division).\n\n2. 1000G releases genotypes without phenotype or diagnosis, so symptom (HPO) matching cannot be tested honestly now.\n\n3. Matchmaking needs a candidate gene already interpreted by a doctor; the variant approach starts from genotypes.", BLUE, { bs: 13 });
  card(s, 5.43, 1.4, 7.3, 5.3, "Bridges (plans and hypotheses)", "1. Gene-level vectors: one slot per gene; Z and the protocol are unchanged, L is smaller. Not identical to “same gene?”: with several genes the two decisions can differ.\n\n2. Scenarios: S1 (C1) cases share the exact variants. S2 (J1) cases carry different variants in the same gene. Hypothesis: variant-level is weaker in S2; to be measured.\n\n3. Integer HPO weights may keep depth 1 (Guard 2 recomputed). Years 2–3 candidate (G11).\n\n4. J1 target: a Mode A 'yes' triggers the usual contact. The query budget B only limits how many answers a user gets. Mode B indices, metadata, identity and timing are separate threats; their threat model and protections are not yet set. Nothing of this is claimed for C1.", GREEN, { bs: 12 });
}

{
  const s = slide("Spike-in: exam questions with known answers", "Next: similarity search",
    "1000G has no disease labels, so we plant ClinVar loci into some donors to get labelled pairs. Planting is SYNTHETIC on a REAL background. k = 20 and one vs several genes are conditional proposals (gates G-c, G-m).");
  card(s, 0.6, 1.4, 5.9, 2.7, "How the cases would be built (proposal)", "1. Pick k ClinVar P/LP loci as a signature (proposal k = 20, conditional).\n2. Plant each locus into each case with a per-locus planting probability of 0.70–1.00 (a simulation parameter, not measured penetrance).\n3. All other donors are controls = not planted.", BLUE, { bs: 13 });
  const rows = [
    [TBL_HEAD("Pair"), TBL_HEAD("Label"), TBL_HEAD("Should match?")],
    [TBL("case vs case (same signature)"), TBL("positive"), TBL("yes")],
    [TBL("case vs control"), TBL("negative"), TBL("no")],
    [TBL("control vs control"), TBL("negative"), TBL("no")],
  ];
  s.addTable(rows, { x: 6.83, y: 1.4, w: 5.9, colW: [2.7, 1.4, 1.8], border: { type: "solid", color: LINE, pt: 0.75 }, rowH: 0.45, fontFace: "Calibri" });
  txt(s, "Controls are not 'healthy': 1000G has no phenotype, and 42 P/LP loci already have carriers in ALL.", { x: 6.83, y: 3.3, w: 5.9, h: 0.8, fontSize: 12, color: GRAY });
  card(s, 0.6, 4.35, 12.13, 2.45, "Constraints (REAL counts) and open decisions", "Only 43 ClinVar P/LP SNVs are in 1000G chr22 (loci with ≥ 1 carrier: 1 JPT, 8 EAS, 42 ALL), with only a few per gene (e.g. LZTR1 3, CHEK2 4), not 20 per gene. Options: multi-gene signature, ClinVar loci absent from 1000G as new columns, or a smaller k.\nOne signature cannot be split into calibration and test signatures: split by signature needs several independent signatures; otherwise split by individual and limit the claim.\nA controlled benchmark with synthetic spike-ins: it measures retrieval, not diagnosis.", AMBER, { bs: 12 });
}
{
  const s = slide("Metrics from three numbers: <q,x_i>, |q|, |x_i|", "Next: similarity search",
    "Every metric below is computed from the same three counts. SMC ranks pairs exactly like Hamming on a fixed L, so one baseline covers both.");
  const rows = [
    [TBL_HEAD("Metric"), TBL_HEAD("Formula"), TBL_HEAD("Meaning"), TBL_HEAD("Encrypted cost")],
    [TBL("Jaccard (main)", { align: "left" }), TBL("<q,x> / (|q| + |x| − <q,x>)", { align: "left" }), TBL("shared fraction of all variants carried", { align: "left" }), TBL("depth 1, division-free via Z", { align: "left" })],
    [TBL("Hamming", { align: "left" }), TBL("|q| + |x| − 2<q,x>", { align: "left" }), TBL("number of differing positions", { align: "left" }), TBL("depth 1", { align: "left" })],
    [TBL("SMC", { align: "left" }), TBL("1 − Hamming / L", { align: "left" }), TBL("same ranking as Hamming on fixed L", { align: "left" }), TBL("same as Hamming", { align: "left" })],
    [TBL("Cosine", { align: "left" }), TBL("<q,x> / sqrt(|q|·|x|)", { align: "left" }), TBL("plaintext baseline in C1", { align: "left" }), TBL("not fixed: <q,x>² ≥ τ²|q||x| needs a 2nd multiplication", { align: "left" })],
    [TBL("Gene-level Jaccard", { align: "left" }), TBL("Jaccard with one position per gene", { align: "left" }), TBL("closer to gene matching (not identical)", { align: "left" }), TBL("depth 1, smaller L", { align: "left" })],
  ];
  s.addTable(rows, { x: 0.6, y: 1.4, w: 12.13, colW: [2.3, 3.4, 3.4, 3.03], border: { type: "solid", color: LINE, pt: 0.75 }, rowH: 0.62, fontFace: "Calibri" });
  txt(s, "Plaintext is computed for all metrics, so the comparison is fair. Only the chosen metric is then encrypted.", { x: 0.6, y: 5.6, w: 12.13, h: 0.5, fontSize: 14, color: INK });
}
{
  const s = slide("Why Jaccard as the main metric", "Next: similarity search",
    "Illustration only. Sizes follow WP1 (JPT, A1, L = 8192, median 125). Signature k = 20, planting probability 85%. The final choice comes from ROC / PR in WP4a, not yet run.");
  const rows = [
    [TBL_HEAD("Donor"), TBL_HEAD("|x_i|"), TBL_HEAD("Shared with q"), TBL_HEAD("Jaccard"), TBL_HEAD("Hamming"), TBL_HEAD("Cosine")],
    [TBL("x_A (case)", { align: "left" }), TBL("142"), TBL("≈ 14"), TBL("14/270 ≈ 0.052"), TBL("256"), TBL("≈ 0.099")],
    [TBL("x_B (control)", { align: "left" }), TBL("125"), TBL("≈ 1"), TBL("1/266 ≈ 0.004"), TBL("265"), TBL("≈ 0.0075")],
    [TBL("x_C (control, few variants)", { align: "left" }), TBL("60"), TBL("0"), TBL("0"), TBL("202"), TBL("0")],
  ];
  s.addTable(rows, { x: 0.6, y: 1.4, w: 12.13, colW: [3.2, 1.2, 2.0, 2.4, 1.5, 1.83], border: { type: "solid", color: LINE, pt: 0.75 }, rowH: 0.45, fontFace: "Calibri" });
  txt(s, ILL + "  ·  query |q| = 142", { x: 0.6, y: 3.3, w: 12.13, h: 0.35, fontSize: 13, italic: true, color: AMBER });
  card(s, 0.6, 3.8, 3.9, 2.95, "Hamming is fooled by size", "In this example x_C shares nothing with q, yet its Hamming distance (202) is smaller than the true match's (256). The problem is size bias in |x_i|, not '0-0 inflation'. SMC has the same ranking.", RED, { bs: 13 });
  card(s, 4.72, 3.8, 3.9, 2.95, "Jaccard and cosine both separate", "Case pair 0.052 vs control 0.004 (≈ 13×). Cosine separates too, so this example does not show Jaccard beats cosine.", BLUE, { bs: 13 });
  card(s, 8.83, 3.8, 3.9, 2.95, "Reason: encryption cost", "Jaccard ≥ a/b becomes Z_i ≥ 0 with one multiplication (depth 1). Squared cosine needs a second multiplication; the real cost depends on the design and needs a fair benchmark. Final choice: ROC / PR in WP4a.", GREEN, { bs: 13 });
}
{
  const s = slide("Choosing τ: calibrate, then test", "Next: similarity search",
    "τ is a query-time parameter chosen from data, never a value agreed by hospitals. Report on the held-out test split only.");
  card(s, 0.6, 1.4, 12.13, 3.1, "Procedure", "1. Split into a calibration set and a test set that must not mix: by individual, and by signature only if there are several independent signatures.\n2. On the calibration set, scan many τ values; plot ROC (true vs false positive rate) and PR (precision vs recall). PR is more honest for rare disease.\n3. Write τ as a reduced fraction a/b with a bounded denominator, then check Guard 2 for that a, b.\n4. On the test set, report sensitivity, FPR and PPV at that τ, with bootstrap intervals.\n5. Stratify by |x_i|, tier (JPT / EAS) and planting probability.", BLUE, { bs: 14 });
  card(s, 0.6, 4.7, 12.13, 2.0, "Rule", "τ is a query parameter. Never write 'threshold agreed by hospitals'. Each distinct τ counts towards the query budget B.", AMBER, { bs: 14 });
}
{
  const s = slide("Division-free Z_i and the two guards", "Next: similarity search",
    "Division-free rewrite of the Jaccard threshold. Not claimed as novel: the trick is known. Our contribution is applying it to real rare variants.");
  s.addShape(pres.shapes.RECTANGLE, { x: 0.6, y: 1.4, w: 12.13, h: 1.1, fill: { color: PALE }, line: { color: BLUE, width: 1 } });
  txt(s, "<q,x_i> / (|q| + |x_i| − <q,x_i>)  ≥  a/b     ⇔     Z_i = (a+b)·<q,x_i> − a·(|q| + |x_i|)  ≥  0", { x: 0.8, y: 1.4, w: 11.8, h: 1.1, fontSize: 18, bold: true, color: BLUE, align: "center", valign: "middle", fontFace: "Cambria" });
  txt(s, ILL + " (τ = 1/20, a = 1, b = 20, |q| = 142)", { x: 0.6, y: 2.65, w: 12.13, h: 0.35, fontSize: 13, italic: true, color: AMBER });
  const rows = [
    [TBL_HEAD("Pair"), TBL_HEAD("Z_i"), TBL_HEAD("Decision bit")],
    [TBL("q vs x_A"), TBL("21·14 − (142+142) = +10"), TBL("1 (similar)")],
    [TBL("q vs x_B"), TBL("21·1 − (142+125) = −246"), TBL("0 (not similar)")],
  ];
  s.addTable(rows, { x: 0.6, y: 3.05, w: 6.6, colW: [1.8, 3.2, 1.6], border: { type: "solid", color: LINE, pt: 0.75 }, rowH: 0.45, fontFace: "Calibri" });
  card(s, 7.45, 3.05, 5.28, 3.75, "Guards", "Guard 1: 1 ≤ |q| and 1 ≤ |x_i|. JPT, EAS: no empty records. ALL: drop only the empty records (0–26 at L = 4096, 0–2 at L = 8192).\n\nGuard 2: with |q|, |x_i| ≤ w and reduced a/b, −2aw ≤ Z_i ≤ (b−a)w. Need max(2aw, (b−a)w) ≤ (t−1)/2. τ = 1/20, w = 500: [−1,000; 9,500], fits t = 65,537. τ = 1/100: 49,500, does not.", AMBER, { bs: 12 });
}
{
  const s = slide("Encrypted run in C1: equivalence first", "Next: similarity search",
    "The encrypted run is accepted only if it matches plaintext on every pair. C1 is single-key, so it makes no privacy claim. 0 mismatches is the target; it has not been measured yet.");
  const steps = [["1  Encrypt", "BFV, n = 8192\none patient vector = one\nciphertext if L ≤ 8192"], ["2  Multiply", "slot-wise product, then\nrotations: depth 1"], ["3  Compute Z_i", "(a+b)·<q,x_i> − a·(|q|+|x_i|)\nunder encryption"], ["4  Decrypt", "key holder reads Z_i,\nthen the bit"], ["5  Compare", "bit vs plaintext, every pair\ntarget: 0 mismatches"]];
  const bw = 2.25, gap = 0.22;
  steps.forEach((st, i) => {
    const x = 0.6 + i * (bw + gap);
    s.addShape(pres.shapes.RECTANGLE, { x, y: 1.5, w: bw, h: 2.2, fill: { color: PALE }, line: { color: BLUE, width: 1 } });
    txt(s, st[0], { x: x + 0.12, y: 1.6, w: bw - 0.24, h: 0.6, fontSize: 14, bold: true, color: BLUE, align: "center", valign: "middle" });
    txt(s, st[1], { x: x + 0.12, y: 2.3, w: bw - 0.24, h: 1.3, fontSize: 12, color: INK, align: "center" });
    if (i < steps.length - 1) s.addShape(pres.shapes.LINE, { x: x + bw + 0.02, y: 2.6, w: gap - 0.04, h: 0, line: { color: GRAY, width: 1.5, endArrowType: "triangle" } });
  });
  card(s, 0.6, 4.0, 5.9, 2.7, "What C1 will measure", "Correctness: the bit equals the plaintext bit on every pair (target 0 mismatches, not yet measured). Cost: time per patient, ciphertext size, compared with plaintext time.", BLUE, { bs: 14 });
  card(s, 6.83, 4.0, 5.9, 2.7, "What C1 does not show", "The key holder sees Z_i, not only 1 bit. So C1 makes no privacy claim. The 1-bit release is the J1 target: 3 hospitals hold key shares, Z_i is turned into secret shares (Enc2Share + noise flooding), and the sign is computed in MP-SPDZ.", RED, { bs: 14 });
}
{
  const s = slide("All decisions needed before the spike-in starts", "Decision",
    "Six decisions; 1-3 come from WP1 (slide 10). Status: recommendation = proposed by us, waiting for approval; open = no proposal yet.");
  const rows = [
    [TBL_HEAD("#"), TBL_HEAD("Decision"), TBL_HEAD("Status and proposal")],
    [TBL("1"), TBL("Rare-variant filter (gate a)", { align: "left" }), TBL("Provisional: JPT, EAS → A1 = min(EAS_AF, 1 − EAS_AF) < 0.01; ALL → A2 = min(AF, 1 − AF) < 0.01; polymorphic in tier. Not independent; gnomAD as sensitivity. Sub-decision: 1000G loci with no usable gnomAD frequency — proposal: keep in the baseline, labelled external_unknown; sensitivity run on PASS loci with usable AF/AN.", { align: "left", fontSize: 11 })],
    [TBL("2"), TBL("Empty records in ALL", { align: "left" }), TBL("Recommendation: drop only records with |x_i| = 0 from the ALL index.", { align: "left" })],
    [TBL("3"), TBL("Panel L rule and reserved slots", { align: "left" }), TBL("Recommendation: reserve slots for spike-in loci, fixed before the split.", { align: "left" })],
    [TBL("4"), TBL("Signature: k, one gene or several, loci in 1000G or new columns", { align: "left" }), TBL("Open (gates G-c, G-m). Only 43 P/LP SNVs in 1000G, a few per gene.", { align: "left" })],
    [TBL("5"), TBL("Gene-level Jaccard in C1", { align: "left" }), TBL("Proposed as a mandatory baseline, not yet decided.", { align: "left" })],
    [TBL("6"), TBL("Number of cases and calibration/test split", { align: "left" }), TBL("Open (gate G-l). By individual; by signature only with several signatures.", { align: "left" })],
  ];
  s.addTable(rows, { x: 0.6, y: 1.35, w: 12.13, colW: [0.6, 4.4, 7.13], border: { type: "solid", color: LINE, pt: 0.75 }, rowH: [0.45, 1.15, 0.6, 0.6, 0.8, 0.6, 0.8], fontFace: "Calibri", fontSize: 12 });
}

// ---------- 11. Appendix A ----------
{
  const s = slide("Appendix A: process log (1/2)", "Appendix",
    "Process screenshots from experiments/figures/process_log_2026-11-15, created with terminal_capture.py.");
  s.addImage({ path: proc("01_input_data_1000G_v1_2026-11-15.png"), x: 0.6, y: 1.35, w: 5.9, h: 5.4, sizing: { type: "contain", w: 5.9, h: 5.4 } });
  s.addImage({ path: proc("05_wp1_maf_measure_jpt_v1_2026-11-15.png"), x: 6.83, y: 1.35, w: 5.9, h: 5.4, sizing: { type: "contain", w: 5.9, h: 5.4 } });
}

// ---------- 12. Appendix B ----------
{
  const s = slide("Appendix A: process log (2/2)", "Appendix",
    "EAS and ALL runs of WP1 (pure Python). Elapsed time was not logged for these runs.");
  s.addImage({ path: proc("06_wp1_maf_measure_eas_v1_2026-11-15.png"), x: 0.6, y: 1.35, w: 5.9, h: 5.4, sizing: { type: "contain", w: 5.9, h: 5.4 } });
  s.addImage({ path: proc("07_wp1_maf_measure_all_v1_2026-11-15.png"), x: 6.83, y: 1.35, w: 5.9, h: 5.4, sizing: { type: "contain", w: 5.9, h: 5.4 } });
}

// ---------- 13. Appendix C: MAF validity check (2026-11-24) ----------
{
  const s = slide("Appendix B: MAF validity check transcript (24 Nov)", "Appendix",
    "Rendered transcript of the real run (experiments/figures/process_log_2026-11-24, terminal_capture.py). Text log: experiments/results/maf_validation_REAL_2026-11-24/process_log/.");
  s.addImage({ path: path.join(PROC2, "01_maf_validation_check_v1_2026-11-24.png"), x: 0.6, y: 1.3, w: 12.13, h: 5.6, sizing: { type: "contain", w: 12.13, h: 5.6 } });
}

// ---------- Appendix C: gnomAD sensitivity check (2026-11-24) ----------
{
  const s = slide("Appendix C: gnomAD sensitivity check, |x_i| impact (24 Nov)", "Appendix",
    "Rendered tail of the real run (experiments/figures/process_log_2026-11-24/03_*), unchanged. Full log and summary: experiments/results/maf_external_reference_REAL_2026-11-24/ + addendum v1. Reviewed 24 Nov (internal_review/reviews/review_maf_external_reference_v1_2026-11-24.md).");
  s.addImage({ path: path.join(PROC2, "03_maf_external_reference_impact_v1_2026-11-24.png"), x: 0.6, y: 1.3, w: 12.13, h: 4.55, sizing: { type: "contain", w: 12.13, h: 4.55 } });
  txt(s, "How to read this log. Filter names such as A1_EAS_AF<0.01, A2_globalAF<0.01, E1_gnomadG_AF_eas<0.01 are historical keys. Every rule was run folded, min(f, 1 − f) < 0.01, with the locus polymorphic in the tier (slide 4). E pools, A pools and their random panels differ (other loci, seed key, PASS rule, carrier orientation), so the higher |x_i| for E is a comparison of different panels; its cause is not isolated. Max 422 holds for the JPT E2 L = 8192 panels tested, not for queries or after spike-in: Guard 2 must be rechecked.", { x: 0.6, y: 5.95, w: 12.13, h: 1.0, fontSize: 12, color: INK, valign: "top" });
}

(async () => {
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("ok", OUT);
})();
