// Builds presentations/paper_review/Paper_Review_Shimizu_PRISM_v2_2026-12-04.pptx
// v2 (2026-12-04): review minor fixes (slide 2 Shimizu release qualified; slide 19 labels Stage 1 / planned; speaker script v2;
//   library name removed from the metadata of embedded chart workbooks).
// Paper review deck: Shimizu et al. 2015 (BMC Bioinformatics) and PRISM (Akkaya et al., Bioinformatics 2025),
// presented from the reader's point of view. Full version: 22 slides (title, 20 content slides, references appendix). Speaker notes are read from the speaker script .md.
// Brief: research_management/task_specs/PRV2_paper_review_deck.md
// Sources (only): literature/notes/paper_review_Shimizu2015_v2_2026-12-01.md,
//                 literature/notes/paper_review_PRISM_Akkaya2025_v2_2026-12-01.md,
//                 Progress_Report_3_v1 slides 19-20 and CLAUDE.md §3-§4, §7 for the research position.
// Numbers read from a figure carry "≈ (read from figure)". Shimizu Fig. 3 values are recomputed from Eq. (S1) (review §4).
// Setup once:  cd presentations/generators && npm install
// Run:         node presentations/generators/build_paper_review_shimizu_prism.js
// For a new version, bump _vN_<date> in OUT (CLAUDE.md §5D) instead of overwriting.
const path = require("path");
const os = require("os");
const fs = require("fs");
process.env.NODE_PATH = [path.join(__dirname, "node_modules"), process.env.NODE_PATH || ""].filter(Boolean).join(path.delimiter);
require("module").Module._initPaths();
const pptxgen = require("pptxgenjs");

const ROOT = path.join(__dirname, "..", "..");
const OUT = process.env.DECK_OUT || path.join(ROOT, "presentations", "paper_review", "Paper_Review_Shimizu_PRISM_v2_2026-12-04.pptx");
fs.mkdirSync(path.dirname(OUT), { recursive: true });

const THEME_JS = process.env.PPTX_THEME_JS || path.join(os.homedir(), ".claude", "skills", "synced",
  "2e932cb3-d906-47d3-9a05-87ec0253307b_636ac387-3e13-402a-bd8d-8e453e1b3935", "pptx", "scripts", "apply_theme.js");
if (!fs.existsSync(THEME_JS)) { console.error("Theme helper not found: " + THEME_JS); process.exit(1); }
const { applyTheme } = require(THEME_JS);
const { scrubEmbeddedMetadata } = require(path.join(__dirname, "scrub_embedded_metadata.js"));

const THEME = { name: "VCF Academic", headFontFace: "Cambria", bodyFontFace: "Calibri",
  colors: { dk1:"1A2238", lt1:"FFFFFF", dk2:"0C447C", lt2:"F3F5F9", accent1:"0C447C", accent2:"4F7F2A",
    accent3:"B7791F", accent4:"3C3489", accent5:"6B7280", accent6:"B3261E", hlink:"0C447C", folHlink:"3C3489" } };

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";
pres.theme = { headFontFace: "Cambria", bodyFontFace: "Calibri" };
pres.title = "Paper review - Shimizu et al. 2015 and PRISM 2025";
pres.author = "avip";
pres.company = "";
pres.subject = "Paper review";

const BLUE = "0C447C", GRAY = "6B7280", INK = "1A2238", PALE = "F4F6FA", LINE = "D5DAE3";
const GREEN = "4F7F2A", AMBER = "B7791F", RED = "B3261E", PURPLE = "3C3489", TEAL = "0F766E";

pres.defineSlideMaster({ title: "TITLE", background: { color: BLUE } });
pres.defineSlideMaster({ title: "CONTENT", background: { color: "FFFFFF" },
  objects: [
    { line: { x: 0.6, y: 7.0, w: 12.13, h: 0, line: { color: LINE, width: 0.75 } } },
    { text: { text: "Paper review  |  Shimizu et al. 2015 · PRISM 2025  |  numbers from the papers; “≈” = read from a figure", options: { x: 0.6, y: 7.05, w: 10, h: 0.3, fontSize: 10, color: GRAY, fontFace: "Calibri", margin: 0, isTextBox: true } } },
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.3, w: 10.2, h: 0.9, fontFace: "Cambria", fontSize: 24, bold: true, color: BLUE, valign: "middle", align: "left", margin: 0 }, text: "" } },
  ],
  slideNumber: { x: 12.2, y: 7.05, w: 0.53, h: 0.3, fontSize: 10, color: GRAY, fontFace: "Calibri", align: "right" } });

// Speaker notes = the full per-slide text of the speaker script (one source of truth, Indonesian).
const NASKAH = path.join(ROOT, "presentations", "notes", "Naskah_Paper_Review_Shimizu_PRISM_v2_2026-12-04.md");
const NOTES = (() => {
  const t = fs.readFileSync(NASKAH, "utf8");
  const qa = (t.split(/^## Jawaban siap pakai.*$/m)[1] || "").split(/\n---\n/)[0].trim();
  const parts = t.split(/^## Slide (\d+) — (.*)$/m);
  const m = {};
  for (let i = 1; i < parts.length; i += 3) m[+parts[i]] = { head: parts[i + 1].trim(), body: parts[i + 2].split(/\n---\n/)[0].trim() };
  m.qa = qa;
  return m;
})();
const plain = (x) => x.replace(/\*\*/g, "").replace(/(^|[\s(])\*([^*\n]+)\*/g, "$1$2");
let slideNo = 0;
function addNotesFor(s, withQA) {
  slideNo++;
  const n = NOTES[slideNo];
  if (!n) throw new Error("Speaker script has no section for slide " + slideNo);
  let body = "Slide " + slideNo + " — " + n.head + "\n\n" + plain(n.body);
  if (withQA && NOTES.qa) body += "\n\nJawaban siap pakai untuk pertanyaan Sensei:\n\n" + plain(NOTES.qa);
  s.addNotes(body);
}
const seen = new Set();
function sec(x) { if (!seen.has(x)) { seen.add(x); pres.addSection({ title: x }); } }
function slide(title, section, o = {}) {
  sec(section);
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
  s.addText(title, { placeholder: "title" });
  addNotesFor(s, o.qa);
  return s;
}
function txt(s, text, o) { s.addText(text, Object.assign({ fontFace: "Calibri", fontSize: 14, color: INK, margin: 0, valign: "top", isTextBox: true }, o)); }
function card(s, x, y, w, h, head, body, col, o = {}) {
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color: PALE }, line: { color: col, width: 1 } });
  s.addShape(pres.shapes.RECTANGLE, { x, y, w: 0.08, h, fill: { color: col }, line: { color: col, width: 0 } });
  txt(s, head, { x: x + 0.25, y: y + 0.1, w: w - 0.4, h: 0.4, fontSize: o.hs || 15, bold: true, color: col });
  txt(s, body, { x: x + 0.25, y: y + 0.52, w: w - 0.4, h: h - 0.6, fontSize: o.bs || 13 });
}
function bl(items, size = 13, gap = 5) {
  return items.map((t, i) => ({ text: t, options: { bullet: { indent: 14 }, paraSpaceAfter: gap, fontSize: size, breakLine: i < items.length - 1 } }));
}
function bcard(s, x, y, w, h, head, items, col, o = {}) {
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color: PALE }, line: { color: col, width: 1 } });
  s.addShape(pres.shapes.RECTANGLE, { x, y, w: 0.08, h, fill: { color: col }, line: { color: col, width: 0 } });
  txt(s, head, { x: x + 0.25, y: y + 0.1, w: w - 0.4, h: 0.4, fontSize: o.hs || 15, bold: true, color: col });
  txt(s, bl(items, o.bs || 13, o.gap || 5), { x: x + 0.25, y: y + 0.52, w: w - 0.4, h: h - 0.6 });
}
const TAGCOL = { "FROM THE PAPER": BLUE, "MY ANALYSIS": PURPLE, "≈ READ FROM FIGURE": AMBER, "RECOMPUTED": GREEN, "PLAN": GRAY };
function tags(s, labels, y = 0.5) {
  let x = 12.73;
  labels.slice().reverse().forEach((l) => {
    const w = 0.2 + 0.085 * l.length;
    x -= w;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h: 0.32, rectRadius: 0.06, fill: { color: TAGCOL[l] || GRAY }, line: { color: TAGCOL[l] || GRAY, width: 0 } });
    txt(s, l, { x, y, w, h: 0.32, fontSize: 10, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
    x -= 0.08;
  });
}
function src(s, text, y = 6.62) { txt(s, "Source: " + text, { x: 0.6, y, w: 12.13, h: 0.34, fontSize: 9.5, color: GRAY, valign: "bottom" }); }
const TH = (t, o = {}) => ({ text: t, options: Object.assign({ bold: true, color: "FFFFFF", fill: { color: BLUE }, fontSize: 11.5, align: "center", valign: "middle" }, o) });
const TD = (t, o = {}) => ({ text: t, options: Object.assign({ fontSize: 11.5, color: INK, align: "left", valign: "middle" }, o) });
function table(s, rows, o) { s.addTable(rows, Object.assign({ border: { type: "solid", color: LINE, pt: 0.75 }, fontFace: "Calibri", margin: [2, 5, 2, 5] }, o)); }
// Party / step box for flow diagrams
function box(s, x, y, w, h, head, body, col, o = {}) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: o.fill || "FFFFFF" }, line: { color: col, width: 1.5 } });
  txt(s, head, { x: x + 0.12, y: y + 0.07, w: w - 0.24, h: 0.34, fontSize: o.hs || 13, bold: true, color: col, align: "center" });
  if (body) txt(s, body, { x: x + 0.12, y: y + 0.42, w: w - 0.24, h: h - 0.48, fontSize: o.bs || 11, align: o.align || "left" });
}
function harrow(s, x, y, w, label, col = GRAY, o = {}) {
  s.addShape(pres.shapes.LINE, { x, y, w, h: 0, line: { color: col, width: 1.75, endArrowType: "triangle" }, flipH: !!o.left });
  if (label) txt(s, label, { x: x - 0.1, y: y - (o.below ? -0.05 : 0.42), w: w + 0.2, h: 0.38, fontSize: o.ls || 10, color: col, align: "center", valign: o.below ? "top" : "bottom" });
}
function varrow(s, x, y, h, col = GRAY) { s.addShape(pres.shapes.LINE, { x, y, w: 0, h, line: { color: col, width: 1.75, endArrowType: "triangle" } }); }
function pill(s, x, y, w, t, col) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h: 0.3, rectRadius: 0.06, fill: { color: col }, line: { color: col, width: 0 } });
  txt(s, t, { x, y, w, h: 0.3, fontSize: 10, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
}
const chartBase = (title) => ({
  showValue: false, dataLabelFontSize: 10, dataLabelColor: INK, showLegend: true, legendPos: "b", legendFontSize: 11, legendFontFace: "Calibri",
  catAxisLabelFontSize: 10.5, valAxisLabelFontSize: 10, valGridLine: { color: "E5E7EB", size: 0.5 }, catGridLine: { style: "none" },
  showTitle: true, title, titleFontSize: 13, titleColor: INK, catAxisLabelColor: INK, valAxisLabelColor: GRAY,
});

const SH = "literature/notes/paper_review_Shimizu2015_v2_2026-12-01.md";
const PR = "literature/notes/paper_review_PRISM_Akkaya2025_v2_2026-12-01.md";

// =====================================================================================================
// 1. Title
{
  sec("Introduction");
  const s = pres.addSlide({ masterName: "TITLE", sectionTitle: "Introduction" });
  txt(s, "Paper review: two papers that bound my research", { x: 0.9, y: 1.6, w: 11.6, h: 1.3, fontFace: "Cambria", fontSize: 40, bold: true, color: "FFFFFF" });
  txt(s, "Shimizu et al. 2015 (BMC Bioinformatics) · Akkaya, Erdoğmuş & Akgün 2025, PRISM (Bioinformatics)\nWhat I read, what I found, and what it means for my rare-disease research:\nfinding genetically similar patients (shared rare variants) across many hospitals, under encryption", { x: 0.9, y: 3.0, w: 11.4, h: 1.2, fontSize: 19, color: "CADCFC" });
  s.addShape(pres.shapes.LINE, { x: 0.9, y: 4.45, w: 2.0, h: 0, line: { color: "CADCFC", width: 1.5 } });
  txt(s, "Vipkas Al Hadid Firdaus\nGraduate School of Environmental, Life, Natural Science and Technology, Okayama University\n4 December 2026 (v2)", { x: 0.9, y: 4.7, w: 11, h: 1.3, fontSize: 15, color: "FFFFFF" });
  addNotesFor(s);
}

// 2. Why these two papers
{
  const s = slide("Why these two papers", "Introduction");
  bcard(s, 0.6, 1.35, 5.95, 3.6, "PRISM 2025 — closest in domain and scheme", [
    "Rare disease — the same disease area as my research; genomes spread over many hospitals.",
    "BFV in OpenFHE, one joint public key, no trusted dealer.",
    "Starting point of my proposal: I first positioned my work against it.",
    "But it filters variants (loci) inside one family trio or an affected / unaffected cohort; it does not search for rare-disease patients who are genetically similar (share rare variants) across hospitals.",
  ], TEAL, { bs: 15, gap: 9 });
  bcard(s, 6.78, 1.35, 5.95, 3.6, "Shimizu et al. 2015 — closest in technique", [
    "Private similarity search on chemical compound databases.",
    "Same division-free threshold formula as my Z_i (thresholded Tversky index).",
    "Targets threshold-only release (via heuristic dummies); server recomputes |q|; rejects non-binary queries.",
    "Already names SNP-pattern search as an application.",
  ], BLUE, { bs: 15, gap: 9 });
  card(s, 0.6, 5.15, 12.13, 1.35, "My question while reading",
    "My research: finding rare-disease patients who are genetically similar (share rare variants) across many hospitals, without revealing the data. What exactly is already done (so I must cite it, not claim it), and where are the open gaps that my security work can fill?", PURPLE, { bs: 14.5 });
  src(s, SH + " §0; " + PR + " §0");
}

// 3. Shimizu: problem
{
  const s = slide("Shimizu 2015: the problem", "Shimizu et al. 2015");
  tags(s, ["FROM THE PAPER"]);
  box(s, 0.6, 1.4, 3.4, 2.0, "User", "Holds a secret query compound q (a 166-bit MACCS fingerprint). Wants: how many compounds in the database are similar?", BLUE, { bs: 13.5, fill: "EEF3FA" });
  box(s, 9.33, 1.4, 3.4, 2.0, "Server", "Holds a valuable database P = {p(1) … p(M)} in plaintext (e.g. unpublished or industrial results).", AMBER, { bs: 13.5, fill: "FBF4E8" });
  harrow(s, 4.15, 2.05, 5.05, "query must stay hidden  →  user privacy", BLUE, { ls: 12 });
  harrow(s, 4.15, 2.95, 5.05, "only the search result may leave  →  database privacy", AMBER, { left: true, ls: 12 });
  txt(s, "No trusted third party or proxy: it is only safe if that party never colludes.", { x: 4.15, y: 3.05, w: 5.05, h: 0.45, fontSize: 11.5, italic: true, color: GRAY, align: "center" });
  card(s, 0.6, 3.75, 6.0, 2.75, "Attack 1 — regression attack",
    "If the server returns an exact score, repeated queries narrow down the record.\nFull score: query 0, then e_i → reveals p_i; the whole record p is open after ℓ + 1 queries (167 for MACCS 166 bit; the introduction says “about ℓ”).\n→ Defence in the paper: release only the threshold outcome, not the score.", RED, { bs: 14.5 });
  card(s, 6.73, 3.75, 6.0, 2.75, "Attack 2 — illegal query attack",
    "A malicious user sends a query that is not a valid fingerprint, e.g. q_i ≫ 1 and all other bits 0, so the output exposes bit p_i.\n→ Defence in the paper: a zero-knowledge proof (NIZK) that every query bit is 0 or 1, and the server recomputes |q| itself.", AMBER, { bs: 14.5 });
  src(s, SH + " §2 (Introduction, Fig. 1, Our Achievements, Security analyses)");
}

// 4. Shimizu: protocol
{
  const s = slide("Shimizu 2015: how the protocol works (Algorithm 1)", "Shimizu et al. 2015");
  tags(s, ["FROM THE PAPER"]);
  box(s, 0.6, 1.35, 3.3, 4.1, "User (holds the key)", null, BLUE, { fill: "EEF3FA" });
  txt(s, bl([
    "1  Makes (pk, sk); sends pk.",
    "2  Encrypts query bit by bit: Enc(q_1) … Enc(q_ℓ), with a NIZK per bit that q_k ∈ {0,1}.",
    "8  Decrypts every value in T; s_c = #{values ≥ 0}.",
    "9  Result = s_c − s_d = number of similar compounds.",
  ], 12.5, 8), { x: 0.75, y: 1.85, w: 3.05, h: 3.5 });
  box(s, 9.43, 1.35, 3.3, 4.1, "Server (plaintext DB)", null, AMBER, { fill: "FBF4E8" });
  txt(s, bl([
    "4  Verifies all proofs; stops if one fails.",
    "5  Computes Enc(−|q|) itself (no extra proof needed); Enc(|p∩q|) = sum of Enc(q_k) over p_k = 1; t_j = λ1·Enc(|p∩q|) + λ2·Enc(−|p|) + λ3·Enc(−|q|).",
    "6  Adds n random dummies, shuffles; s_d = #{dummies ≥ 0}.",
  ], 12.5, 8), { x: 9.58, y: 1.85, w: 3.05, h: 3.5 });
  harrow(s, 4.05, 2.4, 5.25, "3  Enc(q_1 … q_ℓ) + NIZK per bit  (ℓ ciphertexts + ℓ proofs)", BLUE, { ls: 11 });
  harrow(s, 4.05, 3.9, 5.25, "7  T = shuffled {t_1 … t_M, dummies}  and  s_d", AMBER, { left: true, ls: 11 });
  txt(s, "Only two messages. Additive HE only (lifted EC-ElGamal, secp192k1).", { x: 4.1, y: 4.45, w: 5.15, h: 0.6, fontSize: 11.5, italic: true, color: GRAY, align: "center" });
  card(s, 0.6, 5.6, 6.0, 0.95, "Goal (Model 1)", "User learns only the number of similar compounds; server learns nothing about q.", BLUE, { bs: 12, hs: 13 });
  card(s, 6.73, 5.6, 6.0, 0.95, "What I noticed", "The user still decrypts the real TĪ values, hidden only among dummies (heuristic).", PURPLE, { bs: 12, hs: 13 });
  src(s, SH + " §2, §3 (Algorithm 1, steps 1–9)");
}

// 4. Key visual 1: Z_i = thresholded Tversky index
{
  const s = slide("Key point 1: my Z_i is Shimizu’s thresholded Tversky index", "Shimizu et al. 2015");
  tags(s, ["FROM THE PAPER", "MY ANALYSIS"]);
  card(s, 0.6, 1.35, 5.95, 1.55, "Shimizu Definition 1 (2015)",
    "TĪ = λ1·|p∩q| − λ2·|p| − λ3·|q|,   TI_{α,β}(p,q) ≥ θ  ⇔  TĪ ≥ 0\nλ1, λ2, λ3 integers, reduced by a GCD g.", BLUE, { bs: 14 });
  card(s, 6.78, 1.35, 5.95, 1.55, "My offset (my notation, Stage 1)",
    "Z_i = (a+b)·⟨q, x_i⟩ − a·(|q| + |x_i|),   J(q, x_i) ≥ a/b  ⇔  Z_i ≥ 0\n(valid for |q| ≥ 1)", GREEN, { bs: 14 });
  // mapping strip
  s.addShape(pres.shapes.RECTANGLE, { x: 0.6, y: 3.05, w: 12.13, h: 0.85, fill: { color: "F1EEFA" }, line: { color: PURPLE, width: 1 } });
  txt(s, "Jaccard: α = β = 1,  θ = a/b with gcd(a,b) = 1   →   g = 1,  λ1 = a + b,  λ2 = λ3 = a   →   TĪ ≡ Z_i  (identical)\nCross-check with the paper: θ = 0.8 = 4/5 → (λ1, λ2, λ3) = (9, 4, 4), exactly as in the paper.  Range for ℓ = 166: [−664, 166] = [−aℓ, (b−a)ℓ].",
    { x: 0.8, y: 3.1, w: 11.8, h: 0.78, fontSize: 13, color: PURPLE, valign: "middle" });
  // worked example
  const bit = (t, col) => TD(t, { align: "center", bold: true, color: col || INK, fontSize: 14 });
  table(s, [
    [TH("Locus j"), TH("1"), TH("2"), TH("3"), TH("4"), TH("5"), TH("count")],
    [TD("Query q", { bold: true }), bit("1", BLUE), bit("0"), bit("1", BLUE), bit("1", BLUE), bit("0"), bit("|q| = 3")],
    [TD("Patient x_i", { bold: true }), bit("1", BLUE), bit("1", BLUE), bit("0"), bit("1", BLUE), bit("0"), bit("|x_i| = 3")],
    [TD("Both = 1", { bold: true }), bit("✓", GREEN), bit(""), bit(""), bit("✓", GREEN), bit(""), bit("⟨q,x_i⟩ = 2")],
  ], { x: 0.6, y: 4.1, w: 6.6, colW: [1.5, 0.7, 0.7, 0.7, 0.7, 0.7, 1.6], rowH: 0.42 });
  card(s, 7.45, 4.1, 5.28, 2.3, "Worked example, τ = a/b = 1/2",
    "Jaccard: J = 2 / (3 + 3 − 2) = 2/4 = 0.50 ≥ 0.5\nShimizu: λ1 = 3, λ2 = λ3 = 1 → TĪ = 3·2 − 3 − 3 = 0\nMine: Z_i = (1+2)·2 − 1·(3+3) = 0 ≥ 0 → match (bit 1)\nSame number, same decision, no division.", GREEN, { bs: 13 });
  txt(s, "Consequence: the division-free offset is not mine to claim; I cite Shimizu Def. 1 as its origin (2015, earlier than Essex 2019).", { x: 0.6, y: 5.95, w: 6.6, h: 0.6, fontSize: 12.5, bold: true, color: RED });
  src(s, SH + " §3 (Definition 1, mapping, θ = 0.8 cross-check, Table S1 range); worked example q, x_i from MODUL_BELAJAR_FROM_SCRATCH.md Bagian 2");
}

// Shimizu: threat model, who sees what
{
  const s = slide("Shimizu 2015: threat model — who sees what", "Shimizu et al. 2015");
  tags(s, ["FROM THE PAPER", "MY ANALYSIS"]);
  const G = (t) => TD(t, { color: GREEN, bold: true, align: "center", fontSize: 12 }), N = (t) => TD(t, { color: GRAY, align: "center", fontSize: 12 }), R = (t) => TD(t, { color: RED, bold: true, align: "center", fontSize: 12 });
  table(s, [
    [TH("Party"), TH("Query q"), TH("Database p"), TH("TĪ values"), TH("Result (count)"), TH("Behaviour modelled")],
    [TD("User (key holder)", { bold: true, fontSize: 12 }), G("yes (own)"), N("only via outputs"), R("yes — real values mixed with dummies"), G("yes"), TD("Semi-honest and malicious (non-binary queries stopped by NIZK per bit)", { fontSize: 12 })],
    [TD("Server", { bold: true, fontSize: 12 }), N("no — ciphertexts + proofs only"), G("yes (plaintext)"), N("no (encrypted)"), N("no"), TD("Semi-honest and malicious; user privacy from semantic security", { fontSize: 12 })],
  ], { x: 0.6, y: 1.35, w: 12.13, colW: [1.9, 1.9, 1.7, 2.4, 1.5, 2.73], rowH: [0.4, 0.75, 0.75] });
  s.addShape(pres.shapes.RECTANGLE, { x: 0.6, y: 3.45, w: 0.25, h: 0.22, fill: { color: GREEN }, line: { width: 0 } });
  txt(s, "sees it", { x: 0.9, y: 3.42, w: 1.2, h: 0.3, fontSize: 11 });
  s.addShape(pres.shapes.RECTANGLE, { x: 2.0, y: 3.45, w: 0.25, h: 0.22, fill: { color: RED }, line: { width: 0 } });
  txt(s, "sees it, although the ideal goal says it should not", { x: 2.3, y: 3.42, w: 4.5, h: 0.3, fontSize: 11 });
  bcard(s, 0.6, 3.9, 6.0, 2.6, "Leaks by design", [
    "To the user: the number of matches s_c − s_d (intended), plus the multiset of real TĪ values hidden among n dummies.",
    "The authors say so themselves: “in our basic protocol, the value of TĪ(p,q) is fully obtained by the user”.",
    "My inference: the number of records M is also visible from |T| − n.",
  ], AMBER, { bs: 12, gap: 6 });
  bcard(s, 6.73, 3.9, 6.0, 2.6, "Not discussed in the paper", [
    "Collusion; many users (sybil); query patterns across sessions; a cheating server returning wrong results.",
    "No query budget, no bound on |q| (w_min / w_max), no minimum threshold.",
    "NIZK stops non-binary queries, but not valid binary queries chosen adversarially (probe e_j, group testing).",
  ], PURPLE, { bs: 12, gap: 6 });
  src(s, SH + " §2 (threat model, leakage), §4 (malicious user), §8 (quotations)");
}

// Shimizu: results
{
  const s = slide("Shimizu 2015: main results", "Shimizu et al. 2015");
  tags(s, ["FROM THE PAPER", "MY ANALYSIS"]);
  const r = (t, o = {}) => TD(t, Object.assign({ align: "center" }, o));
  table(s, [
    [TH("Table 2"), TH("ChEMBL_1000"), TH("ChEMBL Full (1,292,344)")],
    [TD("Proposed protocol — server CPU (s)"), r("0.69"), r("167.19", { bold: true })],
    [TD("Proposed protocol — client CPU (s)"), r("1.53"), r("172.37", { bold: true })],
    [TD("Generic MPC (Fairplay) — server CPU (s)"), r("4,075.15"), r("did not finish in 24 h", { color: RED })],
    [TD("Generic MPC (Fairplay) — client CPU (s)"), r("4,366.18"), r("—")],
    [TD("Proposed: server → client (MB)"), r("2.24"), r("265.33")],
    [TD("Proposed: client → server (MB)"), r("0.03"), r("0.03")],
    [TD("Generic MPC: server → client (MB)"), r("42.50"), r("—")],
    [TD("Generic MPC: client → server (MB)"), r("2,128.00"), r("—")],
  ], { x: 0.6, y: 1.35, w: 7.2, colW: [3.5, 1.6, 2.1], rowH: 0.36 });
  txt(s, "Setup: MACCS 166-bit fingerprints, Jaccard θ = 0.8, 10,000 dummies; one Xeon 2.9 GHz core, 64 GB; both parties on the same machine (no network); 5 runs averaged.",
    { x: 0.6, y: 4.75, w: 7.2, h: 0.65, fontSize: 11, italic: true, color: GRAY });
  const big = (x, y, n, l, col) => {
    s.addShape(pres.shapes.RECTANGLE, { x, y, w: 2.24, h: 1.45, fill: { color: PALE }, line: { color: col, width: 1 } });
    txt(s, n, { x, y: y + 0.12, w: 2.24, h: 0.6, fontSize: 26, bold: true, color: col, align: "center", fontFace: "Cambria" });
    txt(s, l, { x: x + 0.1, y: y + 0.75, w: 2.04, h: 0.65, fontSize: 11, align: "center" });
  };
  big(8.1, 1.35, "≈ 3 min", "per party for 1.29 M records", BLUE);
  big(10.49, 1.35, "2 msgs", "only two messages exchanged", BLUE);
  big(8.1, 2.95, "36,900×", "faster than generic MPC (abstract)", GREEN);
  big(10.49, 2.95, "12,000×", "less communication (abstract)", GREEN);
  card(s, 8.1, 4.55, 4.63, 1.95, "How I read these numbers",
    "Strong practical result for 2015. But: no network measured, one core, a 2015-era MPC baseline (Fairplay without Free-XOR / GRR), and the two ratios are not derived in the text.", PURPLE, { bs: 12.5, hs: 13.5 });
  card(s, 0.6, 5.5, 7.2, 1.0, "Real data", "ChEMBL is public; the release number (“latest version” at the time) is not stated.", BLUE, { bs: 11.5, hs: 13 });
  src(s, SH + " §5 (Implementation, Experimental setup, Results, Table 2)");
}

// 5. Key visual 2: Shimizu Fig. 3 recomputed
{
  const s = slide("Key point 2: hit-query bound assumes θ ≥ 0.7 and dense data", "Shimizu et al. 2015");
  tags(s, ["RECOMPUTED", "MY ANALYSIS"]);
  const xs = ["1", "10", "10²", "10³", "10⁴", "10⁵", "10⁶"];
  const line = (b) => xs.map((_, k) => +(b + k).toFixed(2));
  s.addChart(pres.charts.LINE, [
    { name: "θ = 0.7", labels: xs, values: line(-17.93) },
    { name: "θ = 0.8", labels: xs, values: line(-25.64) },
    { name: "θ = 0.9", labels: xs, values: line(-32.30) },
    { name: "θ = 1.0", labels: xs, values: line(-37.21) },
  ], Object.assign(chartBase("Upper bound on P(at least one hit query in x queries), ℓ = 166"), {
    x: 0.6, y: 1.35, w: 7.0, h: 4.6, chartColors: [RED, AMBER, GREEN, BLUE], lineSize: 2.25, lineDataSymbol: "circle", lineDataSymbolSize: 6,
    valAxisMinVal: -40, valAxisMaxVal: -10, valAxisMajorUnit: 5,
    showCatAxisTitle: true, catAxisTitle: "x = number of queries", catAxisTitleFontSize: 10.5, catAxisTitleColor: GRAY,
    showValAxisTitle: true, valAxisTitle: "log10 of upper bound", valAxisTitleFontSize: 10.5, valAxisTitleColor: GRAY,
  }));
  txt(s, "Recomputed from Eq. (S1) (ℓ = 166, w = 0.28, 60-digit precision); not read from the figure. Values at x = 1, 10, 10⁵, 10⁶ from the review table; the bound grows exactly linearly in x, so 10²–10⁴ follow.",
    { x: 0.6, y: 6.0, w: 7.0, h: 0.55, fontSize: 9.5, italic: true, color: GRAY });
  table(s, [
    [TH("θ"), TH("x = 1"), TH("x = 10⁶")],
    [TD("0.7", { bold: true, color: RED }), TD("1.18·10⁻¹⁸"), TD("1.18·10⁻¹²")],
    [TD("0.8", { bold: true, color: AMBER }), TD("2.31·10⁻²⁶"), TD("2.31·10⁻²⁰")],
    [TD("0.9", { bold: true, color: GREEN }), TD("4.99·10⁻³³"), TD("4.99·10⁻²⁷")],
    [TD("1.0", { bold: true, color: BLUE }), TD("6.13·10⁻³⁸"), TD("6.13·10⁻³²")],
  ], { x: 7.85, y: 1.35, w: 4.88, colW: [0.9, 1.99, 1.99], rowH: 0.32 });
  bcard(s, 7.85, 3.1, 4.88, 3.4, "Why this does not transfer to my setting", [
    "Assumes θ ≥ 0.7 and dense 166-bit fingerprints (bit frequency 0.28).",
    "Attacker guesses at random from an i.i.d. Bernoulli(0.28) model (“rather rough approximation”, authors).",
    "Rare variants: very sparse vectors and a small calibrated τ → one shared variant may already give a hit. Not measured yet.",
  ], PURPLE, { bs: 12, gap: 5 });
  src(s, SH + " §4 (Thresholding vs full score; Fig. 3 recomputation table; AF1 §5)");
}

// Shimizu: strengths and weaknesses
{
  const s = slide("Shimizu 2015: strengths and weaknesses", "Shimizu et al. 2015");
  tags(s, ["FROM THE PAPER", "MY ANALYSIS"]);
  bcard(s, 0.6, 1.35, 3.9, 5.15, "Strengths", [
    "General integer threshold Tversky formula with GCD reduction; covers Jaccard and Dice (Definition 1).",
    "All operations are linear → additive HE is enough; two messages; millions of records (Table 2).",
    "Looks beyond semi-honest: regression attack (with a hit-query analysis) and illegal-query attack (with NIZK).",
    "Good engineering detail: the server recomputes Enc(−|q|) from the bit ciphertexts, so no extra proof is needed.",
  ], GREEN, { bs: 13.5, gap: 10 });
  bcard(s, 4.72, 1.35, 3.9, 5.15, "Limitations the authors state", [
    "An efficient way to create dummies is future work; the dummy distribution must stay secret.",
    "The i.i.d. Bernoulli model behind Fig. 3 is “a rather rough approximation”.",
    "The effect of sign-preserving randomisation (r1·TĪ + r2) is hard to quantify; it was not implemented.",
    "The Fairplay baseline lacks Free-XOR / GRR.",
  ], AMBER, { bs: 13.5, gap: 10 });
  bcard(s, 8.84, 1.35, 3.89, 5.15, "Weaknesses in my view", [
    "Output privacy is heuristic: Theorem 1 holds only if the user cannot tell dummies from real values — tested by simulation, not proved.",
    "Hit-query analysis only for θ ≥ 0.7, dense data, a random-guessing attacker.",
    "No simulation-based security definition; NIZK given only as intuition.",
    "Two parties only; secp192k1 ≈ 96-bit security (my inference; paper: “more secure than 1024-bit RSA”).",
  ], PURPLE, { bs: 13.5, gap: 10 });
  src(s, SH + " §0, §6 (strengths and weaknesses)");
}

// Shimizu: my own findings
{
  const s = slide("Shimizu 2015: my own findings while checking the details", "Shimizu et al. 2015");
  tags(s, ["MY ANALYSIS"]);
  card(s, 0.6, 1.35, 4.0, 2.45, "1  Empty vectors give a false match",
    "If p = q = 0: TI = 0/0 is undefined, but TĪ = 0 ≥ 0 → counted as similar.\nNIZK checks only q_k ∈ {0,1}; the paper even uses q = 0 in its analysis.\nMy Guard 1 (|q| ≥ 1, |x_i| ≥ 1) closes this.", PURPLE, { bs: 12.5, hs: 13.5 });
  card(s, 0.6, 3.95, 4.0, 2.55, "2  The “≈ 3 GB” estimate does not add up",
    "Results text: generic MPC on the full set needs ≈ 3 GB client → server.\nTable 2: 2,128 MB for 1,000 records → × 1,292 ≈ 2.7 TB.\nLikely a unit or arithmetic slip. I will not cite it.", PURPLE, { bs: 12.5, hs: 13.5 });
  card(s, 4.78, 1.35, 4.0, 5.15, "3  Reconstruction after a hit (Alg. S1)",
    "Theorem S1: after one hit query, flipping bits one by one reveals p in ≤ 2ℓ queries.\nAs written, Alg. S1 is always correct for Jaccard only when b − a = 1 (each flip moves TĪ by a or b; the stop value lies in [−max(a,b)+1, 0]).\nThe loop can also run out of bits for some hit queries (my algebraic example: ℓ = 100, |p| = 40, τ = 1/20).\nProof of Theorem S1: indices swapped in both cases (conclusion still right).\nNot a security result: an attacker can repair the algorithm.", PURPLE, { bs: 12.5, hs: 13.5 });
  const ok = (t) => TD(t, { color: GREEN, bold: true, align: "center", fontSize: 11 }), bad = (t) => TD(t, { color: RED, bold: true, align: "center", fontSize: 11 }), c = (t) => TD(t, { align: "center", fontSize: 11 });
  table(s, [
    [TH("τ = a/b", { fontSize: 11 }), TH("b − a", { fontSize: 11 }), TH("Alg. S1 as written", { fontSize: 11 })],
    [c("1/2, 2/3, 4/5"), c("1"), ok("correct for all records")],
    [c("7/10"), c("3"), bad("wrong for some records")],
    [c("1/5"), c("4"), bad("wrong for some records")],
    [c("1/20"), c("19"), bad("wrong for some records")],
  ], { x: 8.96, y: 1.35, w: 3.77, colW: [1.1, 0.7, 1.97], rowH: 0.32 });
  txt(s, "My small simulation, SYNTHETIC (initial hit q = p); kept outside experiments/results, so only the pattern is shown, no rates.", { x: 8.96, y: 3.0, w: 3.77, h: 0.65, fontSize: 9.5, italic: true, color: GRAY });
  card(s, 8.96, 3.75, 3.77, 2.75, "4–5  Dummies leak more than drawn",
    "Experiment: 10,000 dummies vs 1.29 M records → the user practically sees the database’s TĪ histogram.\nFig. 4 attacker weights the prior to the power L → suboptimal; the curve is a lower bound on leakage, not an upper bound.", PURPLE, { bs: 12, hs: 13 });
  src(s, SH + " §4 (Theorem S1 / Alg. S1 notes 1–4, dummy padding, edge case 0/0), §5 (3 GB)");
}

// PRISM: problem and encodings
{
  const s = slide("PRISM 2025: the problem and the two encodings", "PRISM 2025");
  tags(s, ["FROM THE PAPER"]);
  bcard(s, 0.6, 1.35, 5.2, 2.75, "Problem", [
    "Few cases per institution; GDPR blocks pooling raw genomes.",
    "MPC usually needs several non-colluding servers and heavy communication.",
    "PRISM moves the load from communication to computation on one cloud.",
    "Task: find candidate variants that fit an inheritance model — recessive, dominant, de novo — in a family trio or affected / unaffected cohort.",
  ], TEAL, { bs: 12, gap: 5 });
  const c = (t, o = {}) => TD(t, Object.assign({ align: "center", fontSize: 12 }, o));
  table(s, [
    [TH("Genotype"), TH("Code (2 digits)"), TH("Meaning")],
    [c("./.  or  0/0"), c("00", { bold: true }), c("missing = reference")],
    [c("x/0"), c("01", { bold: true }), c("heterozygous, “disease-causing”")],
    [c("x/x"), c("10", { bold: true }), c("homozygous, “disease-causing”")],
  ], { x: 0.6, y: 4.3, w: 5.2, colW: [1.4, 1.4, 2.4], rowH: 0.36 });
  txt(s, "Each digit is a separate ciphertext; one slot = one variant (blocks of variants).", { x: 0.6, y: 5.85, w: 5.2, h: 0.6, fontSize: 11, italic: true, color: GRAY });
  card(s, 6.05, 1.35, 3.25, 3.4, "MUL-IN",
    "Recessive / dominant (Alg. 1): per digit 1 − (v − q)² = 1 if equal; multiply over all samples and both digits, then sum over variants. De novo (Alg. 3) differs.\nDepth 12.\nOutput: the number of passing variants.", GRAY, { bs: 14.5 });
  card(s, 9.48, 1.35, 3.25, 3.4, "ADD-IN",
    "Add the indicators, subtract the expected total, multiply by random r, shuffle.\nDepth 2.\nOutput: a shuffled vector — 0 = pass, random = fail.", TEAL, { bs: 14.5 });
  card(s, 6.05, 4.95, 6.68, 1.55, "Trade-off reported by the paper",
    "ADD-IN is up to 17× (recessive / dominant) and up to 22× (de novo) faster, but its result ciphertext is 201–805 MB instead of 10.5 MB.", BLUE, { bs: 12.5, hs: 13 });
  src(s, PR + " §0, §2.1, §3.2 (Table 1), §3.4 (Alg. 1–4)");
}

// PRISM: protocol
{
  const s = slide("PRISM 2025: how the protocol works", "PRISM 2025");
  tags(s, ["FROM THE PAPER", "MY ANALYSIS"]);
  box(s, 0.6, 1.4, 2.7, 1.75, "Hospitals A–D", "② Encrypt genotypes under the joint pk (BFV, OpenFHE); upload once.", TEAL, { bs: 11.5 });
  box(s, 4.35, 1.4, 3.7, 1.75, "One cloud (honest-but-curious)", "④ Filters every variant separately (Alg. 1–4). No interaction during computation.", AMBER, { bs: 11.5 });
  box(s, 9.1, 1.4, 3.63, 1.75, "Researcher", "③ Sends an encrypted query: expected genotype per family member; approved by the committee first.", BLUE, { bs: 11.5 });
  harrow(s, 3.35, 2.25, 0.95, "ciphertexts", TEAL, { ls: 11 });
  harrow(s, 8.1, 2.25, 0.95, "query", BLUE, { left: true, ls: 11 });
  box(s, 4.35, 3.75, 3.7, 1.55, "Key Management Committee", "① DKG → one pk; each member keeps sk_i.\n⑤ Partial decryption (3–5 institutions).", PURPLE, { bs: 11.5 });
  varrow(s, 6.2, 3.17, 0.55, AMBER);
  txt(s, "encrypted result", { x: 6.3, y: 3.25, w: 1.7, h: 0.3, fontSize: 11, color: AMBER });
  harrow(s, 8.1, 4.5, 0.95, "partial dec.", PURPLE, { ls: 11 });
  box(s, 9.1, 3.75, 3.63, 1.55, "Researcher combines → PLAINTEXT", "⑥ Candidate list filtered against ClinVar (incidental findings), then released.", RED, { bs: 11.5 });
  card(s, 0.6, 3.75, 3.5, 2.75, "De novo has no query vector",
    "Alg. 3–4 take only the affected / unaffected sample sets. The researcher’s “query” is the split itself; the paper does not say whether it is hidden from the cloud.", GRAY, { bs: 11.5, hs: 13 });
  card(s, 4.35, 5.5, 8.38, 1.0, "Step ⑤ is described two ways (my analysis)",
    "§4 / Fig. 2: cloud → committee → researcher.  §5.2: cloud → researcher → committee. This changes who can refuse to decrypt.", RED, { bs: 11.5, hs: 13 });
  src(s, PR + " §3.3 (steps 1–6, Fig. 2 vs §5.2, de novo without Q[i])");
}

// PRISM: threat model
{
  const s = slide("PRISM 2025: threat model — who sees what", "PRISM 2025");
  tags(s, ["FROM THE PAPER", "MY ANALYSIS"]);
  const Y = (t) => TD(t, { color: GREEN, bold: true, align: "center", fontSize: 11.5 }), N = (t) => TD(t, { color: GRAY, align: "center", fontSize: 11.5 }), R = (t) => TD(t, { color: RED, bold: true, align: "center", fontSize: 11.5 }), D = (t) => TD(t, { fontSize: 11.5 });
  table(s, [
    [TH("Party"), TH("Genotypes"), TH("Query"), TH("Filter result"), TH("Protected by / assumed")],
    [TD("Hospital (data owner)", { bold: true, fontSize: 11.5 }), Y("own only"), N("no"), N("no"), D("Not detailed")],
    [TD("Cloud", { bold: true, fontSize: 11.5 }), N("encrypted"), N("encrypted"), N("encrypted (knows the shuffle)"), D("BFV semantic security; honest-but-curious")],
    [TD("Committee member", { bold: true, fontSize: 11.5 }), N("no"), N("approves it"), N("partial decryption"), D("At most t − 1 members collude")],
    [TD("Researcher", { bold: true, fontSize: 11.5 }), N("no"), Y("yes"), R("PLAINTEXT"), D("“Trusted to handle the final decrypted results responsibly” (§5.1); honest-but-curious (§5.4)")],
  ], { x: 0.6, y: 1.35, w: 12.13, colW: [2.1, 1.5, 1.4, 2.4, 4.73], rowH: [0.38, 0.4, 0.45, 0.4, 0.55] });
  bcard(s, 0.6, 3.75, 6.0, 2.75, "Defence against the researcher = governance", [
    "Access only to approved families / cohorts (§5.4.1).",
    "Mandatory query review and query bundling: “Single-variant or single-gene queries are forbidden” (§5.4.2).",
    "Automatic incidental-findings filter against a mutation database such as ClinVar before release (§5.4.3).",
    "Out of scope: membership inference and uniqueness attacks (§5.4).",
  ], TEAL, { bs: 12, gap: 5 });
  bcard(s, 6.73, 3.75, 6.0, 2.75, "Not discussed (my reading)", [
    "Researcher colluding with the cloud (the cloud knows the shuffle permutation).",
    "A malicious cloud; malformed query values outside {0,1}.",
    "Repeated / adaptive queries; leakage from the count (MUL-IN) or the random pattern (ADD-IN).",
    "IND-CPA^D and noise flooding of partial decryptions (Cheon et al. 2024; Checri et al. 2024).",
  ], PURPLE, { bs: 12, gap: 5 });
  src(s, PR + " §2.2–§2.3, §4 (security analysis)");
}

// PRISM: main results
{
  const s = slide("PRISM 2025: main results", "PRISM 2025");
  tags(s, ["FROM THE PAPER"]);
  const L = ["Recessive / dominant\n1.6 M variants, 128 samples", "De novo\n6.4 M variants, 16 samples"];
  s.addChart(pres.charts.BAR, [
    { name: "MUL-IN", labels: L, values: [254, 33] },
    { name: "ADD-IN", labels: L, values: [15, 1.5] },
  ], Object.assign(chartBase("Server runtime (s), text §7"), {
    x: 0.6, y: 1.35, w: 4.6, h: 3.55, barDir: "col", barGrouping: "clustered", chartColors: [GRAY, TEAL], showValue: true, dataLabelFontSize: 11, dataLabelFormatCode: "General",
    valAxisMinVal: 0, valAxisMaxVal: 300,
  }));
  s.addChart(pres.charts.BAR, [
    { name: "MUL-IN", labels: ["2 members", "4 members", "8 members"], values: [214, 218, 224] },
    { name: "ADD-IN", labels: ["2 members", "4 members", "8 members"], values: [508, 698, 979] },
  ], Object.assign(chartBase("Decryption (ms), Table 7"), {
    x: 5.4, y: 1.35, w: 4.0, h: 3.55, barDir: "col", barGrouping: "clustered", chartColors: [GRAY, TEAL], showValue: true, dataLabelFontSize: 10.5,
    valAxisMinVal: 0, valAxisMaxVal: 1100,
  }));
  const c = (t, o = {}) => TD(t, Object.assign({ align: "center", fontSize: 10.5 }, o));
  table(s, [
    [TH("Table 5", { fontSize: 10.5 }), TH("MUL-IN", { fontSize: 10.5 }), TH("ADD-IN", { fontSize: 10.5 })],
    [c("1.6 M"), c("10.5 MB / 222 ms"), c("201 MB / 372 ms")],
    [c("3.2 M"), c("10.5 MB / 218 ms"), c("403 MB / 698 ms")],
    [c("6.4 M"), c("10.5 MB / 216 ms"), c("805 MB / 1.258 s")],
  ], { x: 9.6, y: 1.35, w: 3.13, colW: [0.73, 1.2, 1.2], rowH: 0.42 });
  txt(s, "Result ciphertext / decryption time, recessive / dominant, 4 committee members. Table 7 chart: 3.2 M variants. Upload: 805 MB once per institution for 6.4 M variants.", { x: 9.6, y: 3.15, w: 3.13, h: 1.5, fontSize: 10, italic: true, color: GRAY });
  card(s, 0.6, 5.1, 6.0, 1.4, "Real data (Table 2)",
    "Exomes of two trios (cerebrofaciothoracic dysplasia), MUL-IN recessive: 1.831 / 1.827 min; 12 / 7 revealed variants; causal gene TMCO1 found.", BLUE, { bs: 12, hs: 13 });
  card(s, 6.73, 5.1, 6.0, 1.4, "Setup",
    "Google Cloud, 360 vCPU AMD Genoa, 708 GB RAM, OpenMP with 256 workers; BFV-RNS in OpenFHE, 128-bit; only server-side computation is timed.", GRAY, { bs: 12, hs: 13 });
  src(s, PR + " §0, §5 (§7 text, Tables 2, 5, 7)");
}

// Key visual 3: PRISM vs 2PC
{
  const s = slide("Key point 3: PRISM vs 2PC on an uneven baseline", "PRISM 2025");
  tags(s, ["≈ READ FROM FIGURE", "MY ANALYSIS"]);
  const cats = ["16 samples", "128 samples", "256 samples"];
  s.addChart(pres.charts.LINE, [
    { name: "ADD-IN, 1.6 M variants", labels: cats, values: [0.035, 0.24, 0.50] },
    { name: "2PC, 1.6 M variants", labels: cats, values: [0.19, 0.31, 0.37] },
    { name: "ADD-IN, 6.4 M variants", labels: cats, values: [0.11, 0.88, 1.7] },
    { name: "2PC, 6.4 M variants", labels: cats, values: [0.58, 1.1, 1.3] },
  ], Object.assign(chartBase("Runtime ≈ minutes (read from Fig. 3; recessive / dominant)"), {
    x: 0.6, y: 1.35, w: 6.6, h: 4.3, chartColors: ["5FB3A9", "E0A458", TEAL, RED], lineSize: 2.5, lineDataSymbol: "circle", lineDataSymbolSize: 7,
    valAxisMinVal: 0, valAxisMaxVal: 2, valAxisMajorUnit: 0.5,
    showValAxisTitle: true, valAxisTitle: "≈ minutes", valAxisTitleFontSize: 10.5, valAxisTitleColor: GRAY,
  }));
  txt(s, "All values ≈ (read from figure), about one significant digit. Category spacing is not to scale (the paper uses a log–log plot). Cross-check with the text: ADD-IN 1.6 M / 128 ≈ 0.24 min ≈ 15 s ✓. 3.2 M omitted for clarity (same crossover); 32 and 64 samples not read.",
    { x: 0.6, y: 5.72, w: 6.6, h: 0.8, fontSize: 10, italic: true, color: GRAY });
  const W = (t) => TD(t, { align: "center", fontSize: 11.5, bold: true, color: TEAL }), T = (t) => TD(t, { align: "center", fontSize: 11.5, bold: true, color: RED });
  table(s, [
    [TH("Samples"), TH("Faster (all three sizes)")],
    [TD("16", { align: "center" }), W("ADD-IN")],
    [TD("128", { align: "center" }), W("ADD-IN (small margin)")],
    [TD("256", { align: "center" }), T("2PC")],
  ], { x: 7.45, y: 1.35, w: 5.28, colW: [1.4, 3.88], rowH: 0.34 });
  bcard(s, 7.45, 2.85, 5.28, 2.3, "Uneven comparison (favours PRISM)", [
    "PRISM: one machine, 360 vCPU, 708 GB; server compute only, no network.",
    "2PC: two servers × 44 vCPU (88 in total, ≈ 4× fewer) over WAN, 127 ms / 154 Mbps.",
    "Not stated whether the 2PC numbers were re-measured or taken from Akgün et al. 2021.",
  ], RED, { bs: 11.5, gap: 4, hs: 13.5 });
  card(s, 7.45, 5.3, 5.28, 1.2, "“1024 cores, 4096 samples in minutes” (§7)",
    "No machine, table or figure; matches a ×4 linear projection of Fig. 3–4. I treat it as a projection.", GRAY, { bs: 11, hs: 12.5 });
  src(s, PR + " §5 (Fig. 3 reading table, machine asymmetry, 1024-core figures)");
}

// PRISM: strengths and weaknesses
{
  const s = slide("PRISM 2025: strengths and weaknesses", "PRISM 2025");
  tags(s, ["FROM THE PAPER", "MY ANALYSIS"]);
  bcard(s, 0.6, 1.35, 3.9, 5.15, "Strengths", [
    "Exact results (integer BFV), one cloud, no interaction during computation.",
    "Key split over a committee (DKG in OpenFHE); decryption cost for 2 / 4 / 8 members reported (Table 7).",
    "Clear time vs output-size trade-off between MUL-IN and ADD-IN (Tables 3–7).",
    "Validated on real patients with a known causal gene (Table 2); open code.",
  ], GREEN, { bs: 13.5, gap: 10 });
  bcard(s, 4.72, 1.35, 3.9, 5.15, "Limitations the authors state", [
    "ADD-IN result ciphertexts are large; download time grows (§7).",
    "2PC scales better “beyond 256 samples” (§6.2) — by Fig. 3 already at 256.",
    "Membership inference and uniqueness attacks out of scope (§5.4).",
    "Complex inheritance patterns left for future work (§8).",
  ], AMBER, { bs: 13.5, gap: 10 });
  bcard(s, 8.84, 1.35, 3.89, 5.15, "Weaknesses in my view", [
    "The researcher receives plaintext; privacy against the researcher rests on governance; no leakage quantification or query budget.",
    "No formal security definition, ideal functionality or proof; security rests on “semantic security” of BFV.",
    "Parameters n, t, q, flooding, DKG time and communication not reported; timing data not described.",
    "“Rare” = frequency < 5% (§6.1), not < 1%.",
  ], PURPLE, { bs: 13.5, gap: 10 });
  src(s, PR + " §0, §6.1–§6.3");
}

// PRISM: my own findings
{
  const s = slide("PRISM 2025: my own findings while checking the details", "PRISM 2025");
  tags(s, ["MY ANALYSIS"]);
  card(s, 0.6, 1.35, 4.0, 2.5, "1  Key model is stated two ways",
    "“unlike PRISM’s single-key model” (§2.1) vs “t-out-of-n” (§1, §5).\nPublic code (commit f67470a): N-of-N additive keys; all parties decrypt.\nI write this neutrally and never call PRISM “single-key”.", PURPLE, { bs: 12.5, hs: 13.5 });
  card(s, 0.6, 4.0, 4.0, 2.5, "2  Output vs ClinVar filter",
    "§5.4.3 filters “the final list of candidate variants” against ClinVar → identities are needed.\n§5.3: ADD-IN “does not link them to their original location”. MUL-IN returns a count, yet Table 2 lists gene names.\nBoth claims cannot hold fully.", PURPLE, { bs: 12.5, hs: 13.5 });
  card(s, 4.78, 1.35, 4.0, 2.5, "3  Two decryption flows",
    "§4 / Fig. 2: hospitals in the committee receive the filtered data.\n§5.2: the researcher receives the ciphertext and picks ≥ t members.\nThe paper does not choose; the threat model differs.", PURPLE, { bs: 12.5, hs: 13.5 });
  card(s, 4.78, 4.0, 4.0, 2.5, "4  “Much flatter growth” (de novo, §6.3)",
    "Read from Fig. 4 (≈): 16 → 256 samples, MUL-IN grows ≈ 12–14×, ADD-IN ≈ 16–19×.\nOn log–log the lines are almost parallel; ADD-IN is only flatter in absolute terms (smaller constant).", PURPLE, { bs: 12.5, hs: 13.5 });
  bcard(s, 8.96, 1.35, 3.77, 5.15, "5  Small errors", [
    "Alg. 2 line 9 subtracts E(s); after adding two digits the range is 0..2s, so it should be 2s (the code uses 2s).",
    "Range “(−1, 1 − s)” in §4.3: ends reversed; lower end is −s for one digit, −2s for two.",
    "Symbol v in Tables 3–4 is never defined.",
    "The Data availability statement says no new data were produced or analysed; the abstract says the data can be found on GitHub.",
  ], PURPLE, { bs: 12, gap: 6, hs: 13.5 });
  src(s, PR + " §2.3, §3.3–§3.4, §5 (Fig. 4 reading), §6.3; key-model note: research plan notes §4 #1");
}

// 10. Key visual 4: comparison table
{
  const s = slide("Key point 4: Shimizu vs PRISM vs my research", "My research");
  tags(s, ["FROM THE PAPER", "MY ANALYSIS", "PLAN"]);
  const h = (t) => TH(t, { fontSize: 12.5 }), d = (t, o = {}) => TD(t, Object.assign({ fontSize: 11 }, o)), a = (t) => TD(t, { fontSize: 12, bold: true, color: BLUE });
  table(s, [
    [h("Aspect"), h("Shimizu et al. 2015"), h("PRISM 2025"), h("My research")],
    [a("Data object"), d("Chemical fingerprints, MACCS 166 bit, dense"), d("Rare-disease variants inside one family trio or affected / unaffected cohort"), d("Rare disease as well: rare-variant vector per patient, 1000G chr22 (REAL), L = 4096 / 8192, very sparse")],
    [a("Scheme"), d("Additive HE (lifted EC-ElGamal, secp192k1)"), d("BFV (OpenFHE), joint key by DKG; depth 2 / 12"), d("BFV; depth 1 for [[Z_i]] (full Stage 2 parameters unverified: may need depth 2 / n = 16384). Stage 1 single key; Stage 2 3-of-3 joint key")],
    [a("Function"), d("Thresholded Tversky / Jaccard per record"), d("Per-locus Mendelian filter; test “= 0”"), d("Find rare-disease patients who are genetically similar (share rare variants) across hospitals: Jaccard threshold, sign test Z_i ≥ 0 (wrap-around guard)")],
    [a("Output to querier"), d("Count of similar compounds (user also sees TĪ values among dummies)"), d("Plaintext: count (MUL-IN) or 0 / random vector (ADD-IN)"), d("Decision bits only: Mode A 1 bit per query; Mode B 1 bit per candidate (reveals record index i)")],
    [a("Who holds the key"), d("The querier (user)"), d("Committee (paper t-of-n; code N-of-N)"), d("Stage 1: one hospital — sees Z_i (weaker than PRISM). Stage 2: nobody alone", { color: RED })],
    [a("Threat model"), d("2 parties; semi-honest + malicious user (NIZK per bit)"), d("Honest-but-curious cloud; researcher held by governance"), d("Stage 1: cloud and key holder do not collude; clinician malicious in the choice of q values (malformed ciphertexts out of scope). Stage 2: semi-honest hospitals, dishonest-majority MPC (2 of 3 may collude)")],
    [a("Formal proof"), d("Theorem 1, conditional on an unproven assumption"), d("None"), d("Stage 2 planned: ideal functionality + simulation sketch (not done)", { color: GRAY })],
    [a("Leakage analysis"), d("Hit-query bound (θ ≥ 0.7, i.i.d.) + dummy simulation"), d("None; membership inference out of scope"), d("Planned: measured under LD and query budget B (not done)", { color: GRAY })],
  ], { x: 0.6, y: 1.35, w: 12.13, colW: [1.75, 3.3, 3.3, 3.78], rowH: [0.34, 0.5, 0.55, 0.55, 0.5, 0.48, 0.72, 0.46, 0.46] });
  src(s, SH + " §7B; " + PR + " §7.2; Progress_Report_3_v1_2026-12-01.pptx slides 19–20; research plan notes §3");
}

// 10b. PRISM vs my research: same tools, different security problem
{
  const s = slide("PRISM vs my research: same tools, different security problem", "My research");
  tags(s, ["FROM THE PAPER", "MY ANALYSIS", "PLAN"], 0.98);
  const h = (t) => TH(t, { fontSize: 13 }), d = (t, o = {}) => TD(t, Object.assign({ fontSize: 12 }, o)), a = (t) => TD(t, { fontSize: 12.5, bold: true, color: BLUE });
  table(s, [
    [h("Aspect"), h("PRISM 2025"), h("My research")],
    [a("Function"), d("Rare disease: filters each variant locus separately; test “= 0”"), d("Rare disease as well: finds patients who are genetically similar (share rare variants) — one patient vs many patients over many loci; threshold test Z_i ≥ 0")],
    [a("Who asks about whose data"), d("A researcher analyses their own family trio or affected / unaffected cohort, pooled from the institutions"), d("A clinician queries other hospitals’ rare-disease patient databases")],
    [a("Output"), d("Plaintext to the researcher; protected by governance only"), d("1 bit; in Stage 2 no party sees the score (planned)")],
    [a("Attacker on the output"), d("The querying researcher is not modelled as an attacker (membership inference out of scope); the cloud is honest-but-curious, < t members collude"), d("A clinician asking repeatedly (probe / padding queries, Beacon-style LD reconstruction) and the key-holding hospital (Stage 1)")],
    [a("Defence"), d("Approved cohorts and query review (no single-variant / single-gene queries); no technical limit on queries"), d("Planned: query policy (w_min, τ_min, binary check, |q| recomputed by server, budget B), noise flooding, dishonest-majority MPC — each piece published")],
    [a("Proof"), d("None"), d("Planned: ideal functionality F_SPQ + simulation proof sketch (not done)", { color: GRAY })],
  ], { x: 0.6, y: 1.4, w: 12.13, colW: [2.2, 4.45, 5.48], rowH: [0.36, 0.55, 0.6, 0.42, 0.7, 0.7, 0.42] });
  card(s, 0.6, 5.3, 7.25, 1.3, "Key sentence",
    "Same domain (rare disease) and same cryptographic tools as PRISM; PRISM filters variants, I search for patients. My problem is finding rare-disease patients who are genetically similar (share rare variants) across many hospitals, so the main threat is leakage from repeated answers. My contribution is the threat model, proof and attack–defence evaluation for that problem, not a new primitive.", BLUE, { bs: 11, hs: 12.5 });
  card(s, 8.03, 5.3, 4.7, 1.3, "Honest notes",
    "Stage 1 (single key) is weaker than PRISM against the key holder; Stage 2 is meant to close this.\nPRISM also covers affected / unaffected cohorts, not only families.", RED, { bs: 11, hs: 12.5 });
  src(s, PR + " §2–§4, §7.2; research plan notes §7 (2026-11-12, 2026-11-27, 2026-12-01)");
}

// 11. What this means for my research
{
  const s = slide("What this means for my research", "My research");
  tags(s, ["MY ANALYSIS"]);
  bcard(s, 0.6, 1.35, 3.95, 5.15, "I must not claim", [
    "The division-free Jaccard offset Z_i (Shimizu Def. 1; also Essex 2019, Brainlab patent).",
    "Releasing a threshold decision instead of a score (Shimizu; Salem 2019; Pratapa & Essex 2024).",
    "Server recomputes |q|; rejecting non-binary queries (Shimizu; EdalatNejad 2023).",
    "First threshold / multiparty BFV in OpenFHE for rare disease; one cloud without interaction (PRISM).",
    "“Faster than PRISM” — different function, data, machine.",
    "Stage 2 building blocks or the move to genomes: decryption-to-shares (Mouchet 2021), query budget (Raisaro 2017; Salem 2019), private SNP Jaccard (Woods 2023), “first for SNPs” (Shimizu already names SNPs).",
  ], RED, { bs: 11.5, gap: 5 });
  bcard(s, 4.72, 1.35, 3.95, 5.15, "Honest difference (both ways)", [
    "Same disease area as PRISM (rare disease), different task: finding rare-disease patients who are genetically similar (share rare variants) across hospitals, not a per-locus variant filter; genomes, not compounds.",
    "Querier gets decision bits only, not plaintext counts or visible scores.",
    "But Stage 1 is weaker: the key-holding hospital decrypts Z_i and learns c_i = ⟨q, x_i⟩, |q| and much of q. Weaker than PRISM against the key holder, and weaker than Shimizu for query privacy.",
    "Other direction: BFV gives one ciphertext per vector, a binary check without O(L) NIZKs, and cloud outsourcing with both sides encrypted — already published (EdalatNejad 2023; SQUiD 2024), so a difference from the baseline, not novelty.",
    "Stage 2 is meant to close the key-holder gap: no party decrypts Z_i (decryption-to-shares + MPC). Planned, not built.",
  ], AMBER, { bs: 11.5, gap: 5 });
  bcard(s, 8.84, 1.35, 3.89, 5.15, "What I use and cite", [
    "Shimizu: origin of the offset; motivation for threshold release; attack after a hit (Theorem S1); Alg. 1 as the design of my additive-HE baseline.",
    "PRISM: closest domain + scheme; OpenFHE DKG pattern; Table 7 decryption cost (qualitative); reporting lessons (n, t, log2 q, DKG time, seed).",
    "Not cited: “3 GB”; Alg. S1 as “≤ 2ℓ for any τ”; Fig. 4 as an upper bound; “1024 cores” as measured; PRISM as “single-key”.",
  ], GREEN, { bs: 12.5, gap: 8 });
  src(s, SH + " §7; " + PR + " §7; research plan notes §4, §7 (2026-11-12, 2026-11-27, 2026-12-01)");
}

// 12. Lessons and questions
{
  const s = slide("Three lessons and questions for discussion", "Closing", { qa: true });
  bcard(s, 0.6, 1.35, 6.0, 5.15, "Three lessons", [
    "1  The core algebra is from 2015. My contribution has to be in security: the composition, its proof, and measured leakage — not the formula (planned for Stage 2; each building block is cited).",
    "2  Both papers protect the input well but leave the output side weak: Shimizu hides scores with heuristic dummies; PRISM gives plaintext and relies on governance. This output side is where I focus.",
    "3  Report everything and compare fairly: both papers miss parameters, use uneven baselines, or contain numbers that do not add up. I will report n, t, log2 q, security level and equal hardware.",
  ], BLUE, { bs: 15, gap: 14 });
  bcard(s, 6.83, 1.35, 5.9, 5.15, "Questions for discussion", [
    "Q1  Stage 1 cites Shimizu for the offset and is weaker against the key holder. Is it acceptable as a system / cost study with the rare-variant regime as the measured part?",
    "Q2  Should my additive-HE baseline follow Shimizu’s design (querier holds the key), even though it changes who is trusted?",
    "Q3  For Stage 2, how formal should the security argument be: a simulation sketch, or a full proof?",
  ], PURPLE, { bs: 15, gap: 14 });
}

// 13. References
{
  const s = slide("References (DOIs checked against Crossref)", "Appendix");
  txt(s, bl([
    "K. Shimizu, K. Nuida, H. Arai, S. Mitsunari, N. Attrapadung, M. Hamada, K. Tsuda, T. Hirokawa, J. Sakuma, G. Hanaoka, K. Asai. “Privacy-preserving search for chemical compound databases.” BMC Bioinformatics 16 (Suppl. 18): S6, 2015. doi:10.1186/1471-2105-16-S18-S6. CC BY 4.0.",
    "G. Akkaya, N. Erdoğmuş, M. Akgün. “PRISM: privacy-preserving rare disease analysis using fully homomorphic encryption.” Bioinformatics 41(10): btaf468, 2025. doi:10.1093/bioinformatics/btaf468. CC BY 4.0. Code: github.com/mdppml/PRISM.",
    "Already-published building blocks named on the slides: Essex, IEEE TIFS 14(10), 2019 (doi:10.1109/TIFS.2019.2903651); Brainlab AG, US Patent 11,750,364 B2, 2023; Salem et al., PoPETs 2019(1) (doi:10.2478/popets-2019-0004); Pratapa & Essex, JISA 85, 2024 (doi:10.1016/j.jisa.2024.103861); EdalatNejad et al., PoPETs 2023 (doi:10.56553/popets-2023-0091); Blindenbach et al. (SQUiD), Genome Biology 25, 2024 (doi:10.1186/s13059-024-03447-9).",
    "Stage 2 building blocks: Mouchet et al., PoPETs 2021(4) (doi:10.2478/popets-2021-0071); Raisaro et al., JAMIA 24(4), 2017 (doi:10.1093/jamia/ocw167); Woods et al., JMIR Bioinformatics and Biotechnology 4, 2023 (doi:10.2196/44700).",
    "Named in the PRISM part: Cheon et al., ACM CCS 2024 (doi:10.1145/3658644.3690341); Checri et al., CRYPTO 2024 (doi:10.1007/978-3-031-68382-4_1); Akgün, Ünal, Ergüner, Pfeifer, Kohlbacher, “Identifying disease-causing mutations with privacy protection”, Bioinformatics 36(21): 5205–5213 (online 2020, issue 2021) (doi:10.1093/bioinformatics/btaa641) — the 2PC baseline.",
  ], 13, 10), { x: 0.6, y: 1.35, w: 12.13, h: 5.2 });
  src(s, SH + " §1; " + PR + " §1, §5; research plan notes §4 #1, #9, #10 and §7 (2026-11-27); Akgün et al.: Crossref record checked 2 Dec 2026");
}

(async () => {
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  await scrubEmbeddedMetadata(OUT, "avip");
  console.log("ok", OUT);
})();
