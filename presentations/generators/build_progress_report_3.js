// Builds presentations/progress_report/Progress_Report_3_v1_2026-12-01.pptx
// Progress report 3 for the supervisor: refocus on security. Focus on the work only (no venues, deadlines or graduation rules).
// Brief: research_management/task_specs/PR3_progress_report_security_refocus.md
// Main source: research_management/reports/security_refocus_proposal_v7_2026-12-01.md (§1–§3, §6, §7, Lampiran B, D).
// Every number on a slide comes from experiments/results/ or from the two review files named in the brief; the source path is on the
// slide (grey footer) and in the speaker script presentations/notes/Naskah_Progress_Report_3_v1_2026-12-01.md.
// Setup once:  cd presentations/generators && npm install
// Run:         node presentations/generators/build_progress_report_3.js
// Env: DECK_OUT=<file.pptx> writes elsewhere; PPTX_THEME_JS=<path> overrides the theme helper.
// For a new version, bump _vN_<date> in OUT (CLAUDE.md §5D) instead of overwriting.
const path = require("path");
const os = require("os");
const fs = require("fs");
process.env.NODE_PATH = [path.join(__dirname, "node_modules"), process.env.NODE_PATH || ""].filter(Boolean).join(path.delimiter);
require("module").Module._initPaths();
const pptxgen = require("pptxgenjs");

const ROOT = path.join(__dirname, "..", "..");
const OUT = process.env.DECK_OUT || path.join(ROOT, "presentations", "progress_report", "Progress_Report_3_v1_2026-12-01.pptx");
const FIG = path.join(ROOT, "experiments", "figures");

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
pres.title = "Progress report 3 - Encrypted similar-patient search: security focus";
pres.author = "Vipkas Al Hadid Firdaus";

const BLUE = "0C447C", GRAY = "6B7280", INK = "1A2238", PALE = "F4F6FA", LINE = "D5DAE3";
const GREEN = "4F7F2A", AMBER = "B7791F", RED = "B3261E", PURPLE = "3C3489";

pres.defineSlideMaster({ title: "TITLE", background: { color: BLUE } });
pres.defineSlideMaster({ title: "CONTENT", background: { color: "FFFFFF" },
  objects: [
    { line: { x: 0.6, y: 7.0, w: 12.13, h: 0, line: { color: LINE, width: 0.75 } } },
    { text: { text: "Progress Report 3  |  Security focus  |  every number carries a REAL / SYNTHETIC label", options: { x: 0.6, y: 7.05, w: 9, h: 0.3, fontSize: 10, color: GRAY, fontFace: "Calibri", margin: 0, isTextBox: true } } },
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.3, w: 10.2, h: 0.9, fontFace: "Cambria", fontSize: 24, bold: true, color: BLUE, valign: "middle", align: "left", margin: 0 }, text: "" } },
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
  txt(s, head, { x: x + 0.25, y: y + 0.1, w: w - 0.4, h: 0.4, fontSize: o.hs || 15, bold: true, color: col });
  txt(s, body, { x: x + 0.25, y: y + 0.52, w: w - 0.4, h: h - 0.6, fontSize: o.bs || 13 });
}
// Bulleted body: array of strings -> paragraphs
function bl(items, size = 13, gap = 5) {
  return items.map((t, i) => ({ text: t, options: { bullet: { indent: 14 }, paraSpaceAfter: gap, fontSize: size, breakLine: i < items.length - 1 } }));
}
function bcard(s, x, y, w, h, head, items, col, o = {}) {
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color: PALE }, line: { color: col, width: 1 } });
  s.addShape(pres.shapes.RECTANGLE, { x, y, w: 0.08, h, fill: { color: col }, line: { color: col, width: 0 } });
  txt(s, head, { x: x + 0.25, y: y + 0.1, w: w - 0.4, h: 0.4, fontSize: o.hs || 15, bold: true, color: col });
  txt(s, bl(items, o.bs || 13, o.gap || 5), { x: x + 0.25, y: y + 0.52, w: w - 0.4, h: h - 0.6 });
}
// Data-label pills at the top right of a slide
const TAGCOL = { REAL: GREEN, SYNTHETIC: AMBER, "SYNTHETIC (reviewer)": AMBER, ANALYSIS: PURPLE, "IN PROGRESS": GRAY, PLAN: BLUE, LITERATURE: BLUE, "SYNTHETIC_PILOT": AMBER, "NOT YET REVIEWED": GRAY, "ACCEPTED (REV18)": GREEN };
function tags(s, labels) {
  let x = 12.73;
  labels.slice().reverse().forEach((l) => {
    const w = 0.16 + 0.085 * l.length;
    x -= w;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 0.5, w, h: 0.32, rectRadius: 0.06, fill: { color: TAGCOL[l] || GRAY }, line: { color: TAGCOL[l] || GRAY, width: 0 } });
    txt(s, l, { x, y: 0.5, w, h: 0.32, fontSize: 10, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
    x -= 0.08;
  });
}
function src(s, text, y = 6.62) { txt(s, "Source: " + text, { x: 0.6, y, w: 12.13, h: 0.34, fontSize: 9.5, color: GRAY, valign: "bottom" }); }
const TH = (t, o = {}) => ({ text: t, options: Object.assign({ bold: true, color: "FFFFFF", fill: { color: BLUE }, fontSize: 11.5, align: "center", valign: "middle" }, o) });
const TD = (t, o = {}) => ({ text: t, options: Object.assign({ fontSize: 11.5, color: INK, align: "left", valign: "middle" }, o) });
function table(s, rows, o) { s.addTable(rows, Object.assign({ border: { type: "solid", color: LINE, pt: 0.75 }, fontFace: "Calibri", margin: [2, 5, 2, 5] }, o)); }
function arrow(s, x, y, w) { s.addShape(pres.shapes.LINE, { x, y, w, h: 0, line: { color: GRAY, width: 1.5, endArrowType: "triangle" } }); }
const chartBase = (title) => ({
  showValue: true, dataLabelFontSize: 10, dataLabelColor: INK, showLegend: true, legendPos: "b", legendFontSize: 11, legendFontFace: "Calibri",
  catAxisLabelFontSize: 10.5, valAxisLabelFontSize: 10, valGridLine: { color: "E5E7EB", size: 0.5 }, catGridLine: { style: "none" },
  showTitle: true, title, titleFontSize: 13, titleColor: INK, catAxisLabelColor: INK, valAxisLabelColor: GRAY,
});

// =====================================================================================================
// 1. Title
{
  sec("Introduction");
  const s = pres.addSlide({ masterName: "TITLE", sectionTitle: "Introduction" });
  txt(s, "Encrypted similar-patient search: putting security first", { x: 0.9, y: 1.7, w: 11.6, h: 1.3, fontFace: "Cambria", fontSize: 40, bold: true, color: "FFFFFF" });
  txt(s, "Progress report 3 · where we came from, the problem we now target, what is done, and what is still missing", { x: 0.9, y: 3.15, w: 11.2, h: 0.9, fontSize: 20, color: "CADCFC" });
  s.addShape(pres.shapes.LINE, { x: 0.9, y: 4.4, w: 2.0, h: 0, line: { color: "CADCFC", width: 1.5 } });
  txt(s, "Vipkas Al Hadid Firdaus\nGraduate School of Environmental, Life, Natural Science and Technology, Okayama University\n1 December 2026 (v1)", { x: 0.9, y: 4.65, w: 11, h: 1.3, fontSize: 15, color: "FFFFFF" });
  s.addNotes("Progress report 3. Since PR2 the focus moved from bioinformatics to security. This deck: the problem, the threat model, the single-key design with query policies, honest contribution boundaries, interim results with data labels, what is missing, and questions.");
}

// 2. Where we came from
{
  const s = slide("Where we came from: PR2 fixed the data, then the focus moved", "1  Where we came from",
    "PR2 (24 Nov) delivered the REAL data foundation. Feedback from Sensei's assistant: the work had spread into bioinformatics and clinical statistics. Response: similarity search is the object, security is the contribution.");
  tags(s, ["REAL"]);
  bcard(s, 0.6, 1.35, 6.0, 4.95, "PR2 delivered (REAL, 1000 Genomes Phase 3 chr22 v5b)", [
    "1,055,454 biallelic SNPs; three tiers JPT 104 · EAS 504 · ALL 2,504.",
    "“Rare” = folded MAF < 1% (JPT/EAS: EAS_AF; ALL: global AF), polymorphic in the tier; carrier = minor allele.",
    "INFO/AC equals a recount from genotypes at 1,055,454 / 1,055,454 SNPs → EAS_AF / AF come from the same samples, not an independent reference.",
    "JPT A1 panel (L = 8192): 69.8% of loci are singletons (one allele copy).",
    "gnomAD v2.1.1 sensitivity: 2,747 / 28,613 usable JPT A1 loci (9.6%) are not rare in gnomAD EAS.",
    "ClinVar chr22: 43 pathogenic / likely pathogenic SNVs are present in 1000G.",
  ], BLUE, { bs: 12.5, gap: 6 });
  bcard(s, 6.85, 1.35, 5.88, 2.45, "Feedback after PR2", [
    "Too much effort went into MAF tiers, ROC across metrics, gene-level Jaccard, HPO.",
    "These are useful, but they do not answer a security question, and the lab works in information security.",
  ], AMBER, { bs: 13 });
  bcard(s, 6.85, 3.95, 5.88, 2.35, "Response (refocus, 27 Nov)", [
    "Genomic similarity search = the object.",
    "Security = the main contribution: threat model, enforced query policy, attacks, defences, cost of security.",
  ], GREEN, { bs: 13 });
  src(s, "experiments/results/wp1_maf_REAL_2026-11-15/; maf_validation_REAL_2026-11-24/maf_validation_REAL.md; maf_external_reference_v2_REAL_2026-11-25/ (same numbers as v1); clinvar_chr22_REAL_2026-11-15/clinvar_chr22_PLP_REAL.md");
}

// 3. What changed
{
  const s = slide("What changed after the refocus", "1  Where we came from",
    "Kept: the data and the depth-1 circuit. New: the security work. Frozen: work that does not answer a security question. Two layers that were mixed before are now separated.");
  bcard(s, 0.6, 1.35, 3.9, 3.0, "Kept", [
    "WP1 data, MAF rule, ClinVar availability.",
    "BFV depth-1 Jaccard threshold circuit.",
    "Plaintext ground truth before any encrypted run.",
  ], GREEN, { bs: 12.5 });
  bcard(s, 4.72, 1.35, 3.9, 3.0, "New", [
    "Threat model + query policy enforced by the system.",
    "Algebra of 1-bit attacks (SYNTHETIC check).",
    "Literature check: what is already published.",
    "Additive-HE (Paillier) baseline; leakage reviews.",
  ], BLUE, { bs: 12.5 });
  bcard(s, 8.84, 1.35, 3.9, 3.0, "Frozen or deferred", [
    "ROC across metrics as a contribution; gene-level Jaccard; HPO.",
    "Further gnomAD / jMorp work.",
    "TEE / FPGA / sparse packing survey.",
    "MPC and multi-hospital: Stage 2 only.",
  ], GRAY, { bs: 12.5 });
  const rows = [
    [TH("Layer"), TH("Question"), TH("How it is shown")],
    [TD("1  Protocol security", { bold: true }), TD("Does any party learn more than the output of an ideal functionality F_SPQ?"), TD("Simulation proof (Stage 2, multi-hospital)")],
    [TD("2  Output privacy", { bold: true }), TD("What can an adaptive querier infer from the bits that F_SPQ releases?"), TD("Bounded by query policy; measured with attacks")],
  ];
  table(s, rows, { x: 0.6, y: 4.6, w: 12.13, colW: [2.4, 5.6, 4.13], rowH: [0.36, 0.5, 0.5] });
  txt(s, "A proof of layer 1 does not imply layer 2: the ideal output itself can leak.", { x: 0.6, y: 6.15, w: 12.13, h: 0.35, fontSize: 13, italic: true, color: RED });
  src(s, "research_management/reports/security_refocus_proposal_v7_2026-12-01.md §1, §2, §6");
}

// 4. Problem
{
  const s = slide("Problem: find similar patients without opening genomes", "2  Problem",
    "Even a 1-bit answer is an oracle. The three attack shapes are published (Shimizu 2015, Edge & Coop 2020, Ney et al. 2020, Pagnin et al. 2014); here they are motivation, not a contribution.");
  tags(s, ["ANALYSIS"]);
  bcard(s, 0.6, 1.35, 5.75, 2.55, "Setting", [
    "A clinician holds a rare-variant carrier vector q ∈ {0,1}^L; hospitals hold patients x_i ∈ {0,1}^L (L = 4096 or 8192).",
    "Question: is Jaccard J(q, x_i) ≥ τ = a/b? Answer: one bit per record (Mode B) or one bit per cohort (Mode A).",
    "Neither q nor x_i may be revealed; the genome cannot be revoked.",
  ], BLUE, { bs: 12.5 });
  card(s, 0.6, 4.05, 5.75, 2.45, "Division-free test (depth 1 in BFV)",
    "J ≥ a/b  ⇔  Z_i = (a+b)·<q, x_i> − a·(|q| + |x_i|) ≥ 0\n\nGuard 1: 1 ≤ |q|, |x_i|.  Guard 2: max(2aw, (b−a)w) ≤ (t−1)/2 for weights ≤ w.\nNot claimed as new (Shimizu 2015 Def. 1; Essex 2019).", BLUE, { bs: 13 });
  const rows = [
    [TH("Abuse of the 1-bit oracle"), TH("Query"), TH("Bit equals x_ij when")],
    [TD("Single-locus probe"), TD("q = e_j"), TD("τ ≤ 1/|x_i|")],
    [TD("Zero padding"), TD("q = {j} ∪ dummies not carried by target"), TD("τ ≤ 1/(|q| + |x_i| − 1)")],
    [TD("Positive padding / group testing"), TD("q = {j} ∪ r known alleles of the target ∪ dummies"), TD("r = ceil(τ(|q|+|x_i|)/(1+τ)) − 1")],
  ];
  table(s, rows, { x: 6.6, y: 1.35, w: 6.13, colW: [1.7, 2.18, 2.25], rowH: [0.4, 0.55, 0.75, 0.9] });
  card(s, 6.6, 4.2, 6.13, 2.3, "Why it matters",
    "Mode B with q = e_j and τ ≤ 1/max_i |x_i| opens column j for all N patients in one query. Mode A with q = x_target is a membership oracle (Beacon-like). A policy must stop this, not trust the client.", RED, { bs: 12.5 });
  src(s, "attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.md §1 (lemma, probe, padding); proposal v7 §3d");
}

// 5. Threat model
{
  const s = slide("Threat model for the single-key stage", "2  Problem",
    "Single-key: the hospital that owns the database holds the secret key. The clinician is the main adversary. Non-collusion assumptions are explicit and are necessary but not sufficient for query privacy (slide 11).");
  tags(s, ["ANALYSIS"]);
  const rows = [
    [TH("Party"), TH("Holds"), TH("Behaviour"), TH("Sees")],
    [TD("Key-holding hospital", { bold: true }), TD("Its records x_i; secret key"), TD("Semi-honest"), TD("Decrypted Z_i, |q|, check value γ; τ = a/b; clinician identity (for the budget)")],
    [TD("Cloud", { bold: true }), TD("Ciphertexts only"), TD("Semi-honest"), TD("[[q]], [[x_i]], [[Z_i]]: protected by IND-CPA of RLWE")],
    [TD("Clinician (querier)", { bold: true }), TD("q; chooses τ"), TD("Main adversary: may send non-binary q, false norms, adaptive τ"), TD("Bit per record (Mode B) or OR bit (Mode A); pass / fail of the check")],
  ];
  table(s, rows, { x: 0.6, y: 1.35, w: 12.13, colW: [2.3, 2.4, 3.4, 4.03], rowH: [0.4, 0.62, 0.55, 0.62] });
  bcard(s, 0.6, 3.8, 6.0, 2.75, "Assumptions (written explicitly)", [
    "Cloud ⟂ hospital: if the cloud forwards [[q]], the key holder decrypts it.",
    "Whoever picks the check coins r does not collude with the clinician.",
    "Clinicians are authenticated and non-anonymous (no Sybil accounts), so the budget B is meaningful.",
  ], BLUE, { bs: 12.5 });
  bcard(s, 6.85, 3.8, 5.88, 2.75, "Out of scope in this stage (limitations)", [
    "Malformed ciphertexts with engineered noise (IND-CPA^D: Cheon et al. CCS 2024; Checri et al. CRYPTO 2024).",
    "The key holder learns c_i = <q, x_i> and |q| (slide 11). Fixed only in Stage 2, where no party decrypts Z_i.",
  ], RED, { bs: 12.5 });
  src(s, "proposal v7 §3a (roles, non-collusion, gaps), §3c (adversary classes in Stage 2)");
}

// 6. Design
{
  const s = slide("Stage 1 design: one depth-1 BFV circuit, checks at the key holder", "3  Approach",
    "Cloud computes three ciphertexts per query/record: Z_i, |q| and the binary check γ. The key holder decrypts them, applies the policy in plaintext and releases only the bit. Stage 2 is a plan only.");
  tags(s, ["PLAN"]);
  const boxes = [
    ["Clinician", "Encrypts q once.\nDoes NOT send |q|."],
    ["Cloud (BFV, n = 8192)", "[[c_i]]: 1 ct×ct + 12 rotations (+1 automorphism if L = 8192)\n[[|q|]]: same rotations, once per query\n[[γ]]: binary check, k = 3"],
    ["Key-holding hospital", "Decrypts γ, |q|, Z_i.\nChecks γ = 0, w_min ≤ |q| ≤ w_max, τ ≥ τ_min, budget B."],
    ["Clinician", "Receives b_i = [Z_i ≥ 0] (Mode B) or OR over i (Mode A)."],
  ];
  const bw = [2.3, 3.6, 3.2, 2.3], gap = 0.24;
  let x = 0.6;
  boxes.forEach((b, i) => {
    s.addShape(pres.shapes.RECTANGLE, { x, y: 1.4, w: bw[i], h: 2.35, fill: { color: PALE }, line: { color: BLUE, width: 1 } });
    txt(s, b[0], { x: x + 0.1, y: 1.48, w: bw[i] - 0.2, h: 0.45, fontSize: 13.5, bold: true, color: BLUE, align: "center", valign: "middle" });
    txt(s, b[1], { x: x + 0.12, y: 1.98, w: bw[i] - 0.24, h: 1.7, fontSize: 11.5, color: INK, align: "center" });
    if (i < boxes.length - 1) arrow(s, x + bw[i] + 0.02, 2.55, gap - 0.04);
    x += bw[i] + gap;
  });
  card(s, 0.6, 3.95, 6.6, 2.6, "Circuit (all at multiplicative depth 1)",
    "[[Z_i]] = (a+b)·[[c_i]] − a·[[|q|]] − a·[[|x_i|]]\n[[|x_i|]] broadcast offline over the L panel slots; same row layout for all three terms.\n[[γ]] = slot-sum( (r·q) · (q − m) ),  m_j = 1 only on active panel slots; 0 on unassigned reserved slots and j ≥ L (REV17 M1).\nr is drawn after [[q]] arrives; k = 3 independent checks.", BLUE, { bs: 12 });
  card(s, 7.45, 3.95, 5.28, 2.6, "Stage 2 direction (plan only)",
    "Three hospitals, 3-of-3 collective key (no dealer). Enc2Share with noise flooding turns [[Z_i]], [[|q|]], [[γ]] into additive shares; one comparison in MPC releases the bit. Goal: no party ever sees Z_i or |q|; simulation proof (semi-honest).", PURPLE, { bs: 12.5 });
  src(s, "proposal v7 §3a (policy table, check design, layout), §3c; slot layout from attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_addendum_v1_2026-11-27.md §1b–1d");
}

// 7. Policy table
{
  const s = slide("Query policy enforced by the system, not by client honesty", "3  Approach",
    "Each policy, where it is enforced, its cost and what it reveals to the key holder. Soundness numbers from T2 (SYNTHETIC algebra). Prior art column: these mechanisms are published.");
  tags(s, ["SYNTHETIC", "LITERATURE"]);
  const rows = [
    [TH("Policy"), TH("Mechanism"), TH("Cost"), TH("Key holder learns"), TH("Already published in")],
    [TD("|q| recomputed"), TD("Cloud sums the slots of [[q]]; clinician sends no norm"), TD("Depth +0; 12–13 rotations per query"), TD("|q|"), TD("Shimizu 2015 Alg. 1; EdalatNejad 2023 Alg. 5")],
    [TD("Random binary check"), TD("γ = Σ_j r_j q_j (q_j − m_j); reject if γ ≠ 0"), TD("1 pt×ct + 1 ct×ct, depth 1, per query (×k)"), TD("Pass / fail"), TD("EdalatNejad 2023 §6.3")],
    [TD("w_min ≤ |q| ≤ w_max"), TD("Plaintext compare after decryption"), TD("—"), TD("|q|"), TD("Query-size restriction: Denning et al. 1979 (Tracker)")],
    [TD("τ_min > 1/w_min (strict, w_min ≥ 2)"), TD("a·w_min > b on public τ"), TD("—"), TD("τ (public)"), TD("Partly: Shimizu 2015 assumes θ ≥ 0.7")],
    [TD("Query budget B"), TD("Counter per clinician; a failed check costs one unit"), TD("—"), TD("Identity"), TD("Raisaro 2017; Salem 2019")],
  ];
  table(s, rows, { x: 0.6, y: 1.35, w: 12.13, colW: [2.2, 3.3, 2.45, 1.5, 2.68], rowH: [0.38, 0.58, 0.58, 0.45, 0.58, 0.58] });
  bcard(s, 0.6, 4.75, 12.13, 1.8, "Soundness of the binary check (T2, SYNTHETIC algebra)", [
    "False pass of a non-binary q: exactly 1/t per check (t prime): 2^−16 at t = 65,537; 2^−19.98 at t = 1,032,193. Budget alone (k = 1, B = 20) gives only 2^−11.7 / 2^−15.7.",
    "k = 3 independent checks: ≤ 2^−48 and 2^−59.9 per query. Fiat–Shamir coins r = H([[q]], i) can be ground offline: need k = 8 (t = 65,537) or k = 7 (t = 1,032,193).",
    "The mask m forces unused slots (j ≥ L and unassigned reserved slots) to 0, so a malicious client cannot pad |q| with free zero-carrier slots.",
  ], BLUE, { bs: 12 });
  src(s, "proposal v7 §3a; attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.md §2 (b), Fiat–Shamir; literature/notes/lit2_probe_attack_novelty_v2_2026-11-27.md §2");
}

// 8. Algebra: what is stopped
{
  const s = slide("What the policy stops, and what it does not", "3  Approach",
    "Lemma: bit = 1 iff c ≥ ceil(τ(u+v)/(1+τ)). τ_min blocks every query with overlap c ≤ 1. Group testing (c ≥ 2) and positive padding remain. Chart: prior knowledge r_min needed for one exact allele read, from the T2 table (algebra, not data).");
  tags(s, ["SYNTHETIC"]);
  const rows = [
    [TH("Query shape"), TH("Blocked?"), TH("Evidence (T2)")],
    [TD("Probe e_j, zero padding (overlap c ≤ 1)"), TD("Yes, by τ_min > 1/w_min", { color: GREEN, bold: true }), TD("82,791,960 cases, 0 violations")],
    [TD("Group testing (c ≥ 2)"), TD("No", { color: RED, bold: true }), TD("w_min = 20, τ = 1/19, u = 20, v = 2, c = 2 → J = 1/10 ≥ τ")],
    [TD("Positive padding (attacker knows r alleles)"), TD("No, if v ≥ τ·w_min", { color: RED, bold: true }), TD("r_min closed form, 82,800 cases vs brute force")],
  ];
  table(s, rows, { x: 0.6, y: 1.35, w: 6.3, colW: [2.45, 1.65, 2.2], rowH: [0.38, 0.62, 0.72, 0.72] });
  card(s, 0.6, 3.95, 6.3, 2.6, "Reading",
    "r_min = ceil(max(τ(w_min+v)/(1+τ), τv)) − 1 known alleles, for v ≥ τ·w_min.\nRecords with v < τ·w_min cannot be probed, but they also never match any valid query (utility blind spot).\nFor one target at the same τ and a strong attacker: can be probed ⇔ can be found. The policy raises the prior knowledge needed; it does not close the leak.", AMBER, { bs: 12 });
  const v = ["5", "12", "32", "60", "100", "238", "500"];
  s.addChart(pres.charts.LINE, [
    { name: "τ = 1/5", labels: v, values: [4, 5, 8, 13, 19, 47, 99] },
    { name: "τ = 1/10", labels: v, values: [2, 2, 4, 7, 10, 23, 49] },
    { name: "τ = 1/20", labels: v, values: [1, 1, 2, 3, 5, 12, 24] },
  ], Object.assign(chartBase("r_min vs record weight v = |x_i| (w_min = 20)"), {
    x: 7.15, y: 1.35, w: 5.58, h: 3.85, chartColors: [BLUE, GREEN, AMBER], lineSize: 2, lineDataSymbol: "circle", lineDataSymbolSize: 6,
    showValue: false, valAxisMinVal: 0, valAxisMaxVal: 110,
    showCatAxisTitle: true, catAxisTitle: "v = |x_i| (record weight)", catAxisTitleFontSize: 10, catAxisTitleColor: GRAY,
    showValAxisTitle: true, valAxisTitle: "known alleles needed", valAxisTitleFontSize: 10, valAxisTitleColor: GRAY,
  }));
  {
    const h = (t) => TH(t, { fontSize: 9.5 }), d = (t, o = {}) => TD(t, Object.assign({ fontSize: 9.5, align: "center" }, o));
    table(s, [
      [h("v ="), h("5"), h("12"), h("32"), h("60"), h("100"), h("238"), h("500")],
      [d("τ = 1/5", { bold: true, color: BLUE }), d("4"), d("5"), d("8"), d("13"), d("19"), d("47"), d("99")],
      [d("τ = 1/10", { bold: true, color: GREEN }), d("2"), d("2"), d("4"), d("7"), d("10"), d("23"), d("49")],
      [d("τ = 1/20", { bold: true, color: AMBER }), d("1"), d("1"), d("2"), d("3"), d("5"), d("12"), d("24")],
    ], { x: 7.15, y: 5.3, w: 5.58, colW: [0.94, 0.66, 0.66, 0.66, 0.66, 0.66, 0.67, 0.67], rowH: 0.3 });
  }
  src(s, "attack_algebra_check_SYNTHETIC_2026-11-27/attack_algebra_check_SYNTHETIC_2026-11-27.md §1 (r_min table), §4 (2c, 2e, 3b; 31/33 PASS, 2 intended FAIL = old claims shown wrong); proposal v7 Lampiran B.3");
}

// 9. Implementation findings
{
  const s = slide("Implementation findings in BFV SIMD (OpenFHE 1.6.1)", "4  Interim results",
    "Our own numbers on SYNTHETIC vectors. They matter for both stages: what sits in the other 8191 slots, and which evaluation order survives the noise budget at depth 1.");
  tags(s, ["SYNTHETIC"]);
  const rows = [
    [TH("#"), TH("Finding"), TH("Numbers"), TH("Consequence")],
    [TD("1", { align: "center" }), TD("With norms only in slot 0, slots 1..n−1 of [[Z]] hold (a+b)·<q, x>"), TD("4095 / 8191 slots (L = 4096); 8191 / 8191 (L = 8192)"), TD("Broadcast [[|x_i|]] over the panel; same row layout for all terms. A mismatched layout leaks −a|q| in row 2 (kept as negative control)")],
    [TD("2", { align: "center" }), TD("Multiplicative mask ×e0 after ct×ct breaks decryption"), TD("0 / 20 correct at t = 1,032,193, depth 1, log2 q = 120; 20 / 20 at t = 65,537 or depth 2 (log2 q = 180)"), TD("Stage 2 masking must be additive (20 / 20) or use depth 2 (ciphertext 256.8 → 385.0 KiB)")],
    [TD("3", { align: "center" }), TD("Binary-check order matters"), TD("Literal (q·q − q)·r: 0–1 / 20 correct at t = 1,032,193, depth 1. (r·q)·(q − m): 20 / 20 in every cell"), TD("The literal order would reject 19 / 20 honest queries; use plaintext multiply first")],
    [TD("4", { align: "center" }), TD("Unused slots (L = 4096) escape a {0,1} check"), TD("Ones in slots 4096–4114: pass 20 / 20 with m = all-ones; rejected 20 / 20 with m = 1 on the panel only"), TD("Mask m in the check (slide 6); m_j = 0 also on unassigned reserved slots inside [0, L) (REV17 M1)")],
  ];
  table(s, rows, { x: 0.6, y: 1.35, w: 12.13, colW: [0.45, 3.3, 4.0, 4.38], rowH: [0.38, 0.9, 0.9, 0.9, 0.78] });
  txt(s, "Also: OpenFHE 1.6.1 has no EvalRotateRows. Slot sum = EvalRotate(+2^k, k = 0..11) and, for L = 8192, one EvalAutomorphism(16383). 20 repetitions per cell: an empirical noise margin, not a noise analysis.", { x: 0.6, y: 5.4, w: 12.13, h: 0.7, fontSize: 12.5, color: INK });
  src(s, "openfhe_feasibility_v2_SYNTHETIC_2026-11-25/ (.md + notes v2: slot leakage, masking); attack_algebra_check_SYNTHETIC_2026-11-27/ (.md §3: check order, unused slots; addendum v1 §1b–1d: layout)");
}

// 10. BFV cost
{
  const s = slide("BFV correctness and cost so far (single-key, SYNTHETIC vectors)", "4  Interim results",
    "Median ms per operation at t = 1,032,193 (L = 4096 vs 8192). Exact on every pair. Not yet on REAL data and without the policy checks in the timed path.");
  tags(s, ["SYNTHETIC"]);
  const cats = ["encrypt vector", "ct×ct multiply", "slot sum", "affine Z (one τ)", "online per pair"];
  s.addChart(pres.charts.BAR, [
    { name: "L = 4096", labels: cats, values: [4.485, 6.839, 14.846, 0.318, 31.023] },
    { name: "L = 8192", labels: cats, values: [4.478, 6.811, 16.139, 0.32, 32.33] },
  ], Object.assign(chartBase("Median time per operation (ms), t = 1,032,193"), {
    x: 0.6, y: 1.35, w: 7.0, h: 5.15, barDir: "col", barGrouping: "clustered", chartColors: [BLUE, GREEN],
    dataLabelFormatCode: "0.0", dataLabelPosition: "outEnd", valAxisMinVal: 0, valAxisMaxVal: 36,
  }));
  const rows = [
    [TH("Item"), TH("Value")],
    [TD("Correctness"), TD("1,904 Z evaluations, 4 configurations: 0 mismatches in <q,x>, Z and bit")],
    [TD("Ciphertext"), TD("256.8 KiB; per patient (vector + norm) 513.7 KiB")],
    [TD("Keys"), TD("Relinearisation 513.1 KiB; rotation keys 6.01 MiB (L = 4096), 6.51 MiB (L = 8192)")],
    [TD("Parameters"), TD("n = 8192, log2 q = 120, HEStd_128_classic, t ∈ {65,537; 1,032,193}")],
    [TD("Machine"), TD("i5-9400, OMP_NUM_THREADS = 1")],
  ];
  table(s, rows, { x: 7.85, y: 1.35, w: 4.88, colW: [1.3, 3.58], rowH: [0.36, 0.72, 0.55, 0.72, 0.55, 0.4] });
  card(s, 7.85, 4.85, 4.88, 1.65, "Caveats", "“Online per pair” re-encrypts the query for every pair (about 9 ms less when the query is encrypted once). Policy checks not timed yet. Single-key: decryption here is test-only.", AMBER, { bs: 11.5 });
  src(s, "experiments/results/openfhe_feasibility_v2_SYNTHETIC_2026-11-25/openfhe_bfv_feasibility_SYNTHETIC_v2_2026-11-25.md (timing, sizes, exactness); notes v2 (per-pair caveat)");
}

// 11. Leakage of q
{
  const s = slide("Leakage: in Stage 1 the key holder recovers much of q", "4  Interim results",
    "Independent review REV16. Algebra is direct; the recovery rates are the reviewer's own SYNTHETIC computation (in memory, calibrated to WP1 REAL N, L and mean |x_i|; 10 repeats; one query). Not stored in experiments/results/.");
  tags(s, ["SYNTHETIC (reviewer)", "ANALYSIS"]);
  bcard(s, 0.6, 1.35, 5.4, 3.05, "Why (algebra)", [
    "Key holder knows Z_i, a, b, |x_i| → c_i = (Z_i + a(|q| + |x_i|)) / (a+b) exactly, for every record.",
    "|q| = max_i(−Z_i/a − |x_i|) whenever some record has c_i = 0, even without decrypting [[|q|]] (such a record existed in 10/10 repeats).",
    "Each record with c_i = 0 proves q_j = 0 on all of supp(x_i) (zero-row peeling); intersections / LP then fix q_j = 1.",
  ], RED, { bs: 12 });
  bcard(s, 0.6, 4.55, 5.4, 2.0, "Mitigation", [
    "ρ·Z_i + s randomisation: not feasible in depth-1 BFV (Guard 2 uses nearly all of t; e.g. τ = 1/5, w = 500 → ρ ≤ 258).",
    "Optional cloud shuffle π: partial only. Formal fix: Stage 2 (nobody decrypts Z_i).",
  ], AMBER, { bs: 11.5 });
  const cats = ["JPT-like\nN 104, L 4096\n|q| 60", "JPT-like\nN 104, L 4096\n|q| 20", "EAS-like\nN 504, L 4096\n|q| 20", "EAS-like\nN 504, L 8192\n|q| 32", "ALL 1 hosp.\nN 835, L 4096\n|q| 20", "ALL-like\nN 2504, L 4096\n|q| 20"];
  s.addChart(pres.charts.BAR, [
    { name: "polymorphic loci proven 0 (%)", labels: cats, values: [50.0, 80.4, 92.0, 87.6, 95.4, 98.2] },
    { name: "query alleles q_j = 1 recovered exactly, peeling (%)", labels: cats, values: [0.0, 0.0, 55.5, 4.7, 97.5, 99.5] },
  ], Object.assign(chartBase("One query, single key holder (SYNTHETIC, reviewer)"), {
    x: 6.2, y: 1.35, w: 6.53, h: 5.2, barDir: "col", barGrouping: "clustered", chartColors: [GRAY, RED],
    dataLabelFormatCode: "0.0", dataLabelPosition: "outEnd", dataLabelFontSize: 9, valAxisMinVal: 0, valAxisMaxVal: 110, catAxisLabelFontSize: 9,
  }));
  src(s, "internal_review/reviews/review_REFOCUS1_v6_targeted_v1_2026-12-01.md M2 (table, reviewer SYNTHETIC); proposal v7 §3a (algebra checked by the coordinator)");
}

// 12. Paillier baseline
{
  const s = slide("Additive-HE baseline (Paillier): first feasibility numbers", "4  Interim results",
    "PAIL1 (1 Dec, SYNTHETIC): only the evaluation of [[Z_i]] with the clinician's key. A lower bound on the protocol steps, not an optimised implementation. The clinician sees Z_i exactly. Fair comparison with BFV is WP4b. Accepted by independent review REV18.");
  tags(s, ["SYNTHETIC", "ACCEPTED (REV18)"]);
  card(s, 0.6, 1.35, 5.6, 2.15, "Baseline (WP4b-A)",
    "Paillier 3072-bit, clinician holds the key. Clinician sends L + 1 ciphertexts. The hospital computes on its plaintext x_i\n[[Z_i]] = (a+b)·Σ_{j ∈ supp(x_i)} [[q_j]] − a·[[|q|]] − a·|x_i|\nand re-randomises with a fresh r^N per record (REV16b). ρ·Z_i + s withdrawn (REV16 K1).\nAccepted by independent review (REV18, internal_review/reviews/review_PAIL1_paillier_v1_2026-12-01.md).", BLUE, { bs: 11.5 });
  bcard(s, 0.6, 3.62, 5.6, 2.93, "Read with care", [
    "Lower bound for the protocol steps (1-bit release and malicious-clinician protection only add cost); NOT an optimised implementation: phe (Python), one core, no offline r^N, no CRT, no packing.",
    "No output privacy yet: the clinician decrypts Z_i exactly (no 1-bit release).",
    "|q| is sent by the clinician and not verified; no binary-check / zero-knowledge proof.",
    "Not a fair comparison with BFV: that is WP4b (same Z_i score function, evaluation only, on REAL data).",
  ], RED, { bs: 11, gap: 4 });
  const H = (t) => TH(t, { fontSize: 10.5 }), D = (t, o = {}) => TD(t, Object.assign({ fontSize: 10.5 }, o)), C = (t, o = {}) => D(t, Object.assign({ align: "center" }, o));
  const rows = [
    [H("Paillier (PAIL1)"), H("L = 4096"), H("L = 8192")],
    [D("Correctness"), { text: "240 / 240 pairs: 0 mismatch in Z and bit", options: { colspan: 2, fontSize: 10.5, align: "center", valign: "middle", color: INK } }],
    [D("Encrypt query (L ciphertexts), s"), C("104.65"), C("208.07")],
    [D("Query size (L + 1 ciphertexts)"), C("3.00 MiB"), C("6.00 MiB")],
    [D("Per record at hospital, ms"), { text: "26.0–29.7 (|x_i| 20–250); re-randomisation ≈ 25.5 of it", options: { colspan: 2, fontSize: 10.5, align: "center", valign: "middle", color: INK } }],
    [D("Reply per record"), { text: "768 B (one ciphertext)", options: { colspan: 2, fontSize: 10.5, align: "center", valign: "middle", color: INK } }],
  ];
  table(s, rows, { x: 6.45, y: 1.35, w: 6.28, colW: [2.6, 1.84, 1.84], rowH: [0.34, 0.4, 0.36, 0.36, 0.5, 0.36] });
  const rows2 = [
    [H("BFV, OFHE1 v2 (other setting)"), H("L = 4096"), H("L = 8192")],
    [D("Encrypt one vector, ms"), C("4.485"), C("4.478")],
    [D("Online per pair, ms"), C("31.02"), C("32.33")],
    [D("Ciphertext per vector"), C("256.8 KiB"), C("256.8 KiB")],
  ];
  table(s, rows2, { x: 6.45, y: 3.85, w: 6.28, colW: [2.6, 1.84, 1.84], rowH: [0.34, 0.34, 0.34, 0.34] });
  card(s, 6.45, 5.3, 6.28, 1.25, "Not directly comparable",
    "BFV: OpenFHE C++, both sides encrypted, cloud computes, 1-bit design. Paillier: Python phe, hospital computes on plaintext x_i, Z_i released. Same machine (i5-9400, one thread), SYNTHETIC vectors in both.", AMBER, { bs: 10.5 });
  src(s, "experiments/results/paillier_feasibility_SYNTHETIC_2026-12-01/paillier_feasibility_SYNTHETIC_v2_2026-12-01.md + _notes_v1_2026-12-01.md; openfhe_feasibility_v2_SYNTHETIC_2026-11-25/; REV16 / REV16b review files");
}

// 13. Contribution: published
{
  const s = slide("Contribution, honestly (1/2): what is already published", "5  Contribution",
    "Literature check WP9 (27 Nov) plus two independent reviews. None of these components is claimed as new; Stage 1 cites them.");
  tags(s, ["LITERATURE"]);
  const rows = [
    [TH("Component of our Stage 1"), TH("Prior art (location)")],
    [TD("Division-free Jaccard / Tversky threshold offset"), TD("Shimizu et al. 2015 (Def. 1: thresholded Tversky index, α = β = 1, θ = a/b); Essex 2019; in BFV: EdalatNejad et al. 2023 (Alg. 5)")],
    [TD("Server recomputes |q| from [[q]]"), TD("Shimizu 2015 (Alg. 1, step 5b); EdalatNejad 2023 (Alg. 5)")],
    [TD("Random binary check in BFV without zero knowledge"), TD("EdalatNejad 2023 (§6.3, Alg. 4)")],
    [TD("Attacks on a 1-bit threshold / distance oracle"), TD("Shimizu 2015 (Thm S1, after a “hit” query); Pagnin et al. 2014; Edge & Coop 2020; Ney et al. 2020")],
    [TD("Query and database both encrypted in the cloud (lattice HE)"), TD("SQUiD, Blindenbach et al. 2024 (Fig. 4D); Kim & Lauter 2015")],
    [TD("BFV vs additive HE comparison"), TD("EdalatNejad 2023 (Fig. 8); Titus et al. 2018")],
    [TD("“Privacy–utility trade-off” as a claim"), TD("Venkatesaramani et al. 2023; Shimizu 2015 (Fig. 3)")],
    [TD("1-bit release; Enc2Share; query budget; threshold PSI"), TD("Salem et al. 2019, Pratapa & Essex 2024; Mouchet et al. 2021; Raisaro et al. 2017; Ghosh & Simkin 2019")],
  ];
  table(s, rows, { x: 0.6, y: 1.35, w: 12.13, colW: [4.6, 7.53], rowH: [0.38, 0.5, 0.5, 0.45, 0.55, 0.5, 0.45, 0.45, 0.55] });
  src(s, "literature/notes/lit2_probe_attack_novelty_v2_2026-11-27.md §1.3, §2, §5.1, Bagian 6 (identifiers); proposal v7 §3e table A; CLAUDE.md §4 #9–#10, §7 (2026-11-12)");
}

// 14. Contribution: remaining
{
  const s = slide("Contribution, honestly (2/2): what remains is narrow", "5  Contribution",
    "Decision of 1 Dec: Stage 1 is positioned as a narrow systems / empirical study with every component cited. Three candidates, each with its risk. Most of the security contribution sits in Stage 2.");
  tags(s, ["ANALYSIS"]);
  const rows = [
    [TH("Candidate"), TH("Content"), TH("Status"), TH("Risk")],
    [TD("1  Policy floor (w_min, τ_min) at small τ", { bold: true }), TD("Extends Shimizu's hit-query analysis (θ ≥ 0.7, hits rare) to small τ on very sparse REAL rare-variant vectors, where hits are easy. r_min vs utility blind spot."), TD("Algebra done (SYNTHETIC). REAL curve not measured."), TD("Negative result; short derivation; may read as Shimizu + Tracker")],
    [TD("2  BFV SIMD implementation lessons", { bold: true }), TD("Slot copies, mask m, check order, layout (slide 9)."), TD("Measured (SYNTHETIC)."), TD("May be known to practitioners; novelty not searched specifically")],
    [TD("3  Controlled evaluation on rare variants", { bold: true }), TD("1000G REAL, L ∈ {4096, 8192}, Jaccard threshold, 128-bit security on both sides of the comparison, parameters fully reported."), TD("Data ready (WP1b). Paillier feasibility done (SYNTHETIC). REAL runs pending."), TD("No “first” claim without a targeted search")],
  ];
  table(s, rows, { x: 0.6, y: 1.35, w: 12.13, colW: [2.8, 4.73, 2.3, 2.3], rowH: [0.38, 1.0, 0.75, 0.95] });
  card(s, 0.6, 4.65, 6.0, 1.9, "Framing",
    "The combined design (offset + policies in one depth-1 circuit) is a presentation frame, not a separate claim: only Z_i, |q| and γ are in the circuit; the rest are plaintext checks at the key holder.", BLUE, { bs: 12 });
  card(s, 6.85, 4.65, 5.88, 1.9, "Where the security weight is",
    "Stage 2: composition of collective key + Enc2Share + MPC with the same query policy, a semi-honest simulation proof, derived flooding parameters, and leakage measured with attacks.", PURPLE, { bs: 12 });
  src(s, "proposal v7 §3e (B, C); research_management/STATUS.md (1 Dec decision, option 1)");
}

// 15. WP1b
{
  const s = slide("Data ready: fixed panels and carrier matrices (WP1b)", "4  Interim results",
    "WP1b ran on 1 Dec on the REAL VCF with the approved rare-variant rule. Fixed, label-free panel rule; 64 reserved slots for spike-in loci; empty records removed. Accepted by independent review REV17 (internal_review/reviews/review_WP1b_carrier_v1_2026-12-01.md), 0 mismatches vs raw VCF. Pilot spike-in AUC is NOT a result: |x_i| alone gives AUC about 0.97 (EAS / ALL, L = 4096). REV17 M1: unassigned reserved slots must get m_j = 0 in WP4.");
  tags(s, ["REAL", "SYNTHETIC_PILOT"]);
  const cats = ["JPT (N 104)", "EAS (N 504)", "ALL (N 2,478 / 2,503)"];
  s.addChart(pres.charts.BAR, [
    { name: "L = 4096", labels: cats, values: [61, 15, 6] },
    { name: "L = 8192", labels: cats, values: [125, 31, 12] },
  ], Object.assign(chartBase("Median active variants |x_i| per record (REAL)"), {
    x: 0.6, y: 1.35, w: 5.6, h: 4.1, barDir: "col", barGrouping: "clustered", chartColors: [BLUE, GREEN],
    dataLabelFormatCode: "0", dataLabelPosition: "outEnd", valAxisMinVal: 0, valAxisMaxVal: 140,
  }));
  txt(s, "Max |x_i| (L = 4096 / 8192): JPT 93 / 168, EAS 36 / 73, ALL 32 / 53; all ≤ 500.\nAccepted by independent review (REV17, internal_review/reviews/review_WP1b_carrier_v1_2026-12-01.md).", { x: 0.6, y: 5.55, w: 5.6, h: 0.8, fontSize: 11.5 });
  bcard(s, 6.45, 1.35, 6.28, 2.95, "Carrier matrices (REAL)", [
    "VCF validated: 1,103,547 records, all CHROM 22, 0 non-PASS; split multiallelic site excluded.",
    "Panel = L − 64 background loci by salted hash rank + 64 reserved slots; all ClinVar P/LP keys kept out of the background.",
    "Guard 1: ALL drops 26 empty records (L = 4096) and 1 (L = 8192); JPT, EAS none.",
    "Spot-check: 120 columns re-derived from the raw VCF, 0 mismatches.",
    "REV17 M1: unassigned reserved slots are all-zero columns; WP4 must set m_j = 0 there, or they become free dummy slots for padding (depth +0).",
  ], GREEN, { bs: 11, gap: 3 });
  bcard(s, 6.45, 4.45, 6.28, 2.1, "Planted signatures (decision open)", [
    "ClinVar chr22: 3,620 P/LP SNVs, 43 in 1000G, at most 5 per gene → a 20-locus single-gene signature is not available from 1000G loci.",
    "Pilot planting (SYNTHETIC_PILOT, on a copy) is too easy: AUC 0.997–1.0; the record weight alone already gives AUC ≈ 0.97 on EAS / ALL, L = 4096 (JPT 0.85; REV17 M2). Next: a realistic design (allelic heterogeneity, lower penetrance).",
  ], AMBER, { bs: 11.5, gap: 4 });
  src(s, "experiments/results/wp1b_carrier_REAL_2026-12-01/wp1b_carrier_REAL.md §1–§5; gm_feasibility_REAL.md; process_log/03_spotcheck_REAL.txt; spikein_SYNTHETIC_PILOT/wp1b_spikein_SYNTHETIC_PILOT.md");
}

// 16. At a glance
{
  const s = slide("Interim results at a glance", "4  Interim results",
    "One line per result: data label, state, and where it lives. 'Reviewed' = an independent review thread checked it (not the author).");
  const G = (t) => TD(t, { color: GREEN, bold: true, align: "center" }), A = (t) => TD(t, { color: AMBER, bold: true, align: "center" }), P = (t) => TD(t, { color: PURPLE, bold: true, align: "center" }), Q = (t) => TD(t, { color: GRAY, bold: true, align: "center" });
  const rows = [
    [TH("Result"), TH("Label"), TH("State"), TH("Path (experiments/results/ unless noted)")],
    [TD("Rare-variant definition, three tiers (WP1)"), G("REAL"), TD("Done; checked in PR2 reviews"), TD("wp1_maf_REAL_2026-11-15/")],
    [TD("MAF validity check (INFO/AC recount)"), G("REAL"), TD("Done; checked in PR2 reviews"), TD("maf_validation_REAL_2026-11-24/")],
    [TD("gnomAD sensitivity check (v2: CHROM / build checks)"), G("REAL"), TD("Done, reviewed (REV8)"), TD("maf_external_reference_v2_REAL_2026-11-25/")],
    [TD("ClinVar P/LP availability on chr22"), G("REAL"), TD("Done"), TD("clinvar_chr22_REAL_2026-11-15/")],
    [TD("Fixed panels + carrier matrices (WP1b)"), G("REAL"), TD("Done 1 Dec; accepted (REV17)"), TD("wp1b_carrier_REAL_2026-12-01/")],
    [TD("BFV feasibility: exactness, cost, slots, masking"), A("SYNTHETIC"), TD("Done; answers review REV9"), TD("openfhe_feasibility_v2_SYNTHETIC_2026-11-25/")],
    [TD("Attack algebra + binary-check order"), A("SYNTHETIC"), TD("Reviewed (REV13); addendum not reviewed"), TD("attack_algebra_check_SYNTHETIC_2026-11-27/ (+ addendum)")],
    [TD("q recovery by the key holder (Stage 1)"), A("SYNTHETIC"), TD("Reviewer's computation"), TD("internal_review/reviews/review_REFOCUS1_v6_targeted_v1_2026-12-01.md")],
    [TD("ρZ + s infeasible; Paillier needs re-randomisation"), P("ANALYSIS"), TD("From reviews REV16 + REV16b"), TD("internal_review/reviews/review_REFOCUS1_v6_targeted_… (REV16) and …_v7_recheck_… (REV16b)")],
    [TD("Paillier baseline: Z_i evaluation, cost lower bound"), A("SYNTHETIC"), TD("Done 1 Dec; accepted (REV18)"), TD("paillier_feasibility_SYNTHETIC_2026-12-01/")],
  ];
  table(s, rows, { x: 0.6, y: 1.35, w: 12.13, colW: [4.2, 1.25, 2.2, 4.48], rowH: 0.45, fontSize: 11.5 });
  src(s, "research_management/STATUS.md (review state); files listed above");
}

// 17. Missing
{
  const s = slide("What is still missing", "6  Gaps and next steps",
    "Honest list. The first three block a Stage 1 result; the last ones belong to Stage 2.");
  bcard(s, 0.6, 1.35, 6.0, 5.2, "Blocking Stage 1 results", [
    "No BFV run on REAL data yet (WP4), and the policy cost (|q| recompute, k = 3 checks) is not measured.",
    "WP4a not started: plaintext similarity on planted pairs (TPR and FPR), τ calibration on held-out individuals, small attack curves (prior knowledge vs success) on REAL data.",
    "Planted-signature design open: single gene vs multi-gene, k, number of cases, split. The pilot is too easy (|x_i| alone: AUC ≈ 0.97 on EAS / ALL, L = 4096); next is allelic heterogeneity and lower penetrance.",
    "Fair BFV vs Paillier comparison (WP4b) not done; Paillier still releases Z_i. Mask must exclude unassigned reserved slots (REV17 M1).",
    "Three targeted literature searches before writing (policy floor, BFV slot findings, HE + Jaccard + rare variants).",
  ], RED, { bs: 12.5, gap: 7 });
  bcard(s, 6.85, 1.35, 5.88, 5.2, "Known limitations, resolved later", [
    "Stage 1 leaks c_i and |q| to the key holder and much of q (slide 11); solved formally only in Stage 2.",
    "No formal proof written yet: Stage 2 needs F_SPQ, a simulation proof sketch, and flooding parameters derived for Q = B(N + 1 + k) Enc2Share calls (not copied as “2^40 σ”).",
    "Malformed client ciphertexts (IND-CPA^D) not handled in Stage 1 or in the semi-honest Stage 2 (zero-knowledge well-formedness later).",
    "Stage 2 parameters (MPC comparison field, t, log2 q, n) not yet fixed; n = 16384 is likely but unmeasured.",
    "Project documents still say the clinician sends [[|q|]]; to be revised.",
  ], GRAY, { bs: 12.5, gap: 7 });
  src(s, "proposal v7 §3a, §3c, §3e, §7.2, Lampiran D; openfhe notes v2 ('Wajib sebelum WP4')");
}

// 18. Next steps
{
  const s = slide("Next steps (order of work)", "6  Gaps and next steps",
    "Order of work only; no venue or calendar. Stage 1 track first, Stage 2 preparation in parallel.");
  const steps = [
    ["1  Spike-in design", "Realistic planting: allelic heterogeneity, lower penetrance (WP1b accepted, REV17)"],
    ["2  WP4a plaintext", "Planted pairs, TPR / FPR, τ calibration, small attack curves (REAL background)"],
    ["3  WP4 BFV on REAL", "Baseline → + |q| recompute → + binary check (k = 3); 0 mismatches vs plaintext"],
    ["4  WP4b-A Paillier", "Same Z_i score function (evaluation only), REAL data; with / without re-randomisation"],
    ["5  Write Stage 1", "Targeted searches, draft, independent mock review"],
  ];
  const bw = 2.25, gap = 0.22;
  steps.forEach((st, i) => {
    const x = 0.6 + i * (bw + gap);
    s.addShape(pres.shapes.RECTANGLE, { x, y: 1.45, w: bw, h: 2.1, fill: { color: PALE }, line: { color: BLUE, width: 1 } });
    txt(s, st[0], { x: x + 0.1, y: 1.55, w: bw - 0.2, h: 0.55, fontSize: 13.5, bold: true, color: BLUE, align: "center", valign: "middle" });
    txt(s, st[1], { x: x + 0.12, y: 2.15, w: bw - 0.24, h: 1.3, fontSize: 11.5, color: INK, align: "center" });
    if (i < steps.length - 1) arrow(s, x + bw + 0.02, 2.5, gap - 0.04);
  });
  bcard(s, 0.6, 3.85, 12.13, 2.7, "Stage 2 preparation, in parallel", [
    "F_SPQ (reactive, with budget) and a semi-honest simulation proof sketch: hybrid order real → MPC simulated → Enc2Share simulated via flooding → collective keys simulated → honest ciphertexts replaced by Enc(0).",
    "Small Enc2Share feasibility test: Lattigo multiparty BGV vs manual OpenFHE, with noise flooding and additive masking over all of R_t.",
    "Choose the MPC comparison path together with t, log2 q and n; the same query policy enforced inside MPC (|q| and γ opened only as pass / fail).",
  ], PURPLE, { bs: 12.5, gap: 7 });
  src(s, "proposal v7 §3c, §6, Lampiran D (WP order, G-g, G-k, WP7a)");
}

// 18b. Continuity Stage 1 -> Stage 2
{
  const s = slide("From Stage 1 to Stage 2: what carries over, what changes", "6  Gaps and next steps",
    "Plan only. Stage 1 found that the single key holder learns c_i and |q| and can recover much of q (REV16). Stage 2 removes the single key holder: no party ever decrypts Z_i. Source: proposal v7 §3c, §4, Lampiran C.");
  tags(s, ["PLAN"]);
  const y0 = 1.35, h0 = 3.6;
  // Box 1: Stage 1
  s.addShape(pres.shapes.RECTANGLE, { x: 0.6, y: y0, w: 3.2, h: h0, fill: { color: PALE }, line: { color: GREEN, width: 1.25 } });
  txt(s, "Stage 1: single key", { x: 0.7, y: y0 + 0.08, w: 3.0, h: 0.4, fontSize: 14, bold: true, color: GREEN, align: "center", valign: "middle" });
  txt(s, bl(["BFV depth-1 circuit: [[Z_i]], [[|q|]], [[γ]]", "Query policy at the key holder: |q| recomputed, binary check k = 3, w_min, τ_min, budget B", "Data: WP1b REAL panels (accepted, REV17)"], 11.5, 4), { x: 0.75, y: y0 + 0.55, w: 2.95, h: h0 - 0.65 });
  arrow(s, 3.84, y0 + h0 / 2, 0.32);
  // Box 2: problem
  s.addShape(pres.shapes.RECTANGLE, { x: 4.2, y: y0, w: 2.75, h: h0, fill: { color: "FBEDEC" }, line: { color: RED, width: 1.25 } });
  txt(s, "Problem found", { x: 4.3, y: y0 + 0.08, w: 2.55, h: 0.4, fontSize: 14, bold: true, color: RED, align: "center", valign: "middle" });
  txt(s, bl(["The key-holding hospital decrypts Z_i: learns c_i = <q, x_i> for every record and |q|", "Zero-row peeling / LP then recovers much of q (REV16, slide 11)", "Randomising Z_i is not feasible at depth 1"], 11.5, 4), { x: 4.35, y: y0 + 0.55, w: 2.5, h: h0 - 0.65 });
  arrow(s, 6.99, y0 + h0 / 2, 0.32);
  // Box 3: Stage 2
  s.addShape(pres.shapes.RECTANGLE, { x: 7.35, y: y0, w: 5.38, h: h0, fill: { color: PALE }, line: { color: PURPLE, width: 1.25 } });
  txt(s, "Stage 2: three hospitals, no single key holder", { x: 7.45, y: y0 + 0.08, w: 5.18, h: 0.4, fontSize: 14, bold: true, color: PURPLE, align: "center", valign: "middle" });
  const st = [
    ["1", "Collective key generation, 3-of-3, no dealer (s = s1 + s2 + s3)"],
    ["2", "Cloud evaluates the same depth-1 formulas [[Z_i]], [[|q|]], [[γ]]; check coins r from committee public coins, not the cloud (k = 1 if t ≈ 52–60 bit)"],
    ["3", "Enc2Share with a per-hospital additive mask over all of R_t + noise flooding → shares; no party decrypts Z_i. Covers semi-honest hospitals (IND-CPA^D via decryption shares); malformed client ciphertexts stay separate"],
    ["4", "Dishonest-majority MPC (tolerates 2 of 3 hospitals colluding): one comparison per record (edaBits, MP-SPDZ) + policy checks"],
    ["5", "Output: Mode A (1 bit, OR over cohort) or Mode B (1 bit per patient; reveals record index i)"],
  ];
  st.forEach((r, i) => {
    const yy = y0 + 0.52 + i * 0.6;
    s.addShape(pres.shapes.OVAL, { x: 7.5, y: yy + 0.04, w: 0.32, h: 0.32, fill: { color: PURPLE }, line: { color: PURPLE, width: 0 } });
    txt(s, r[0], { x: 7.5, y: yy + 0.04, w: 0.32, h: 0.32, fontSize: 11, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
    txt(s, r[1], { x: 7.95, y: yy - 0.05, w: 4.72, h: 0.6, fontSize: 10.5, valign: "middle" });
  });
  bcard(s, 0.6, 5.08, 6.35, 1.5, "Carried over from Stage 1 (reused)", [
    "Algebra of the depth-1 circuit (Z_i, |q|, γ) and its correctness tests; the mask-m principle; policy rules (moved inside MPC).",
    "WP1b REAL data, spike-in design, plaintext ground truth, 0-mismatch harness. Rotation plan and coins r are adapted.",
  ], GREEN, { bs: 10.5, gap: 3 });
  bcard(s, 7.2, 5.08, 5.53, 1.5, "What changes", [
    "Mask over all of R_t generated per hospital inside Enc2Share; flooding derived for Q = B(N+1+k) calls.",
    "n, t, log2 q chosen with the MPC field (n = 16384 likely, unmeasured → 2 × 8192 slots, new rotation plan). Outside the model: all 3 hospitals colluding.",
  ], PURPLE, { bs: 10.5, gap: 3 });
  src(s, "research_management/reports/security_refocus_proposal_v7_2026-12-01.md §3a (coins r), §3c, §4, Lampiran C; review_REFOCUS1_v6_targeted_v1_2026-12-01.md (M2); review_PR3_deck_v1_2026-12-01.md (M1)");
}

// 18c. Where contributions are planned
{
  const s = slide("Where the contributions are planned", "6  Gaps and next steps",
    "Planned security contributions per stage, written honestly, with what is already known and must be cited. Stage 2 and later: plan only, no results yet.");
  tags(s, ["PLAN"]);
  const H = (t) => TH(t, { fontSize: 10.5 }), D = (t, o = {}) => TD(t, Object.assign({ fontSize: 10 }, o));
  const rows = [
    [H("Stage"), H("Planned security contribution"), H("Already known (cite)"), H("Status")],
    [D("Stage 1\nsingle key", { bold: true, color: GREEN }), D("Framing only: depth-1 circuit (Z_i, |q|, γ) + plaintext policy checks at the key holder. Candidates: (w_min, τ_min) floor on REAL rare variants; BFV SIMD lessons; controlled 128-bit evaluation incl. Paillier baseline"), D("Shimizu et al. 2015: Z_i = thresholded Tversky index (Def. 1, α = β = 1, θ = a/b); sign-only release; |q| recomputed by the server; SNP search named as future work. Also EdalatNejad 2023, SQUiD 2024 (slide 13)"), D("Interim results (slides 8–12, 15); not final")],
    [D("Stage 2\nthree hospitals", { bold: true, color: PURPLE }), D("Ideal functionality F_SPQ + semi-honest simulation proof sketch for the composition CKG → evaluation → Enc2Share / flooding → MPC"), D("Enc2Share: Mouchet et al. 2021. Threshold BFV for rare disease: PRISM 2025; MHE in medicine: FAMHE 2021, Geva et al. 2023. edaBits / MP-SPDZ: Escudero et al. 2020, Keller 2020. Threshold PSI: Ghosh & Simkin 2019, 2023; Branco et al. 2021"), D("Plan, no result")],
    [D(""), D("Flooding parameters derived for Q = B(N+1+k) Enc2Share calls (not copied as “2^40 σ”)"), D("Smudging: Mouchet et al. 2021; CPA^D of exact / threshold FHE: Cheon et al. 2024, Checri et al. 2024"), D("Plan, no result")],
    [D(""), D("Leakage of the 1-bit output under LD and query budget B (attacks, measured)"), D("1-bit release: Salem et al. 2019, Pratapa & Essex 2024, Shimizu 2015. Beacon / LD: Shringarpure & Bustamante 2015, von Thenen et al. 2019, Venkatesaramani et al. 2023. Budget: Raisaro et al. 2017"), D("Plan, no result")],
    [D(""), D("Fair benchmark vs pure MPC with the identical function (LAN / WAN)"), D("MHE vs MPC: Mouchet et al. 2021; private SNP Jaccard in MP-SPDZ: Woods et al. 2023"), D("Plan, no result")],
    [D("Later", { bold: true, color: GRAY }), D("t-of-M with offline hospitals; sub-linear search (LSH) with access-pattern leakage; malicious client (zero-knowledge well-formedness)"), D("t-of-M: Helium, Mouchet et al. 2024 (novelty not yet checked); LSH / ZK: not yet searched"), D("Plan, not validated")],
  ];
  table(s, rows, { x: 0.6, y: 1.3, w: 12.13, colW: [1.2, 4.55, 5.18, 1.2], rowH: [0.32, 0.95, 0.95, 0.5, 0.75, 0.5, 0.62] });
  txt(s, "Novelty boundary: none of the building blocks is claimed as new; the claims are in the composition, the proof, the parameters and the measured leakage.", { x: 0.6, y: 6.15, w: 12.13, h: 0.4, fontSize: 12, italic: true, color: RED });
  src(s, "proposal v7 §3c, §3e, §4, Lampiran C; CLAUDE.md §4 #1, #2, #8, #10 and §7 (2026-11-12); lit2 v2; literature/notes/paper_review_Shimizu2015_v1_2026-12-01.md §7");
}

// 19. Questions
{
  const s = slide("Questions for Sensei", "6  Gaps and next steps",
    "Five questions; the first two decide how Stage 1 is written.");
  const rows = [
    [TH("#"), TH("Question"), TH("Our current proposal")],
    [TD("1", { align: "center" }), TD("Is the security focus right, with a narrow Stage 1 (systems / empirical study, all components cited) and the main security contribution in Stage 2?"), TD("Yes; alternative: make the attack measurement on REAL data (candidate 1) the core of Stage 1")],
    [TD("2", { align: "center" }), TD("Can the leakage of c_i, |q| and much of q to the key holder be accepted as a stated Stage 1 limitation?"), TD("Yes, stated explicitly; cloud shuffle as optional partial mitigation; fixed in Stage 2")],
    [TD("3", { align: "center" }), TD("Planted signature: single gene (ClinVar loci absent from 1000G, assumed homozygous reference) or multi-gene (the 43 loci present in 1000G), or a smaller k?"), TD("Open; REV17 suggests a single real gene anchored in 1000G (PLA2G6 k = 4 or ARSA k = 5) with a difficulty ladder")],
    [TD("4", { align: "center" }), TD("Client model: is “malicious only in the values of q” (binary check, recomputed norm) acceptable, with malformed ciphertexts as a limitation?"), TD("Yes for Stage 1; full malicious client later (zero-knowledge well-formedness)")],
    [TD("5", { align: "center" }), TD("Expected depth of formal proof in the first year: proof sketch or full simulation proof?"), TD("Sketch in Stage 2, full proof later")],
  ];
  table(s, rows, { x: 0.6, y: 1.35, w: 12.13, colW: [0.5, 7.0, 4.63], rowH: [0.38, 0.85, 0.75, 0.85, 0.85, 0.6], fontSize: 12.5 });
  src(s, "proposal v7 §3a (limitation), §3e (options), §7.3 K2; experiments/results/wp1b_carrier_REAL_2026-12-01/gm_feasibility_REAL.md (signature options)");
}

// =====================================================================================================
// Appendix A: Stage 2 sketch
{
  const s = slide("Appendix A: Stage 2 sketch — functionality and proof plan", "Appendix",
    "Plan only. From proposal v7 §3c. Nothing here is implemented or measured.");
  tags(s, ["PLAN"]);
  bcard(s, 0.6, 1.35, 6.0, 5.2, "F_SPQ (reactive across queries)", [
    "Inputs: hospitals give x_i; clinician gives (q, τ = a/b).",
    "Checks Guard 1/2, binary check, w_min ≤ |q| ≤ w_max, τ ≥ τ_min; updates the budget counter. Listed only if enforced inside MPC.",
    "Output: b_i (Mode B) or OR bit (Mode A).",
    "Allowed leakage: N_m, L, τ, number and timing of queries; in Mode B also the record index i.",
    "Adversaries (semi-honest, ≥ 1 honest hospital): up to the coalition cloud + clinician + M−1 hospitals, so the MPC must be dishonest-majority. All M hospitals colluding is outside the model.",
  ], PURPLE, { bs: 12, gap: 6 });
  const rows = [
    [TH("Channel"), TH("Work needed")],
    [TD("Slots 1..n−1"), TD("Additive uniform mask over all of R_t, generated per hospital inside Enc2Share (×e0 fails at depth 1, slide 9)")],
    [TD("σ_flood"), TD("Derived: Q = B(N+1+k) calls per clinician, each ≤ 2^−(λ_s + log2 Q); over a key\u2019s lifetime U clinicians give U·Q unless keys are rotated")],
    [TD("log2 q, n, t"), TD("Designed together with the MPC comparison field (about 52–60-bit prime); likely n = 16384")],
    [TD("CPA^D"), TD("Separate: semi-honest hospitals analysing shares vs malicious client ciphertexts")],
  ];
  table(s, rows, { x: 6.85, y: 1.35, w: 5.88, colW: [1.5, 4.38], rowH: [0.38, 0.75, 0.85, 0.75, 0.6] });
  card(s, 6.85, 4.95, 5.88, 1.6, "Hybrid order", "H0 real → H1 MPC transcript simulated → H2 Enc2Share messages simulated (flooding) → H3 collective keys simulated → H4 honest ciphertexts = Enc(0) → ideal world.", BLUE, { bs: 12 });
  src(s, "proposal v7 §3c");
}

// Appendix B: who sees what
{
  const s = slide("Appendix B: who sees what — BFV single-key vs Paillier baseline", "Appendix",
    "Full profile from proposal v7 §3b. Analysis; first Paillier costs on slide 12.");
  tags(s, ["ANALYSIS"]);
  const rows = [
    [TH("Aspect"), TH("BFV single-key (Stage 1)"), TH("Paillier 3072, clinician holds key (WP4b-A)")],
    [TD("Secret key"), TD("Hospital that owns the DB"), TD("Clinician")],
    [TD("Core operation"), TD("Cloud: ct×ct depth 1 on [[q]] and [[x_i]]; both sides encrypted"), TD("Hospital: Σ_{j ∈ supp(x_i)} [[q_j]] on its plaintext x_i; no cloud")],
    [TD("Query size"), TD("One ciphertext per vector (L ≤ n)"), TD("L ciphertexts (L + 1 in PAIL1, where the clinician also sends [[|q|]])")],
    [TD("Clinician sees"), TD("Bit per record or OR bit; pass / fail"), TD("Z_i in full (bounds on c_i and |x_i|; single alleles via 2-query ΔZ_i) unless an interactive comparison is added")],
    [TD("Hospital sees"), TD("Z_i, |q| → c_i for all i, much of q; γ; τ; identity"), TD("Ciphertexts [[q_j]] only; τ; identity")],
    [TD("Cloud sees"), TD("[[q]], [[x_i]], [[Z_i]] (IND-CPA)"), TD("No cloud")],
    [TD("Malicious clinician"), TD("Values-only malicious: held by check + recomputed norm"), TD("Only semi-honest, unless O(L) NIZK per locus")],
    [TD("Mode"), TD("Mode A or Mode B"), TD("Mode B only")],
  ];
  table(s, rows, { x: 0.6, y: 1.35, w: 12.13, colW: [2.1, 4.9, 5.13], rowH: [0.38, 0.42, 0.55, 0.42, 0.55, 0.55, 0.42, 0.55, 0.42] });
  src(s, "proposal v7 §3b (table, WP4b-A definition, trade-off)");
}

// Appendix C: references
{
  const s = slide("Appendix C: references cited in this deck", "Appendix",
    "Identifiers from CLAUDE.md §4 or literature/notes/lit2_probe_attack_novelty_v2_2026-11-27.md Bagian 6 / §5 (checked via Crossref 27 Nov). Reading depth differs per paper (see lit2 v2). Denning et al. author list marked [PERLU VERIFIKASI] in lit2 v2.");
  const refs = [
    "Shimizu et al. 2015, BMC Bioinformatics 16(S18):S6 — doi:10.1186/1471-2105-16-S18-S6",
    "EdalatNejad et al. 2023, PoPETs 2023(3):446–468 — doi:10.56553/popets-2023-0091",
    "Essex 2019, IEEE TIFS 14(10):2623–2632 — doi:10.1109/TIFS.2019.2903651",
    "Blindenbach et al. 2024 (SQUiD), Genome Biol. 25:314 — doi:10.1186/s13059-024-03447-9",
    "Kim & Lauter 2015, BMC Med. Inform. Decis. Mak. 15(S5):S3 — doi:10.1186/1472-6947-15-S5-S3",
    "Titus et al. 2018, PLOS Comput. Biol. 14(9):e1006454 — doi:10.1371/journal.pcbi.1006454",
    "Venkatesaramani et al. 2023, ACM TOPS 26(3) — doi:10.1145/3603627",
    "Venkatesaramani et al. 2023, Genome Research — doi:10.1101/gr.277674.123",
    "Pagnin et al. 2014, INDOCRYPT, LNCS 8885 — doi:10.1007/978-3-319-13039-2_16 (via third-party review)",
    "Edge & Coop 2020, eLife 9:e51810 — doi:10.7554/eLife.51810",
    "Ney, Ceze, Kohno 2020, NDSS — doi:10.14722/ndss.2020.23049",
    "Denning et al. 1979 (The Tracker), ACM TODS 4(1):76–96 — doi:10.1145/320064.320069 (author list to verify)",
    "Salem et al. 2019, PoPETs 2019(1):47–67 — doi:10.2478/popets-2019-0004",
    "Pratapa & Essex 2024, JISA 85:103861 — doi:10.1016/j.jisa.2024.103861",
    "Shringarpure & Bustamante 2015, AJHG — doi:10.1016/j.ajhg.2015.09.010",
    "von Thenen et al. 2019, Bioinformatics — doi:10.1093/bioinformatics/bty643",
    "Raisaro et al. 2017, JAMIA 24(4):799–805 — doi:10.1093/jamia/ocw167",
    "Mouchet et al. 2021, PoPETs 2021(4):291–311 — doi:10.2478/popets-2021-0071",
    "Mouchet et al. 2024 (Helium), ACM CCS — doi:10.1145/3658644.3670346",
    "Akkaya et al. 2025 (PRISM), Bioinformatics 41(10) btaf468 — doi:10.1093/bioinformatics/btaf468",
    "Froelicher et al. 2021 (FAMHE), Nat. Commun. 12:5910 — doi:10.1038/s41467-021-25972-y",
    "Geva et al. 2023, PNAS 120(33) — doi:10.1073/pnas.2304415120",
    "Escudero et al. 2020 (edaBits), CRYPTO, LNCS 12171 — doi:10.1007/978-3-030-56880-1_29",
    "Keller 2020 (MP-SPDZ), ACM CCS — doi:10.1145/3372297.3417872",
    "Woods et al. 2023, JMIR Bioinform. Biotech. 4:e44700 — doi:10.2196/44700",
    "Ghosh & Simkin 2019, CRYPTO, LNCS 11693 — doi:10.1007/978-3-030-26951-7_1",
    "Ghosh & Simkin 2023, PKC — doi:10.1007/978-3-031-31371-4_9",
    "Branco, Döttling, Pu 2021, PKC, LNCS 12711 — doi:10.1007/978-3-030-75248-4_2",
    "Cheon et al. 2024, ACM CCS — doi:10.1145/3658644.3690341",
    "Checri et al. 2024, CRYPTO — doi:10.1007/978-3-031-68382-4_1",
  ];
  const half = Math.ceil(refs.length / 2);
  txt(s, bl(refs.slice(0, half), 10.5, 3), { x: 0.6, y: 1.3, w: 6.0, h: 5.3 });
  txt(s, bl(refs.slice(half), 10.5, 3), { x: 6.73, y: 1.3, w: 6.0, h: 5.3 });
}

// Appendix D: process logs
{
  const s = slide("Appendix D: process logs (1 Dec, WP1b)", "Appendix",
    "Rendered terminal transcripts from experiments/figures/process_log_2026-12-01 (terminal_capture.py). Text logs: experiments/results/wp1b_carrier_REAL_2026-12-01/process_log/.");
  tags(s, ["REAL"]);
  // native aspect ratios: 1378 x 472 px and 910 x 192 px, stacked
  s.addImage({ path: path.join(FIG, "process_log_2026-12-01", "02_wp1b_carrier_matrix_REAL_v1_2026-12-01.png"), x: 0.6, y: 1.3, w: 9.2, h: 9.2 * 472 / 1378 });
  s.addImage({ path: path.join(FIG, "process_log_2026-12-01", "03_wp1b_spotcheck_REAL_v1_2026-12-01.png"), x: 0.6, y: 4.6, w: 9.2, h: 9.2 * 192 / 910 });
}
{
  const s = slide("Appendix E: process logs (BFV feasibility and check order)", "Appendix",
    "OFHE1 v2 run (25 Nov) and T2 OpenFHE check-order run (27 Nov), both SYNTHETIC.");
  tags(s, ["SYNTHETIC"]);
  // native aspect ratios: 1360 x 1012 px and 1378 x 872 px
  s.addImage({ path: path.join(FIG, "process_log_2026-11-25", "05_openfhe_bfv_feasibility_v2_SYNTHETIC_v1_2026-11-25.png"), x: 0.6, y: 1.35, w: 5.9, h: 5.9 * 1012 / 1360 });
  s.addImage({ path: path.join(FIG, "process_log_2026-11-27", "T2_binary_check_order_openfhe_SYNTHETIC_v1_2026-11-27.png"), x: 6.83, y: 1.35, w: 5.9, h: 5.9 * 872 / 1378 });
}

(async () => {
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("ok", OUT);
})();
