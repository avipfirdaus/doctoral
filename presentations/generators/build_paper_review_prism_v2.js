// Builds presentations/paper_review/Paper_Review_PRISM_v3_2026-12-04.pptx
// v3 (2026-12-04): review fixes (noise flooding sized for Q = B(N+1+k); download time; de novo data size; exact numbers without "≈";
//   Shimizu releases a count via heuristic dummies; review section numbers; Akgün dates; Z_i formula; labels Stage 1 / RENCANA;
//   figures v2; title and footer without version number).
// Paper review deck, version 2: PRISM only (Akkaya, Erdoğmuş & Akgün 2025), in simple Indonesian, plus the comparison with my research
// and the two figures. Shimizu 2015 appears only briefly (figure, "not claimed" list, references).
// Brief: research_management/task_specs/PRV4_paper_review_PRISM_only_v2.md
// Based on the plain-language v1 deck generator of 2026-12-02 (that deck and the formal deck are not touched).
// Content source (only): literature/notes/paper_review_PRISM_Akkaya2025_v2_2026-12-01.md, the plain-language explanation notes
//   in presentations/notes/ (2026-12-02), and the research plan (CLAUDE.md §3-§4, §7).
// Embeds figures/PhD_Research_Positioning_Shimizu_PRISM_v2_2026-12-04.png and figures/Two_Layer_Security_Architecture_v2_2026-12-04.png
// (aspect ratio kept). Numbers read from a figure carry "≈"; unbuilt parts of the research carry "RENCANA".
// Setup once:  cd presentations/generators && npm install
// Run:         node presentations/generators/build_paper_review_prism_v2.js
// For a new version, bump _vN_<date> in OUT (CLAUDE.md §5D) instead of overwriting.
const path = require("path");
const os = require("os");
const fs = require("fs");
process.env.NODE_PATH = [path.join(__dirname, "node_modules"), process.env.NODE_PATH || ""].filter(Boolean).join(path.delimiter);
require("module").Module._initPaths();
const pptxgen = require("pptxgenjs");

const ROOT = path.join(__dirname, "..", "..");
const OUT = process.env.DECK_OUT || path.join(ROOT, "presentations", "paper_review", "Paper_Review_PRISM_v3_2026-12-04.pptx");
const FIG_POS = path.join(ROOT, "figures", "PhD_Research_Positioning_Shimizu_PRISM_v2_2026-12-04.png");
const FIG_ARCH = path.join(ROOT, "figures", "Two_Layer_Security_Architecture_v2_2026-12-04.png");
for (const f of [FIG_POS, FIG_ARCH]) if (!fs.existsSync(f)) { console.error("Figure not found: " + f); process.exit(1); }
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
pres.title = "Paper review PRISM 2025";
pres.author = "avip";
pres.company = "";
pres.subject = "Paper review";

const BLUE = "0C447C", GRAY = "6B7280", INK = "1A2238", PALE = "F4F6FA", LINE = "D5DAE3";
const GREEN = "4F7F2A", AMBER = "B7791F", RED = "B3261E", PURPLE = "3C3489", TEAL = "0F766E";

pres.defineSlideMaster({ title: "TITLE", background: { color: BLUE } });
pres.defineSlideMaster({ title: "CONTENT", background: { color: "FFFFFF" },
  objects: [
    { line: { x: 0.6, y: 7.0, w: 12.13, h: 0, line: { color: LINE, width: 0.75 } } },
    { text: { text: "Paper review PRISM 2025  |  “≈” = dibaca dari grafik  ·  RENCANA = belum dikerjakan", options: { x: 0.6, y: 7.05, w: 11, h: 0.3, fontSize: 10, color: GRAY, fontFace: "Calibri", margin: 0, isTextBox: true } } },
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.3, w: 10.0, h: 0.9, fontFace: "Cambria", fontSize: 24, bold: true, color: BLUE, valign: "middle", align: "left", margin: 0 }, text: "" } },
  ],
  slideNumber: { x: 12.2, y: 7.05, w: 0.53, h: 0.3, fontSize: 10, color: GRAY, fontFace: "Calibri", align: "right" } });

// Speaker notes in plain Indonesian: u = sentences to say, r = "Sebenarnya lebih rumit", t = likely question + short answer.
let slideNo = 0;
function addNotes(s, title, n) {
  slideNo++;
  let body = "Slide " + slideNo + " — " + title + "\n\nUcapkan (pelan, satu kalimat satu napas):\n" + n.u.map((x) => "- " + x).join("\n");
  if (n.r) body += "\n\nSebenarnya lebih rumit: " + n.r;
  if (n.t) body += "\n\nKalau Sensei bertanya: " + n.t;
  s.addNotes(body);
}
const seen = new Set();
function sec(x) { if (!seen.has(x)) { seen.add(x); pres.addSection({ title: x }); } }
function slide(title, section, n) {
  sec(section);
  const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: section });
  s.addText(title, { placeholder: "title" });
  addNotes(s, title, n);
  return s;
}
function txt(s, text, o) { s.addText(text, Object.assign({ fontFace: "Calibri", fontSize: 14, color: INK, margin: 0, valign: "top", isTextBox: true }, o)); }
function card(s, x, y, w, h, head, body, col, o = {}) {
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color: o.fill || PALE }, line: { color: col, width: 1 } });
  s.addShape(pres.shapes.RECTANGLE, { x, y, w: 0.08, h, fill: { color: col }, line: { color: col, width: 0 } });
  txt(s, head, { x: x + 0.25, y: y + 0.1, w: w - 0.4, h: 0.4, fontSize: o.hs || 15, bold: true, color: col });
  txt(s, body, { x: x + 0.25, y: y + 0.52, w: w - 0.4, h: h - 0.6, fontSize: o.bs || 14 });
}
function bl(items, size = 14, gap = 6) {
  return items.map((t, i) => ({ text: t, options: { bullet: { indent: 14 }, paraSpaceAfter: gap, fontSize: size, breakLine: i < items.length - 1 } }));
}
function bcard(s, x, y, w, h, head, items, col, o = {}) {
  s.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color: o.fill || PALE }, line: { color: col, width: 1 } });
  s.addShape(pres.shapes.RECTANGLE, { x, y, w: 0.08, h, fill: { color: col }, line: { color: col, width: 0 } });
  txt(s, head, { x: x + 0.25, y: y + 0.1, w: w - 0.4, h: 0.4, fontSize: o.hs || 15, bold: true, color: col });
  txt(s, bl(items, o.bs || 14, o.gap || 6), { x: x + 0.25, y: y + 0.52, w: w - 0.4, h: h - 0.6 });
}
const TAGCOL = { "DARI PAPER": BLUE, "ANALISIS SAYA": PURPLE, "≈ DARI GRAFIK": AMBER, "DIHITUNG ULANG": GREEN, "RENCANA": GRAY, "ANALOGI": TEAL };
function tags(s, labels, y = 0.5) {
  let x = 12.73;
  labels.slice().reverse().forEach((l) => {
    const w = 0.24 + 0.09 * l.length;
    x -= w;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h: 0.32, rectRadius: 0.06, fill: { color: TAGCOL[l] || GRAY }, line: { color: TAGCOL[l] || GRAY, width: 0 } });
    txt(s, l, { x, y, w, h: 0.32, fontSize: 10, bold: true, color: "FFFFFF", align: "center", valign: "middle" });
    x -= 0.08;
  });
}
function src(s, text, y = 6.62) { txt(s, "Sumber: " + text, { x: 0.6, y, w: 12.13, h: 0.34, fontSize: 9.5, color: GRAY, valign: "bottom" }); }
const TH = (t, o = {}) => ({ text: t, options: Object.assign({ bold: true, color: "FFFFFF", fill: { color: BLUE }, fontSize: 12.5, align: "center", valign: "middle" }, o) });
const TD = (t, o = {}) => ({ text: t, options: Object.assign({ fontSize: 12.5, color: INK, align: "left", valign: "middle" }, o) });
function table(s, rows, o) { s.addTable(rows, Object.assign({ border: { type: "solid", color: LINE, pt: 0.75 }, fontFace: "Calibri", margin: [2, 5, 2, 5] }, o)); }
function box(s, x, y, w, h, head, body, col, o = {}) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: o.fill || "FFFFFF" }, line: { color: col, width: 1.5 } });
  txt(s, head, { x: x + 0.12, y: y + 0.07, w: w - 0.24, h: 0.36, fontSize: o.hs || 14, bold: true, color: col, align: "center" });
  if (body) txt(s, body, { x: x + 0.12, y: y + 0.46, w: w - 0.24, h: h - 0.52, fontSize: o.bs || 12.5, align: o.align || "left" });
}
function harrow(s, x, y, w, label, col = GRAY, o = {}) {
  s.addShape(pres.shapes.LINE, { x, y, w, h: 0, line: { color: col, width: 1.75, endArrowType: "triangle" }, flipH: !!o.left });
  if (label) txt(s, label, { x: x - 0.15, y: y - (o.below ? -0.05 : 0.5), w: w + 0.3, h: 0.46, fontSize: o.ls || 11, color: col, align: "center", valign: o.below ? "top" : "bottom" });
}
function varrow(s, x, y, h, col = GRAY) { s.addShape(pres.shapes.LINE, { x, y, w: 0, h, line: { color: col, width: 1.75, endArrowType: "triangle" } }); }
// Row of bit cells, e.g. bits(s, x, y, "q", [1,0,1,1,0], hi) — hi marks positions highlighted (shared 1s).
function bits(s, x, y, label, arr, hi = [], col = BLUE) {
  txt(s, label, { x, y, w: 0.8, h: 0.45, fontSize: 16, bold: true, color: col, valign: "middle" });
  arr.forEach((b, k) => {
    const on = hi.includes(k);
    s.addShape(pres.shapes.RECTANGLE, { x: x + 0.85 + k * 0.5, y, w: 0.45, h: 0.45, fill: { color: on ? "FCE7C8" : "FFFFFF" }, line: { color: on ? AMBER : LINE, width: on ? 1.5 : 1 } });
    txt(s, String(b), { x: x + 0.85 + k * 0.5, y, w: 0.45, h: 0.45, fontSize: 16, bold: true, color: INK, align: "center", valign: "middle" });
  });
}
const chartBase = (title) => ({
  showValue: false, dataLabelFontSize: 10, dataLabelColor: INK, showLegend: true, legendPos: "b", legendFontSize: 11, legendFontFace: "Calibri",
  catAxisLabelFontSize: 11, valAxisLabelFontSize: 10.5, valGridLine: { color: "E5E7EB", size: 0.5 }, catGridLine: { style: "none" },
  showTitle: true, title, titleFontSize: 13, titleColor: INK, catAxisLabelColor: INK, valAxisLabelColor: GRAY,
});
// Full figure slide: keeps the PNG aspect ratio (4000 × 2250 = 16:9) and fits it under the title.
function figure(s, file) {
  const h = 5.72, w = h * 16 / 9, x = (13.333 - w) / 2;
  s.addShape(pres.shapes.RECTANGLE, { x: x - 0.03, y: 1.17, w: w + 0.06, h: h + 0.06, fill: { color: "FFFFFF" }, line: { color: LINE, width: 0.75 } });
  s.addImage({ path: file, x, y: 1.2, w, h });
}

const SH = "review Shimizu v2 (literature/notes/paper_review_Shimizu2015_v2_2026-12-01.md)";
const PR = "review PRISM v2 (literature/notes/paper_review_PRISM_Akkaya2025_v2_2026-12-01.md)";
const BB = "catatan penjelasan v2 (presentations/notes, 2026-12-04)";
const PLAN = "catatan rencana riset §3, §7 (2026-11-12, 2026-11-27, 2026-12-01)";
const MYGOAL = "mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit";

// 1. Judul
{
  sec("Pembuka");
  const s = pres.addSlide({ masterName: "TITLE", sectionTitle: "Pembuka" });
  txt(s, "Paper review: PRISM (2025)", { x: 0.9, y: 1.4, w: 11.6, h: 1.0, fontFace: "Cambria", fontSize: 40, bold: true, color: "FFFFFF" });
  txt(s, "Akkaya, Erdoğmuş & Akgün 2025, “PRISM: privacy-preserving rare disease analysis using fully homomorphic encryption” (Bioinformatics)\nApa isinya, apa temuan saya, dan apa artinya untuk riset saya:\n" + MYGOAL + ", dengan data tetap terenkripsi", { x: 0.9, y: 2.55, w: 11.6, h: 1.7, fontSize: 19, color: "CADCFC" });
  s.addShape(pres.shapes.LINE, { x: 0.9, y: 4.45, w: 2.0, h: 0, line: { color: "CADCFC", width: 1.5 } });
  txt(s, "Vipkas Al Hadid Firdaus\nGraduate School of Environmental, Life, Natural Science and Technology, Okayama University\n4 Desember 2026", { x: 0.9, y: 4.7, w: 11, h: 1.3, fontSize: 15, color: "FFFFFF" });
  addNotes(s, "Judul", { u: [
    "Selamat siang, Sensei.",
    "Hari ini saya membahas satu paper: PRISM, dari Akkaya, Erdoğmuş, dan Akgün, 2025.",
    "Saya membacanya secara penuh dan menjelaskannya langkah demi langkah.",
    "Saya akan menyampaikan tiga hal: isinya, temuan saya, dan artinya untuk riset saya.",
    "Riset saya: " + MYGOAL + ", dengan data tetap terenkripsi.",
  ] });
}

// 2. Gambaran satu menit
{
  const s = slide("Gambaran satu menit", "Pembuka", { u: [
    "PRISM adalah paper yang paling dekat dengan riset saya.",
    "PRISM tentang penyakit langka. Riset saya juga tentang penyakit langka.",
    "PRISM menyaring varian gen penyebab penyakit, di trio keluarga atau di kohort pasien sakit dan tidak sakit.",
    "Saya " + MYGOAL + ".",
    "Jadi bedanya: PRISM menyaring varian, saya mencari pasien.",
    "Alat kami sama: BFV di OpenFHE, dengan kunci yang dibagi ke beberapa institusi. Jadi alat itu bukan kebaruan saya.",
    "Celah yang tersisa ada di keamanan sisi jawaban: apa yang bocor bila orang bertanya berulang-ulang.",
  ], r: "kata “celah” di sini artinya belum saya temukan di literatur yang saya baca. Pencarian kasus sama menemukan PatDiscover 2025 dan Jagadeesh dkk. 2019; keduanya mencocokkan atribut klinis atau fenotipe, bukan varian langka, dan keduanya saya kutip." });
  tags(s, ["DARI PAPER", "ANALISIS SAYA"]);
  card(s, 0.6, 1.35, 3.95, 3.2, "PRISM 2025",
    "Penyakit langka.\nMenyaring varian di trio keluarga atau kohort sakit / tidak sakit.\nBFV di OpenFHE, kunci dibagi ke panitia.", TEAL);
  card(s, 4.69, 1.35, 3.95, 3.2, "Riset saya",
    "Juga penyakit langka.\nSaya mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit.", PURPLE);
  card(s, 8.78, 1.35, 3.95, 3.2, "Sama dan beda",
    "Sama: domain (penyakit langka) dan alat (BFV, OpenFHE, kunci dibagi).\nBeda: PRISM menyaring varian; saya mencari pasien.", BLUE);
  card(s, 0.6, 4.75, 12.13, 0.95, "Celah yang tersisa (sejauh yang saya tahu)",
    "Keamanan sisi jawaban: apa yang bocor bila orang bertanya berulang-ulang, walaupun jawabannya hanya ya / tidak.", RED, { bs: 14 });
  txt(s, [
    { text: "Cara membaca deck ini:  ", options: { bold: true } },
    { text: "“≈” = angka dibaca dari grafik paper (kira-kira)  ·  RENCANA = bagian riset saya yang belum dikerjakan  ·  kotak hijau-tosca = analogi" },
  ], { x: 0.6, y: 5.85, w: 12.13, h: 0.5, fontSize: 12.5, color: GRAY });
  src(s, PR + " §0; " + BB);
}

// =====================================================================================================
// 3. Kotak terkunci (HE)
{
  const s = slide("Kotak terkunci yang bisa dihitung: enkripsi homomorfik", "PRISM 2025", { u: [
    "Sebelum masuk ke PRISM, satu konsep dasar.",
    "Enkripsi homomorfik, atau HE, itu seperti kotak terkunci ajaib.",
    "Orang lain bisa mengolah isinya tanpa membuka kotak.",
    "Kotak 2 ditambah kotak 3 menjadi kotak 5.",
    "Gembok BFV yang dipakai PRISM juga bisa mengali: kotak 2 kali kotak 3 menjadi kotak 6.",
    "Plaintext adalah isi asli, misalnya angka 5. Ciphertext adalah kotak terkunci berisi 5; dari luar tampak seperti angka acak.",
    "Jadi cloud bisa menyaring varian tanpa pernah melihat genotipe siapa pun.",
  ], r: "ada jenis HE yang hanya bisa menjumlah (HE aditif); BFV bisa menjumlah dan mengali, tetapi setiap operasi menambah derau, jadi jumlah perkalian berurutan (depth) terbatas." });
  tags(s, ["ANALOGI"]);
  const lockBox = (x, y, v, col) => {
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: 1.25, h: 0.9, rectRadius: 0.08, fill: { color: "E9F5F3" }, line: { color: col, width: 2 } });
    txt(s, "🔒 " + v, { x, y, w: 1.25, h: 0.9, fontSize: 20, bold: true, color: INK, align: "center", valign: "middle" });
  };
  lockBox(0.8, 1.6, "2", TEAL); txt(s, "⊕", { x: 2.1, y: 1.7, w: 0.5, h: 0.7, fontSize: 26, bold: true, align: "center" });
  lockBox(2.6, 1.6, "3", TEAL); txt(s, "=", { x: 3.9, y: 1.7, w: 0.5, h: 0.7, fontSize: 26, bold: true, align: "center" });
  lockBox(4.4, 1.6, "5", GREEN);
  lockBox(0.8, 2.85, "2", TEAL); txt(s, "×", { x: 2.1, y: 2.95, w: 0.5, h: 0.7, fontSize: 26, bold: true, align: "center" });
  lockBox(2.6, 2.85, "3", TEAL); txt(s, "=", { x: 3.9, y: 2.95, w: 0.5, h: 0.7, fontSize: 26, bold: true, align: "center" });
  lockBox(4.4, 2.85, "6", GREEN);
  txt(s, "BFV bisa ⊕ dan × di dalam kotak", { x: 0.7, y: 4.0, w: 5.2, h: 0.5, fontSize: 16, bold: true, color: GREEN });
  card(s, 0.6, 4.65, 5.5, 1.85, "Plaintext dan ciphertext",
    "Plaintext = isi asli, misalnya angka 5.\nCiphertext = kotak terkunci berisi 5. Dari luar tampak seperti angka acak.", TEAL, { fill: "E9F5F3", bs: 14 });
  bcard(s, 6.4, 1.35, 6.33, 5.15, "Kenapa ini penting untuk PRISM", [
    "Rumah sakit mengunci genotipe, lalu mengunggahnya ke cloud.",
    "Cloud menyaring varian di dalam kotak, tanpa melihat isinya.",
    "Hanya panitia pemegang potongan kunci yang bisa membuka hasilnya, bersama-sama.",
    "Yang perlu diperhatikan: apa yang terjadi setelah hasilnya dibuka (dibahas di slide “siapa melihat apa”).",
  ], BLUE, { bs: 15, gap: 10 });
  src(s, PR + " §2–§4; " + BB);
}

// =====================================================================================================
// 14. PRISM: cerita masalah
{
  const s = slide("PRISM 2025: mencari salah ketik di buku resep keluarga", "PRISM 2025", { u: [
    "PRISM tentang penyakit langka, sama dengan riset saya.",
    "Pasien penyakit langka sedikit dan tersebar. Aturan privasi seperti GDPR membatasi pengumpulan genom mentah.",
    "MPC artinya beberapa pihak menghitung bersama tanpa saling membuka data. Menurut paper, MPC sering butuh banyak komunikasi, jadi PRISM memilih satu cloud yang menghitung banyak.",
    "Bayangkan sebuah keluarga punya buku resep, yaitu DNA, dengan jutaan halaman.",
    "Kita mencari halaman yang salah ketik dengan pola tertentu. Itu disebut varian.",
    "Genotipe ditulis dua digit: 00 artinya tidak ada atau hilang, 01 satu salinan, 10 dua salinan.",
    "Resesif: anak yang sakit punya dua salinan, ayah dan ibu masing-masing satu.",
    "Dominan: satu salinan sudah cukup untuk sakit.",
    "De novo: varian baru, ada di semua yang sakit dan tidak ada di yang tidak sakit.",
    "PRISM tidak hanya untuk keluarga. PRISM juga untuk kohort pasien sakit dan tidak sakit.",
  ], r: "“hilang” (./.) dianggap sama dengan referensi (00); setiap digit dikunci sebagai kotak terpisah, satu laci per varian." });
  tags(s, ["ANALOGI", "DARI PAPER"]);
  card(s, 0.6, 1.35, 6.0, 2.1, "Masalahnya",
    "Penyakit langka: pasien sedikit dan tersebar. Aturan privasi (GDPR) membatasi pengumpulan genom mentah.\nMPC (beberapa pihak menghitung bersama tanpa saling membuka data) sering butuh banyak bicara di jaringan.\nPRISM memindahkan beban ke “banyak menghitung di satu cloud”.", TEAL, { bs: 13 });
  card(s, 0.6, 3.6, 6.0, 2.9, "Analogi",
    "Keluarga punya buku resep (DNA) dengan jutaan halaman.\nKita mencari halaman yang salah ketik dengan pola tertentu.\nMisalnya: salah ketik ada di anak yang sakit, bukan di orang tuanya.", TEAL, { fill: "E9F5F3", bs: 14 });
  const c = (t, o = {}) => TD(t, Object.assign({ align: "center" }, o));
  table(s, [
    [TH("Genotipe (VCF)"), TH("Kode"), TH("Arti")],
    [c("./.  atau  0/0"), c("00", { bold: true }), c("tidak ada / hilang")],
    [c("x/0"), c("01", { bold: true }), c("satu salinan")],
    [c("x/x"), c("10", { bold: true }), c("dua salinan")],
  ], { x: 6.83, y: 1.4, w: 5.9, colW: [1.9, 1.1, 2.9], rowH: 0.4 });
  bcard(s, 6.83, 3.25, 5.9, 3.25, "Tiga pola pewarisan", [
    "Resesif: anak sakit = 10; ayah = 01, ibu = 01 (tidak sakit).",
    "Dominan: satu salinan (01) sudah cukup untuk sakit.",
    "De novo: varian baru; ada di semua yang sakit, tidak ada di yang tidak sakit.",
    "Bisa untuk trio keluarga ATAU kohort sakit / tidak sakit (affected / unaffected).",
  ], BLUE, { bs: 13.5, gap: 6 });
  src(s, BB + " B1–B2; " + PR + " §2–§3 (Table 1)");
}

// 15. PRISM: gembok BFV dan panitia kunci
{
  const s = slide("Gembok BFV dan panitia pemegang potongan kunci", "PRISM 2025", { u: [
    "BFV adalah kotak terkunci yang bisa menjumlah dan mengali. Kotak 2 kali kotak 3 menjadi kotak 6.",
    "Satu kotak punya ribuan laci. Di PRISM, satu kotak bisa berisi 25 ribu varian, dan satu operasi mengerjakan semua laci sekaligus.",
    "Depth adalah berapa kali perkalian harus dilakukan berurutan. a kali b, lalu kali c kali d, itu depth 2.",
    "DKG: panitia membuat satu gembok bersama. Kuncinya dipecah. Tidak ada yang memegang kunci utuh.",
    "Threshold t dari n: contoh 3 dari 5. Tiga rumah sakit setuju, kotak terbuka. Dua saja tidak bisa.",
    "N dari N: semua anggota harus ikut membuka.",
    "Honest-but-curious: patuh pada aturan, tetapi mengintip. Seperti petugas pos yang mengantar dengan benar, tetapi mencoba membaca amplop.",
  ], r: "BFV berbasis kisi (RLWE); setiap kotak membawa derau kecil yang bertambah tiap dihitung, dan derau yang terlalu besar merusak isi. “Membuka” bersama sebenarnya adalah dekripsi parsial: tiap anggota membuat potongan hasil dari potongan kuncinya, lalu potongan itu digabung." });
  tags(s, ["ANALOGI", "DARI PAPER"]);
  card(s, 0.6, 1.35, 3.95, 2.55, "BFV",
    "Kotak terkunci yang bisa ⊕ dan ×.\n🔒2 × 🔒3 = 🔒6\nSatu kotak = ribuan laci (SIMD); di kode PRISM: 25.000 varian per kotak.", BLUE, { bs: 14 });
  card(s, 4.69, 1.35, 3.95, 2.55, "Depth",
    "Jumlah perkalian berurutan.\n(a×b) × (c×d) = depth 2.\nDepth besar → gembok lebih berat dan lambat.", BLUE, { bs: 14 });
  card(s, 8.78, 1.35, 3.95, 2.55, "Honest-but-curious",
    "Patuh aturan, tetapi mengintip.\nSeperti petugas pos yang membaca amplop dari luar.\nLawannya: malicious (boleh curang).", BLUE, { bs: 14 });
  // committee diagram
  box(s, 0.6, 4.15, 3.6, 2.35, "Gembok bersama (pk)", "Satu gembok untuk semua.\nSiapa saja boleh mengunci.\nTidak ada “dealer” tepercaya.", PURPLE, { bs: 13.5, align: "center" });
  ["RS 1", "RS 2", "RS 3", "RS 4", "RS 5"].forEach((r, k) => {
    s.addShape(pres.shapes.OVAL, { x: 4.6 + k * 0.98, y: 4.35, w: 0.85, h: 0.85, fill: { color: k < 3 ? "E8E6F6" : "FFFFFF" }, line: { color: PURPLE, width: 1.5 } });
    txt(s, r + "\n🔑", { x: 4.6 + k * 0.98, y: 4.38, w: 0.85, h: 0.8, fontSize: 11, bold: true, align: "center", valign: "middle", color: PURPLE });
  });
  txt(s, "Contoh 3-of-5: tiga potongan kunci (ungu) cukup untuk membuka. Dua saja tidak bisa.", { x: 4.5, y: 5.35, w: 4.9, h: 0.7, fontSize: 12.5, color: INK });
  card(s, 9.6, 4.15, 3.13, 2.35, "Istilah",
    "DKG = panitia membuat 1 gembok bersama.\nt-of-n = cukup t dari n.\nN-of-N = semua harus ikut.", PURPLE, { bs: 12.5, hs: 14 });
  src(s, BB + " B2; " + PR + " §2–§4");
}

// 16. MUL-IN vs ADD-IN
{
  const s = slide("Dua cara menghitung: MUL-IN dan ADD-IN, dengan angka kecil", "PRISM 2025", { u: [
    "Untuk setiap orang dan setiap digit, cek: apakah datanya sama dengan kueri?",
    "Rumusnya 1 dikurangi (v − q) kuadrat. Hasilnya 1 bila sama, 0 bila beda.",
    "Contoh tiga orang: ayah, ibu, anak. Semua cocok: 1, 1, 1. Ibu tidak cocok: 1, 0, 1.",
    "MUL-IN mengalikan: 1 kali 1 kali 1 = 1, lolos. 1 kali 0 kali 1 = 0, gagal.",
    "Keluarannya jumlah varian yang lolos. Butuh depth 12. Hasilnya kecil, 10,5 MB.",
    "ADD-IN menjumlah lalu mengurangi: 1 + 1 + 1 − 3 = 0, lolos. 1 + 0 + 1 − 3 = −1, gagal.",
    "Lalu dikali angka acak, misalnya 37: −1 menjadi −37, 0 tetap 0. Lalu diacak urutannya.",
    "ADD-IN hanya depth 2, jadi jauh lebih cepat: hingga 17 kali dan hingga 22 kali. Tetapi hasilnya besar, 201 sampai 805 MB.",
  ], r: "ada dua digit per genotipe, jadi yang dikurangi seharusnya 2s, bukan s (s = jumlah sampel); paper menulis s, kodenya memakai 2s. De novo memakai rumus lain (Alg. 3–4)." });
  tags(s, ["DARI PAPER"]);
  card(s, 0.6, 1.35, 12.13, 1.15, "Cek per orang, per digit (resesif / dominan)",
    "1 − (v − q)²  =  1 bila sama, 0 bila beda.      Contoh: v = 1, q = 1 → 1.     v = 0, q = 1 → 0.", BLUE, { bs: 15 });
  table(s, [
    [TH(""), TH("Ayah"), TH("Ibu"), TH("Anak"), TH("MUL-IN: kalikan"), TH("ADD-IN: jumlah − 3")],
    [TD("Semua cocok", { bold: true }), TD("1", { align: "center" }), TD("1", { align: "center" }), TD("1", { align: "center" }), TD("1×1×1 = 1 → lolos", { align: "center", color: GREEN, bold: true }), TD("1+1+1−3 = 0 → lolos", { align: "center", color: GREEN, bold: true })],
    [TD("Ibu tidak cocok", { bold: true }), TD("1", { align: "center" }), TD("0", { align: "center", color: RED, bold: true }), TD("1", { align: "center" }), TD("1×0×1 = 0 → gagal", { align: "center", color: RED, bold: true }), TD("1+0+1−3 = −1 → × r (37) = −37 → gagal", { align: "center", color: RED, bold: true })],
  ], { x: 0.6, y: 2.7, w: 12.13, colW: [2.0, 1.0, 1.0, 1.0, 3.2, 3.93], rowH: [0.42, 0.5, 0.6] });
  card(s, 0.6, 4.4, 5.95, 2.1, "MUL-IN (banyak perkalian)",
    "Depth 12.\nKeluaran: JUMLAH varian yang lolos, misalnya “12”.\nHasil kecil: 10,5 MB.", GRAY, { bs: 14.5 });
  card(s, 6.78, 4.4, 5.95, 2.1, "ADD-IN (banyak penjumlahan)",
    "Depth 2 → hingga 17× (resesif / dominan) dan hingga 22× (de novo) lebih cepat.\nKeluaran: vektor teracak, 0 = lolos, acak = gagal.\nHasil besar: 201–805 MB.", TEAL, { bs: 14 });
  src(s, BB + " B4; " + PR + " §3.4 (Alg. 1–4), §5 (Table 5)");
}

// 17. PRISM: alur
{
  const s = slide("PRISM 2025: alurnya, langkah demi langkah", "PRISM 2025", { u: [
    "Satu: panitia kunci, tiga sampai lima institusi, membuat gembok bersama.",
    "Dua: rumah sakit mengunci genotipe dan mengunggahnya sekali ke satu cloud.",
    "Tiga: peneliti mengirim kueri terkunci, yaitu genotipe yang diharapkan per anggota keluarga. Kueri ini disetujui panitia dulu.",
    "Empat: cloud menyaring setiap varian di dalam kotak, tanpa berbicara dengan siapa pun.",
    "Lima: hasil dibuka bersama, dan peneliti menerima plaintext.",
    "Enam: daftar disaring dengan ClinVar untuk membuang temuan penyakit lain yang tidak dicari, lalu dirilis.",
    "Catatan saya: de novo tidak punya vektor kueri. Kuerinya hanya pembagian siapa yang sakit dan siapa yang tidak.",
    "Catatan kedua: langkah lima ditulis dua cara di paper. Ini mengubah siapa yang bisa menolak membuka.",
  ], r: "di §4 dan Gambar 2 urutannya cloud → panitia → peneliti; di §5.2 urutannya cloud → peneliti → panitia. Pada versi pertama, panitia bisa menolak sebelum apa pun sampai ke peneliti." });
  tags(s, ["DARI PAPER", "ANALISIS SAYA"]);
  box(s, 0.6, 1.4, 2.9, 1.8, "Rumah sakit", "② Kunci genotipe dengan gembok bersama; unggah sekali.", TEAL);
  box(s, 4.5, 1.4, 4.0, 1.8, "Satu cloud", "④ Saring setiap varian di dalam kotak. Tanpa bolak-balik selama menghitung.", AMBER);
  box(s, 9.5, 1.4, 3.23, 1.8, "Peneliti", "③ Kirim kueri terkunci; disetujui panitia dulu.", BLUE);
  harrow(s, 3.55, 2.3, 0.9, "data", TEAL, { ls: 12 });
  harrow(s, 8.55, 2.3, 0.9, "kueri", BLUE, { left: true, ls: 12 });
  box(s, 4.5, 3.75, 4.0, 1.55, "Panitia kunci (3–5 institusi)", "① Buat gembok bersama (DKG).\n⑤ Buka bersama (dekripsi parsial).", PURPLE);
  varrow(s, 6.5, 3.22, 0.5, AMBER);
  harrow(s, 8.55, 4.5, 0.9, "potongan", PURPLE, { ls: 12 });
  box(s, 9.5, 3.75, 3.23, 1.55, "Peneliti → PLAINTEXT", "⑥ Saring dengan ClinVar, lalu rilis.", RED);
  card(s, 0.6, 3.75, 3.6, 2.75, "Catatan saya 1",
    "De novo tidak punya vektor kueri. “Kuerinya” hanya pembagian: siapa sakit, siapa tidak.", PURPLE, { bs: 13.5 });
  card(s, 4.5, 5.5, 8.23, 1.0, "Catatan saya 2: dua alur dekripsi",
    "§4 / Gambar 2: cloud → panitia → peneliti.   §5.2: cloud → peneliti → panitia.", PURPLE, { bs: 13 });
  src(s, BB + " B3; " + PR + " §3.3 (paper §4, §5.2, Fig. 2)");
}

// 18. PRISM: siapa melihat apa
{
  const s = slide("PRISM 2025: siapa melihat apa", "PRISM 2025", { u: [
    "Cloud melihat kotak terkunci saja, dan diasumsikan honest-but-curious.",
    "Paling banyak t − 1 anggota panitia boleh bersekongkol.",
    "Peneliti menerima plaintext. Peneliti “dipercaya bertanggung jawab”.",
    "Pertahanan terhadap peneliti hanya tata kelola: kohort disetujui, review kueri, kueri satu varian atau satu gen dilarang, dan saringan ClinVar.",
    "Menebak apakah orang X ada di data, atau membership inference, dinyatakan di luar cakupan.",
    "Yang tidak dibahas: peneliti bersekongkol dengan cloud, cloud curang, kueri berulang, dan IND-CPA^D dengan noise flooding.",
    "IND-CPA^D: keamanan ketika penyerang juga melihat hasil dekripsi yang sah. Untuk BFV sudah ada serangan yang mengambil informasi kunci dari sisa derau.",
    "Noise flooding: tiap anggota menambahkan derau besar, seperti berbisik di ruangan sangat bising.",
  ], r: "besar derau noise flooding harus dihitung (lemma smudging). Di proyek saya, besar derau diturunkan untuk total Q = B(N+1+k) pemanggilan Enc2Share per klinisi, bukan menyalin satu angka tetap 2⁴⁰·σ; derau yang terlalu besar bisa merusak isi kotak. Serangan IND-CPA^D: Cheon dkk. 2024; Checri dkk. 2024." });
  tags(s, ["DARI PAPER", "ANALISIS SAYA"]);
  table(s, [
    [TH("Pihak"), TH("Genotipe"), TH("Kueri"), TH("Hasil saringan"), TH("Asumsi")],
    [TD("Rumah sakit", { bold: true }), TD("miliknya sendiri"), TD("tidak"), TD("tidak"), TD("tidak dirinci")],
    [TD("Cloud", { bold: true }), TD("terkunci"), TD("terkunci"), TD("terkunci (tahu urutan kocokan)"), TD("honest-but-curious")],
    [TD("Panitia", { bold: true }), TD("tidak"), TD("menyetujui"), TD("dekripsi parsial"), TD("≤ t − 1 bersekongkol")],
    [TD("Peneliti", { bold: true }), TD("tidak"), TD("ya"), TD("PLAINTEXT", { color: RED, bold: true }), TD("“dipercaya bertanggung jawab”")],
  ], { x: 0.6, y: 1.4, w: 12.13, colW: [1.9, 2.1, 1.8, 3.2, 3.13], rowH: 0.42 });
  bcard(s, 0.6, 3.75, 3.95, 2.75, "Tata kelola (aturan, bukan matematika)", [
    "Hanya kohort yang disetujui.",
    "Review kueri; kueri satu varian / satu gen dilarang.",
    "Saringan ClinVar sebelum rilis.",
  ], AMBER, { bs: 13, gap: 5 });
  bcard(s, 4.69, 3.75, 3.95, 2.75, "Tidak dibahas", [
    "Membership inference (di luar cakupan).",
    "Peneliti bersekongkol dengan cloud.",
    "Cloud curang; kueri berulang.",
    "IND-CPA^D dan noise flooding.",
  ], GRAY, { bs: 13, gap: 5 });
  card(s, 8.78, 3.75, 3.95, 2.75, "Dua istilah",
    "IND-CPA^D: aman walau penyerang melihat hasil dekripsi sah. BFV bisa bocor dari “remah” derau.\nNoise flooding: tambah derau besar, seperti berbisik di ruangan bising.", TEAL, { fill: "E9F5F3", bs: 12.5 });
  src(s, BB + " B5; " + PR + " §2.2–§2.3, §4");
}

// 19. PRISM: hasil
{
  const s = slide("PRISM 2025: hasilnya", "PRISM 2025", { u: [
    "Mesinnya Google Cloud, 360 vCPU, 708 GB RAM. Yang diukur hanya komputasi server.",
    "ADD-IN 15 detik, MUL-IN 254 detik, untuk 1,6 juta varian dan 128 sampel.",
    "Untuk de novo, dengan 6,4 juta varian dan 16 sampel: 1,5 detik lawan 33 detik.",
    "Ukuran hasil: MUL-IN 10,5 MB. ADD-IN 201, 403, 805 MB.",
    "Dekripsi bersama ADD-IN naik dari 508 ke 979 milidetik, dari 2 ke 8 anggota. MUL-IN hampir tetap, 214 sampai 224 milidetik.",
    "Data nyata: eksom dua trio, sekitar 1,8 menit. Gen penyebab TMCO1 ditemukan.",
    "“Langka” di paper ini berarti frekuensi kurang dari 5 persen.",
  ], r: "mesin memakai 256 jalur paralel OpenMP, AMD Genoa, BFV 128-bit; unggahan 805 MB sekali per institusi untuk 6,4 juta varian." });
  tags(s, ["DARI PAPER"]);
  table(s, [
    [TH("Yang diukur"), TH("MUL-IN"), TH("ADD-IN")],
    [TD("Resesif / dominan, 1,6 juta varian, 128 sampel"), TD("254 s", { align: "center" }), TD("15 s (hingga 17× lebih cepat)", { align: "center", bold: true, color: TEAL })],
    [TD("De novo, 6,4 juta varian, 16 sampel"), TD("33 s", { align: "center" }), TD("1,5 s (hingga 22×)", { align: "center", bold: true, color: TEAL })],
    [TD("Ukuran hasil (1,6 / 3,2 / 6,4 juta varian)"), TD("10,5 MB", { align: "center" }), TD("201 / 403 / 805 MB", { align: "center", bold: true, color: RED })],
    [TD("Waktu dekripsi (4 anggota, sama)"), TD("216–222 ms", { align: "center" }), TD("372 / 698 / 1.258 ms", { align: "center" })],
    [TD("Dekripsi bersama 2 → 4 → 8 anggota (3,2 juta)"), TD("214–224 ms (hampir tetap)", { align: "center" }), TD("508 → 698 → 979 ms", { align: "center" })],
  ], { x: 0.6, y: 1.4, w: 12.13, colW: [5.2, 3.0, 3.93], rowH: 0.45 });
  card(s, 0.6, 4.3, 5.95, 2.2, "Data nyata (Tabel 2)",
    "Eksom dua trio, penyakit cerebrofaciothoracic dysplasia.\nMUL-IN resesif: 1,831 dan 1,827 menit.\nVarian terungkap 12 dan 7; gen penyebab TMCO1 ditemukan.\n“Langka” = frekuensi < 5%.", GREEN, { bs: 13 });
  card(s, 6.78, 4.3, 5.95, 2.2, "Mesin",
    "Google Cloud, 360 vCPU AMD Genoa, 708 GB RAM, 256 jalur paralel OpenMP.\nBFV 128-bit.\nHanya komputasi server yang diukur.", GRAY, { bs: 13 });
  src(s, BB + " B6; " + PR + " §5 (Tables 2, 5, 7)");
}

// 20. PRISM vs 2PC
{
  const s = slide("PRISM vs 2PC: lomba yang tidak seimbang", "PRISM 2025", { u: [
    "2PC adalah dua server yang menghitung bersama dari potongan data acak. Contoh: 7 dipecah menjadi 10 dan −3.",
    "Angka di grafik ini saya baca sendiri dari gambar paper, jadi semuanya kira-kira.",
    "Sampai 128 sampel, ADD-IN lebih cepat. Pada 256 sampel, 2PC sudah lebih cepat.",
    "Pembandingnya timpang, menguntungkan PRISM.",
    "Seperti lomba masak: satu peserta punya 360 kompor di satu dapur. Peserta lain punya 88 kompor di dua dapur yang berjauhan dan harus saling menelepon.",
    "Angka “1024 core” tidak punya data. Saya anggap proyeksi.",
  ], r: "2PC di paper memakai dua server @ 44 vCPU lewat WAN (127 ms, 154 Mbps); tidak disebut apakah angkanya diukur ulang. Paper menulis 2PC unggul “beyond 256”; menurut gambar, “beyond 128” lebih tepat.",
     t: "“Apakah riset Anda lebih cepat dari PRISM?” Jawab: tidak saya bandingkan langsung; fungsi, data, dan mesinnya berbeda. Yang bisa saya kutip hanya biaya dekripsi bersama di Tabel 7, secara kualitatif." });
  tags(s, ["≈ DARI GRAFIK", "ANALISIS SAYA"]);
  const cats = ["16 sampel", "128 sampel", "256 sampel"];
  s.addChart(pres.charts.LINE, [
    { name: "ADD-IN, 1,6 juta varian", labels: cats, values: [0.035, 0.24, 0.50] },
    { name: "2PC, 1,6 juta varian", labels: cats, values: [0.19, 0.31, 0.37] },
    { name: "ADD-IN, 6,4 juta varian", labels: cats, values: [0.11, 0.88, 1.7] },
    { name: "2PC, 6,4 juta varian", labels: cats, values: [0.58, 1.1, 1.3] },
  ], Object.assign(chartBase("Waktu ≈ menit (dibaca dari Gambar 3; resesif / dominan)"), {
    x: 0.6, y: 1.35, w: 6.6, h: 4.5, chartColors: ["5FB3A9", "E0A458", TEAL, RED], lineSize: 2.5, lineDataSymbol: "circle", lineDataSymbolSize: 7,
    valAxisMinVal: 0, valAxisMaxVal: 2, valAxisMajorUnit: 0.5,
    showValAxisTitle: true, valAxisTitle: "≈ menit", valAxisTitleFontSize: 11, valAxisTitleColor: GRAY,
  }));
  txt(s, "Semua nilai ≈ (dibaca dari grafik). Jarak antar-kategori tidak berskala.", { x: 0.6, y: 5.9, w: 6.6, h: 0.5, fontSize: 11, italic: true, color: GRAY });
  table(s, [
    [TH("Sampel"), TH("Lebih cepat")],
    [TD("16", { align: "center" }), TD("ADD-IN", { align: "center", bold: true, color: TEAL })],
    [TD("128", { align: "center" }), TD("ADD-IN (beda tipis)", { align: "center", bold: true, color: TEAL })],
    [TD("256", { align: "center" }), TD("2PC", { align: "center", bold: true, color: RED })],
  ], { x: 7.45, y: 1.35, w: 5.28, colW: [1.4, 3.88], rowH: 0.38 });
  card(s, 7.45, 3.05, 5.28, 2.0, "Analogi: lomba masak",
    "PRISM: 360 kompor di satu dapur, tanpa telepon.\n2PC: 88 kompor (2 × 44) di dua dapur berjauhan, harus saling menelepon (WAN 127 ms).", TEAL, { fill: "E9F5F3", bs: 13 });
  card(s, 7.45, 5.2, 5.28, 1.3, "“1024 core, 4096 sampel dalam hitungan menit”",
    "Tanpa mesin, tabel, atau grafik. Cocok dengan proyeksi linear × 4. Saya anggap proyeksi.", GRAY, { bs: 12.5, hs: 13 });
  src(s, BB + " B7; " + PR + " §5 (tabel bacaan Fig. 3)");
}

// 21. PRISM: kelebihan & kelemahan
{
  const s = slide("PRISM 2025: kelebihan dan kelemahan", "PRISM 2025", { u: [
    "Kelebihannya: hasil eksak, satu cloud tanpa bolak-balik, kunci dibagi ke panitia, biaya dekripsi untuk 2, 4, 8 anggota dilaporkan, dan diuji pada pasien nyata. Kodenya terbuka.",
    "Keterbatasan yang diakui penulis: hasil ADD-IN besar, waktu unduh makin lama untuk data besar, 2PC lebih baik di atas 256 sampel, dan membership inference di luar cakupan.",
    "Kelemahan menurut saya: peneliti menerima plaintext. Privasi terhadap peneliti hanya tata kelola, tanpa batas kueri.",
    "Tidak ada definisi keamanan formal atau bukti. Paper hanya menyebut keamanan semantik BFV.",
    "Parameter tidak dilaporkan di paper, dan “langka” berarti kurang dari 5 persen, bukan kurang dari 1 persen.",
  ], r: "“keamanan semantik BFV” hanya menjaga kotak yang terkunci; ia tidak berkata apa-apa tentang apa yang dipelajari dari hasil yang sudah dibuka." });
  tags(s, ["DARI PAPER", "ANALISIS SAYA"]);
  bcard(s, 0.6, 1.35, 3.9, 5.15, "Kelebihan", [
    "Hasil eksak (bilangan bulat).",
    "Satu cloud, tanpa bolak-balik selama menghitung.",
    "Kunci dibagi; biaya dekripsi 2 / 4 / 8 anggota dilaporkan.",
    "Trade-off MUL-IN vs ADD-IN jelas.",
    "Pasien nyata, gen penyebab ditemukan; kode terbuka.",
  ], GREEN, { bs: 14, gap: 8 });
  bcard(s, 4.72, 1.35, 3.9, 5.15, "Diakui penulis", [
    "Hasil ADD-IN besar; waktu unduh makin lama untuk data besar.",
    "2PC berskala lebih baik di atas 256 sampel.",
    "Membership inference dan uniqueness attack di luar cakupan.",
    "Pola pewarisan rumit ditunda.",
  ], AMBER, { bs: 14, gap: 8 });
  bcard(s, 8.84, 1.35, 3.89, 5.15, "Kelemahan menurut saya", [
    "Peneliti menerima plaintext; hanya tata kelola, tanpa batas kueri.",
    "Tidak ada definisi keamanan formal atau bukti.",
    "Parameter (n, t, q, blok, derau) tidak di paper.",
    "Asal data uji waktu tidak dijelaskan.",
    "“Langka” = < 5%, bukan < 1%.",
  ], PURPLE, { bs: 14, gap: 8 });
  src(s, BB + " B8; " + PR + " §6–§7");
}

// 22. PRISM: temuan saya
{
  const s = slide("PRISM 2025: temuan saya saat mengecek detail", "PRISM 2025", { u: [
    "Satu: model kunci ditulis dua cara. Di satu bagian disebut single-key, di bagian lain t dari n. Kode publiknya N dari N. Saya menulisnya netral, dan tidak pernah menyebut PRISM single-key.",
    "Dua: saringan ClinVar butuh identitas varian, padahal ADD-IN diklaim tidak menautkan ke lokasi aslinya. Dua klaim ini bertabrakan.",
    "Tiga: ada dua alur dekripsi.",
    "Empat: “jauh lebih datar” hanya benar dalam selisih absolut. Dari 16 ke 256 sampel, kira-kira MUL-IN naik 12 sampai 14 kali, ADD-IN 16 sampai 19 kali.",
    "Lima: ada beberapa salah ketik kecil di algoritma dan tabel.",
  ], r: "pada temuan 2, MUL-IN hanya memberi jumlah, tetapi Tabel 2 menampilkan nama gen; jadi klaim “tidak menautkan lokasi” dan “disaring ClinVar” tidak bisa sama-sama berlaku penuh.",
     t: "“Apakah t-of-n PRISM benar-benar diimplementasikan?” Jawab: paper menyebut t-of-n; kode publik (commit f67470a) memakai kunci aditif N-of-N, jadi semua anggota harus ikut membuka. Saya menulisnya netral, tidak menyebut PRISM salah." });
  tags(s, ["ANALISIS SAYA", "≈ DARI GRAFIK"]);
  const f = (x, y, w, h, head, body) => card(s, x, y, w, h, head, body, PURPLE, { bs: 13, hs: 14 });
  f(0.6, 1.35, 3.95, 2.5, "1  Model kunci ditulis dua cara", "§2.1 “single-key”; §1 dan §5 t-of-n.\nKode publik (commit f67470a): N-of-N.\nSaya menulisnya netral.");
  f(4.69, 1.35, 3.95, 2.5, "2  Keluaran vs ClinVar", "Saringan ClinVar butuh identitas varian, padahal ADD-IN “tidak menautkan lokasi”. MUL-IN hanya jumlah, tetapi Tabel 2 ada nama gen.");
  f(8.78, 1.35, 3.95, 2.5, "3  Dua alur dekripsi", "§4 / Gambar 2: cloud → panitia → peneliti.\n§5.2: cloud → peneliti → panitia.");
  f(0.6, 4.0, 5.98, 2.5, "4  “Much flatter growth” (de novo)", "Dari 16 ke 256 sampel (≈ dari Gambar 4): MUL-IN naik ≈ 12–14×, ADD-IN ≈ 16–19×.\nGaris log–log hampir sejajar; ADD-IN hanya lebih datar dalam selisih absolut.");
  f(6.75, 4.0, 5.98, 2.5, "5  Salah ketik kecil", "Alg. 2 baris 9 seharusnya 2s.\nRentang “(−1, 1 − s)” keliru: benar −s…−1 (satu digit), −2s…−1 (dua digit).\nSimbol v di Tabel 3–4 tidak didefinisikan.");
  src(s, BB + " B9; " + PR + " §2–§7");
}

// =====================================================================================================
// 23. Riset saya dalam satu cerita
{
  const s = slide("Riset saya dalam satu cerita", "Riset saya", { u: [
    "Riset saya juga penyakit langka, sama dengan PRISM.",
    "Seorang klinisi punya pasien penyakit langka. Profilnya deretan 0 dan 1 sepanjang 4096 atau 8192, dan sangat jarang angka 1.",
    "Pertanyaannya: adakah pasien penyakit langka lain yang mirip secara genetik, yang berbagi varian langka, di rumah sakit mana pun?",
    "Kemiripan diukur dengan Jaccard: irisan dibagi gabungan. Contoh: 2 varian sama, 4 varian gabungan, jadi 0,5.",
    "Jaccard ≥ τ dihitung tanpa pembagian sebagai Z_i ≥ 0. Rumus ini sudah terbit, dari Shimizu 2015, jadi saya kutip.",
    "Yang ingin saya rilis hanya 1 bit.",
    "Mode A: 1 bit per kueri, ada yang mirip atau tidak. Mode B: 1 bit per kandidat, dan Mode B membuka indeks pasiennya.",
    "Guard 1: tidak ada vektor kosong. Guard 2: Z_i tidak boleh memutar, seperti odometer kembali ke nol.",
    "Stage 1, satu kunci: rumah sakit pemegang kunci membuka Z_i, jadi bisa tahu irisan, |q|, dan sebagian besar q. Itu kelemahan terbesar saya.",
    "Stage 2, tiga rumah sakit, masih RENCANA: Z_i tidak pernah dibuka. Z_i diubah menjadi potongan acak, lalu dibandingkan dengan MPC.",
    "Contoh potongan: 7 dipecah menjadi 100, −50, −43. Jumlahnya 7, tetapi tiap potongan tampak acak.",
  ], r: "Guard 2 untuk t = 1.032.193 mensyaratkan max(2aw, (b−a)w) ≤ (t−1)/2; untuk w = 500 aman bila a ≤ 516 dan b − a ≤ 1032. Enc2Share (Mouchet 2021) menghitung potongan modulo t di dalam dekripsi parsial, dengan noise flooding." ,
     t: "“Bagaimana Anda menyembunyikan Z_i dari pemegang kunci?” Jawab: di Stage 1 tidak bisa, dan saya tulis terang-terangan. Di Stage 2 (RENCANA) kunci dibagi ke tiga rumah sakit, Z_i menjadi potongan acak dengan noise flooding, lalu dibandingkan di MPC; tidak ada yang membuka Z_i." });
  tags(s, ["ANALISIS SAYA", "RENCANA"]);
  card(s, 0.6, 1.35, 12.13, 1.2, "Pertanyaan klinisi",
    "“Adakah pasien penyakit langka lain yang mirip secara genetik (berbagi varian langka) dengan pasien saya, di rumah sakit mana pun?”  — PRISM menyaring varian; saya mencari pasien.", PURPLE, { bs: 14.5 });
  bcard(s, 0.6, 2.7, 3.95, 3.8, "Rumus dan jawaban", [
    "q, x_i ∈ {0,1}^L, L = 4096 / 8192, sangat jarang.",
    "Jaccard = irisan ÷ gabungan (contoh 2/4 = 0,5). Dengan τ = a/b: Z_i = (a+b)·⟨q, x_i⟩ − a·(|q| + |x_i|); mirip bila Z_i ≥ 0, tanpa pembagian (rumus sudah terbit: Shimizu 2015).",
    "Mode A: 1 bit per kueri.",
    "Mode B: 1 bit per kandidat; membuka indeks i.",
    "Guard 1: |q|, |x_i| ≥ 1. Guard 2: Z_i tidak “memutar” seperti odometer.",
  ], BLUE, { bs: 12, gap: 4 });
  bcard(s, 4.69, 2.7, 3.95, 3.8, "Stage 1 (satu kunci)", [
    "Satu rumah sakit memegang kunci.",
    "Cloud menghitung ⟦Z_i⟧ di BFV, depth 1.",
    "Pemegang kunci MEMBUKA Z_i → tahu irisan c_i, |q|, dan sebagian besar q.",
    "Kelemahan terbesar; saya tulis terang-terangan.",
  ], RED, { bs: 13, gap: 5 });
  bcard(s, 8.78, 2.7, 3.95, 3.8, "Stage 2 (RENCANA)", [
    "Kunci dibagi ke 3 rumah sakit (3-of-3).",
    "Enc2Share: kotak → potongan acak; tiap rumah sakit menambah mask seragam atas seluruh R_t, plus noise flooding.",
    "Contoh potongan: 7 = 100 + (−50) + (−43).",
    "MPC dishonest-majority: aman walau 2 dari 3 bersekongkol.",
    "Yang keluar hanya bit.",
  ], GRAY, { bs: 13, gap: 5 });
  src(s, BB + "; " + PLAN);
}

// 25. PRISM vs riset saya
{
  const s = slide("PRISM vs riset saya: alat sama, masalah keamanan beda", "Riset saya", { u: [
    "Slide ini hanya PRISM lawan riset saya.",
    "Kami sama-sama penyakit langka, dan memakai kotak perkakas yang sama. Tetapi rumahnya beda, dan pencurinya beda.",
    "PRISM menyaring setiap lokus. Saya " + MYGOAL + ".",
    "Di PRISM, peneliti menganalisis keluarga atau kohortnya sendiri. Di riset saya, klinisi bertanya tentang pasien penyakit langka di rumah sakit lain.",
    "PRISM memberi plaintext. Saya hanya 1 bit.",
    "Di PRISM, peneliti tidak dimodelkan sebagai penyerang. Di riset saya, penyerang utamanya klinisi yang bertanya berulang, dan rumah sakit pemegang kunci di Stage 1.",
    "PRISM punya review kueri, tetapi tidak ada batas teknis jumlah kueri. Rencana saya: kebijakan kueri, noise flooding, dan MPC dishonest-majority. Setiap potongnya sudah terbit.",
    "Kalimat kunci: sama domain, yaitu penyakit langka, dan sama alat dengan PRISM. PRISM menyaring varian, saya mencari pasien. Masalah saya adalah " + MYGOAL + ", jadi ancaman utamanya kebocoran dari jawaban berulang. Kontribusi saya adalah model ancaman, bukti, dan evaluasi serangan–pertahanan, bukan primitif baru.",
    "Catatan jujur: Stage 1 saya lebih lemah dari PRISM terhadap pemegang kunci. Itu yang ditutup di Stage 2.",
  ], r: "τ_min hanya memblokir kecocokan dengan irisan ≤ 1; group testing (irisan ≥ 2) dan padding positif tetap lolos. Probe = kueri yang mengetuk satu varian; padding = menambah varian supaya lolos batas minimal; LD = varian berdekatan sering ikut bersama.",
     t: "“Apa bedanya dengan PRISM? Sama-sama BFV OpenFHE untuk penyakit langka.” Jawab: kami sama-sama penyakit langka; PRISM menyaring setiap lokus di keluarga atau kohort dengan uji “= 0”, saya mencari pasien yang mirip secara genetik di rumah sakit lain dengan ambang Jaccard dan uji tanda. Saya tidak mengklaim “pertama memakai BFV threshold untuk penyakit langka”." });
  tags(s, ["DARI PAPER", "ANALISIS SAYA", "RENCANA"], 0.98);
  const h = (t) => TH(t, { fontSize: 13 }), d = (t, o = {}) => TD(t, Object.assign({ fontSize: 12 }, o)), a = (t) => TD(t, { fontSize: 12.5, bold: true, color: BLUE });
  table(s, [
    [h("Aspek"), h("PRISM 2025"), h("Riset saya")],
    [a("Fungsi"), d("Penyakit langka: menyaring tiap lokus; uji “= 0”"), d("Penyakit langka juga: mencari pasien yang mirip secara genetik (berbagi varian langka); uji Z_i ≥ 0")],
    [a("Siapa bertanya data siapa"), d("Peneliti menganalisis trio keluarga atau kohort sakit / tidak sakit miliknya"), d("Klinisi bertanya ke basis data pasien penyakit langka rumah sakit lain")],
    [a("Keluaran"), d("Plaintext ke peneliti; hanya tata kelola"), d("1 bit; di Stage 2 tidak ada yang melihat skor (RENCANA)")],
    [a("Penyerang pada keluaran"), d("Peneliti tidak dimodelkan sebagai penyerang; cloud honest-but-curious, < t anggota bersekongkol"), d("Klinisi yang bertanya berulang (probe, padding, rekonstruksi LD) dan rumah sakit pemegang kunci (Stage 1)")],
    [a("Pertahanan"), d("Kohort disetujui, review kueri; tanpa batas teknis jumlah kueri"), d("RENCANA: w_min, τ_min, cek biner, |q| dihitung server, budget B, noise flooding, MPC dishonest-majority — tiap potong sudah terbit")],
    [a("Bukti"), d("Tidak ada"), d("RENCANA: fungsi ideal F_SPQ + sketsa bukti simulasi", { color: GRAY })],
  ], { x: 0.6, y: 1.4, w: 12.13, colW: [2.2, 4.6, 5.33], rowH: [0.36, 0.55, 0.55, 0.42, 0.68, 0.68, 0.42] });
  card(s, 0.6, 5.15, 7.25, 1.45, "Kalimat kunci",
    "Sama domain (penyakit langka) dan sama alat dengan PRISM; PRISM menyaring varian, saya mencari pasien. Masalah saya: " + MYGOAL + ", jadi ancaman utamanya kebocoran dari jawaban berulang. Kontribusi saya: model ancaman, bukti, dan evaluasi serangan–pertahanan, bukan primitif baru.", BLUE, { bs: 11, hs: 12.5 });
  card(s, 8.03, 5.15, 4.7, 1.45, "Catatan jujur",
    "Stage 1 (satu kunci) lebih lemah dari PRISM terhadap pemegang kunci; Stage 2 dimaksudkan menutupnya.\nPRISM juga mencakup kohort sakit / tidak sakit.", RED, { bs: 11, hs: 12.5 });
  src(s, PR + " §2–§4, §7.2; " + PLAN);
}

// 26. Peta posisi riset (PNG 1)
{
  const s = slide("Peta posisi riset: dari karya terdahulu ke kontribusi saya", "Riset saya", { u: [
    "Gambar ini dibaca dari atas ke bawah, tiga tingkat.",
    "Tingkat 1, abu-abu: karya terdahulu yang saya kutip, bukan saya klaim.",
    "Shimizu 2015: rumus Z_i, server menghitung |q|, keluaran berupa jumlah yang disamarkan dummy heuristik (user tetap membuka nilai TĪ asli), dua pihak HE aditif, dan analisis kebocoran untuk ambang tinggi.",
    "EdalatNejad 2023: cek biner acak di BFV tanpa bukti nol-pengetahuan, hitung ulang |q|, dan perbandingan biaya BFV dengan HE aditif.",
    "PRISM 2025: penyakit langka, BFV OpenFHE dengan kunci bersama, saringan per lokus di keluarga atau kohort, keluaran plaintext dengan tata kelola.",
    "Mouchet 2021: kunci bersama tanpa dealer, dan Enc2Share, yaitu dekripsi langsung menjadi potongan rahasia.",
    "Tingkat 2, kuning: dua celah yang tersisa, sejauh yang saya tahu.",
    "Lapis 1, keamanan protokol: siapa melihat apa di dalam sistem. Potongannya sudah ada; yang belum saya temukan adalah susunan multi rumah sakit yang menegakkan kebijakan kueri di MPC tanpa membuka Z_i atau |q|, sambil membatasi kebocoran dekripsi parsial.",
    "Lapis 2, keamanan sisi jawaban: apa yang dibuka oleh 1 bit. Bila ditanya berulang pada varian langka, 1 bit pun bocor. Batas kebijakan menaikkan biaya serangan, tetapi tidak menutup kebocoran, dan menimbulkan titik buta.",
    "Contoh titik buta, hitungan saya: dengan w_min = 8 dan τ = 1/4, pasien yang hanya punya 1 varian langka tidak pernah bisa cocok.",
    "Tingkat 3, biru: kontribusi saya. Semuanya RENCANA, belum dibangun, diukur, atau dibuktikan.",
    "Year 1 Short Paper: Stage 1 satu kunci, biaya dan pelajaran implementasi, dibandingkan dengan HE aditif Paillier, dengan batas yang jujur.",
    "Year 1 Main Journal: protokol tiga rumah sakit dengan fungsi ideal dan sketsa bukti, noise flooding, kebijakan kueri dan uji tanda di MPC, dan pengukuran kebocoran.",
    "Years 2–3: kebocoran pola akses LSH, DP-SVT di MPC, kebocoran lewat kerabat, kunci t-of-M, dan klien jahat penuh atau survei.",
  ], r: "kalimat celah ditulis “to our knowledge”: belum ditemukan di literatur yang saya tinjau. Pencarian kasus sama menemukan PatDiscover 2025 dan Jagadeesh dkk. 2019 (atribut klinis atau fenotipe, bukan varian langka); keduanya disebut di catatan kaki gambar dan saya kutip. Istilah di gambar: prior art = karya terdahulu; PLANNED = RENCANA; LSH = hash yang menaruh pasien mirip di keranjang yang sama; DP-SVT = teknik differential privacy yang menjawab banyak kueri ambang dengan derau acak; ZK-PoK = bukti tanpa membuka isi; SoK = survei sistematis. Contoh titik buta: |x_i| = 1, |q| ≥ 8 → Jaccard ≤ 1/8 < 1/4.",
     t: "“Kalau semua potong sudah terbit, apa yang baru?” Jawab: susunannya untuk masalah ini, buktinya, dan pengukuran kebocoran pada varian langka REAL; itu masih RENCANA dan belum saya klaim sebagai terbukti baru." });
  tags(s, ["RENCANA"], 0.42);
  figure(s, FIG_POS);
}

// 27. Arsitektur dua lapis (PNG 2)
{
  const s = slide("Arsitektur keamanan dua lapis (RENCANA)", "Riset saya", { u: [
    "Gambar ini dibaca dari kiri ke kanan. Semua isinya RENCANA untuk Year 1 Main Journal.",
    "Kiri: klinisi. Ia punya kueri q, mengunci q dengan gembok bersama, dan tidak mengirim |q|. Ambang τ = a/b terbuka. Klinisi bisa nakal dalam memilih isi q. Ia hanya menerima bit.",
    "Tengah: cloud tak tepercaya. Ia hanya melihat kotak terkunci.",
    "Cloud menghitung ⟦Z_i⟧ dengan depth 1. ⟦|x_i|⟧ dikirim lebih dulu oleh pemilik data. ⟦Z_i⟧ dihitung per rekam; ⟦|q|⟧ dan ⟦γ⟧ hanya sekali per kueri. ⟦|q|⟧ dihitung ulang oleh cloud dari ⟦q⟧. ⟦γ⟧ adalah cek biner bermask.",
    "Lapis 1, kotak biru: panitia tiga rumah sakit dengan kunci 3-of-3.",
    "Langkah satu: koin publik. Tiap rumah sakit menulis angka di amplop tertutup, lalu dibuka bersama setelah kueri datang. Jadi cloud tidak bisa mengatur angka acak cek biner.",
    "Langkah dua: Enc2Share. Kotak diubah langsung menjadi potongan acak, dengan mask dari tiap rumah sakit dan noise flooding.",
    "Langkah tiga: MPC tiga pihak, aman walau dua rumah sakit bersekongkol. MPC memeriksa cek biner, batas |q|, batas τ, budget B, lalu menguji tanda Z_i.",
    "Lapis 2, kotak hijau: gerbang keluaran di akhir MPC dan audit luring. Jawaban 1 bit yang terkendali. Mode A satu bit per kohort, Mode B satu bit per kandidat dan membuka indeks. Z_i dan |q| tidak pernah dibuka.",
    "Lapis 2 juga mengaudit kueri berulang: pengetahuan awal penyerang lawan titik buta utilitas, efek LD dan kerabat, dan budget B yang nanti bisa diganti DP-SVT.",
    "Garis hijau bawah: yang kembali ke klinisi hanya 1 bit, dalam batas budget.",
    "Kotak merah: baseline satu kunci. Satu rumah sakit membuka Z_i, jadi tahu irisan, |q|, dan sebagian besar q. Itu yang ditutup oleh panitia tiga rumah sakit.",
  ], r: "Q = B(N+1+k) adalah perkiraan jumlah dekripsi bersama yang harus dilindungi noise flooding: untuk tiap kueri ada N skor Z_i, satu |q|, dan k cek, dikali B kueri. n = 16384 dan depth penuh Stage 2 belum diverifikasi. Penyerang dalam model semi-honest dalam menjalankan protokol (klinisi tetap boleh memilih nilai q yang nakal; itu disaring kebijakan kueri): cloud, klinisi, sampai 2 rumah sakit, dan koalisi cloud + klinisi + 2 rumah sakit; kalau ketiga rumah sakit bersekongkol, mereka bisa membuka q, jadi itu di luar model.",
     t: "“Kenapa koin acak tidak dibuat cloud saja?” Jawab: kalau cloud yang memilih, cloud bisa bersekongkol dengan klinisi untuk lolos dari cek biner; karena itu koinnya dari panitia rumah sakit." });
  tags(s, ["RENCANA"], 0.42);
  figure(s, FIG_ARCH);
}

// Artinya untuk riset saya
{
  const s = slide("Artinya untuk riset saya", "Riset saya", { u: [
    "Kolom merah: yang tidak boleh saya klaim.",
    "BFV threshold di OpenFHE untuk penyakit langka, dan satu cloud tanpa interaksi: itu sudah dilakukan PRISM.",
    "“Lebih cepat dari PRISM”: fungsi, data, dan mesinnya berbeda.",
    "Juga rumus Z_i, rilis keputusan ambang, hitung ulang |q|, dan potongan Stage 2: semuanya sudah terbit.",
    "Kolom kuning: perbedaan jujur, dua arah.",
    "Domain saya sama dengan PRISM, yaitu penyakit langka. Tugas saya beda: " + MYGOAL + ", bukan menyaring varian.",
    "Penanya saya hanya mendapat bit. Tetapi Stage 1 saya lebih lemah dari PRISM terhadap pemegang kunci.",
    "Kolom hijau: yang saya pakai dan kutip dari PRISM, dan yang tidak saya kutip.",
  ], r: "keunggulan BFV seperti satu kotak per vektor dan kedua sisi terkunci di cloud sudah ada di EdalatNejad 2023 dan SQUiD 2024; jadi itu pembeda terhadap baseline, bukan kebaruan.",
     t: "“Apakah Anda lebih cepat dari PRISM?” Jawab: tidak saya bandingkan langsung; fungsi, data, dan mesinnya berbeda (PRISM 360 vCPU). Yang bisa saya kutip hanya biaya dekripsi bersama di Tabel 7, secara kualitatif." });
  tags(s, ["ANALISIS SAYA"]);
  bcard(s, 0.6, 1.35, 3.95, 5.15, "Tidak boleh saya klaim", [
    "BFV threshold di OpenFHE untuk penyakit langka; satu cloud tanpa interaksi (PRISM).",
    "“Lebih cepat dari PRISM”.",
    "Rumus Z_i tanpa pembagian (Shimizu 2015; Essex 2019).",
    "Rilis keputusan ambang, bukan skor (Shimizu; Salem 2019; Pratapa & Essex 2024).",
    "Hitung ulang |q|, tolak kueri non-biner (Shimizu; EdalatNejad 2023).",
    "Potongan Stage 2 (Mouchet 2021; Raisaro 2017; Woods 2023).",
  ], RED, { bs: 12, gap: 4 });
  bcard(s, 4.69, 1.35, 3.95, 5.15, "Beda yang jujur (dua arah)", [
    "Sama penyakit langka dengan PRISM, tugas beda: mencari pasien penyakit langka yang mirip secara genetik (berbagi varian langka) di banyak rumah sakit.",
    "Penanya hanya mendapat bit, bukan plaintext.",
    "TETAPI Stage 1 lebih lemah dari PRISM: pemegang kunci tahu c_i, |q|, sebagian besar q.",
    "Stage 2 dimaksudkan menutup celah itu (RENCANA).",
  ], AMBER, { bs: 12.5, gap: 6 });
  bcard(s, 8.78, 1.35, 3.95, 5.15, "Yang saya pakai dan kutip", [
    "PRISM sebagai karya terdekat (domain + skema).",
    "Pola DKG di OpenFHE.",
    "Biaya dekripsi bersama, Tabel 7 (kualitatif).",
    "Pelajaran pelaporan: laporkan n, t, log2 q, waktu DKG, seed.",
    "Tidak saya kutip: “1024 core” sebagai pengukuran; PRISM sebagai “single-key”.",
  ], GREEN, { bs: 12.5, gap: 6 });
  src(s, PR + " §7; " + PLAN);
}

// Pelajaran dan pertanyaan
{
  const s = slide("Tiga pelajaran dan tiga pertanyaan untuk Sensei", "Penutup", { u: [
    "Pelajaran satu: domain dan alat saya sudah ada di PRISM. Kontribusi saya harus di keamanan: susunan, bukti, dan kebocoran yang diukur. Itu masih target Stage 2, dan setiap potongnya saya kutip.",
    "Pelajaran dua: PRISM menjaga masukan dengan baik, tetapi lemah di sisi jawaban: peneliti menerima plaintext, dan hanya tata kelola yang menjaga. Di situ fokus saya.",
    "Pelajaran tiga: laporkan semua parameter, dan bandingkan secara adil. PRISM tidak melaporkan parameter di paper, dan pembanding 2PC-nya timpang.",
    "Pertanyaan satu: Stage 1 saya lebih lemah dari PRISM terhadap pemegang kunci. Bolehkah Stage 1 diposisikan sebagai studi sistem dan biaya, dengan rezim varian langka sebagai bagian yang diukur?",
    "Pertanyaan dua: untuk Stage 2, apakah cukup kunci 3-of-3 dulu, seperti kode PRISM yang N-of-N, lalu t-of-M di tahun 2 sampai 3?",
    "Pertanyaan tiga: untuk Stage 2, cukup sketsa simulasi, atau perlu bukti penuh?",
    "Terima kasih, Sensei.",
  ], t: "“Kenapa tata kelola PRISM tidak cukup?” Jawab: tata kelola mengatur siapa boleh bertanya dan kueri apa yang disetujui, tetapi tidak membatasi apa yang dipelajari dari jawaban sah yang berulang; PRISM sendiri menaruh membership inference di luar cakupan." });
  bcard(s, 0.6, 1.35, 6.0, 5.15, "Tiga pelajaran", [
    "1  Domain dan alat saya sudah ada di PRISM. Kontribusi saya harus di keamanan: susunan, bukti, dan kebocoran yang diukur (target Stage 2; tiap potong saya kutip).",
    "2  PRISM menjaga masukan dengan baik, tetapi lemah di sisi jawaban: plaintext ke peneliti, dijaga tata kelola. Di situ fokus saya.",
    "3  Laporkan semuanya dan bandingkan adil: parameter PRISM tidak ada di paper, dan pembanding 2PC timpang.",
  ], BLUE, { bs: 15, gap: 14 });
  bcard(s, 6.83, 1.35, 5.9, 5.15, "Tiga pertanyaan", [
    "Q1  Stage 1 lebih lemah dari PRISM terhadap pemegang kunci. Bolehkah Stage 1 diposisikan sebagai studi sistem / biaya, dengan rezim varian langka sebagai bagian yang diukur?",
    "Q2  Untuk Stage 2: cukup kunci 3-of-3 dulu (kode PRISM juga N-of-N), lalu t-of-M di tahun 2–3?",
    "Q3  Untuk Stage 2: cukup sketsa simulasi, atau perlu bukti penuh?",
  ], PURPLE, { bs: 15, gap: 14 });
}

// Kamus kecil
{
  const s = slide("Kamus kecil (satu baris per istilah)", "Penutup", { u: [
    "Slide ini cadangan. Saya buka bila Sensei bertanya arti satu istilah.",
    "Setiap istilah dijelaskan dalam satu baris, dengan contoh kecil bila bisa.",
  ], r: "kamus yang lebih lengkap ada di catatan penjelasan (presentations/notes, 2026-12-02)." });
  const row = (k, v) => [TD(k, { bold: true, color: BLUE, fontSize: 11.5 }), TD(v, { fontSize: 11.5 })];
  table(s, [
    [TH("Istilah", { fontSize: 12 }), TH("Arti singkat", { fontSize: 12 })],
    row("HE", "Kotak terkunci yang isinya bisa diolah tanpa dibuka."),
    row("BFV", "Gembok kisi: bisa ⊕ dan ×; banyak laci per kotak."),
    row("Depth", "Perkalian berurutan: (a×b)×(c×d) = 2."),
    row("Genotipe 00/01/10", "Tidak ada / satu salinan / dua salinan."),
    row("Resesif / dominan", "Perlu dua salinan / satu salinan cukup."),
    row("De novo", "Varian baru: ada di semua yang sakit, tidak di yang sehat."),
    row("MUL-IN", "Banyak perkalian (depth 12); hasil = jumlah varian lolos."),
    row("ADD-IN", "Banyak penjumlahan (depth 2); 0 = lolos, acak = gagal."),
    row("ClinVar", "Basis data publik varian dan hubungannya dengan penyakit."),
    row("Jaccard", "Irisan ÷ gabungan: 2/4 = 0,5."),
  ], { x: 0.6, y: 1.35, w: 5.95, colW: [1.9, 4.05], rowH: 0.45 });
  table(s, [
    [TH("Istilah", { fontSize: 12 }), TH("Arti singkat", { fontSize: 12 })],
    row("DKG", "Panitia membuat 1 gembok bersama; kunci dipecah."),
    row("t-of-n / N-of-N", "Cukup t dari n / semua harus ikut membuka."),
    row("Honest-but-curious", "Patuh aturan, tetapi mengintip."),
    row("2PC / MPC", "2 / banyak pihak menghitung dari potongan acak."),
    row("Membership inference", "Menebak apakah orang X ada di data."),
    row("Enc2Share", "Kotak → potongan rahasia tiap RS (Mouchet 2021)."),
    row("Noise flooding", "Derau besar supaya remah derau tidak bocor."),
    row("IND-CPA^D", "Aman walau penyerang melihat hasil dekripsi sah."),
    row("LD", "Varian berdekatan sering ikut bersama."),
    row("Mode A / B", "1 bit per kueri / 1 bit per kandidat (indeks i)."),
  ], { x: 6.78, y: 1.35, w: 5.95, colW: [2.05, 3.9], rowH: 0.45 });
  src(s, BB);
}

// Referensi
{
  const s = slide("Referensi (DOI dicek di Crossref)", "Penutup", { u: [
    "Ini daftar rujukan.",
    "Semua DOI sudah saya cek di Crossref.",
  ] });
  txt(s, bl([
    "G. Akkaya, N. Erdoğmuş, M. Akgün. “PRISM: privacy-preserving rare disease analysis using fully homomorphic encryption.” Bioinformatics 41(10): btaf468, 2025. doi:10.1093/bioinformatics/btaf468. Kode: github.com/mdppml/PRISM.",
    "Bagian PRISM: Akgün dkk., Bioinformatics 36(21): 5205–5213, daring 2020, cetak 2021 (doi:10.1093/bioinformatics/btaa641) — pembanding 2PC; Cheon dkk., ACM CCS 2024 (doi:10.1145/3658644.3690341); Checri dkk., CRYPTO 2024 (doi:10.1007/978-3-031-68382-4_1).",
    "Disebut singkat (sudah terbit, tidak saya klaim): K. Shimizu dkk., BMC Bioinformatics 16 (Suppl. 18): S6, 2015 (doi:10.1186/1471-2105-16-S18-S6); Essex, IEEE TIFS 14(10), 2019 (doi:10.1109/TIFS.2019.2903651); Salem dkk., PoPETs 2019(1) (doi:10.2478/popets-2019-0004); Pratapa & Essex, JISA 85, 2024 (doi:10.1016/j.jisa.2024.103861); EdalatNejad dkk., PoPETs 2023 (doi:10.56553/popets-2023-0091); Blindenbach dkk. (SQUiD), Genome Biology 25, 2024 (doi:10.1186/s13059-024-03447-9).",
    "Potongan Stage 2: Mouchet dkk., PoPETs 2021(4) (doi:10.2478/popets-2021-0071); Raisaro dkk., JAMIA 24(4), 2017 (doi:10.1093/jamia/ocw167); Woods dkk., JMIR Bioinformatics and Biotechnology 4, 2023 (doi:10.2196/44700).",
  ], 12.5, 10), { x: 0.6, y: 1.35, w: 12.13, h: 5.2 });
  src(s, PR + " §1, §5; catatan rencana riset §4");
}

(async () => {
  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  await scrubEmbeddedMetadata(OUT, "avip");
  console.log("ok", OUT, "slides:", slideNo);
})();
