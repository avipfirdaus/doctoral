# WP2 — Review independen matematika & kode (GPT/Codex, READ-ONLY)
Repo: /home/vipkas/Documents/doctoral. Baca CLAUDE.md §3 (notasi & guard) dan AGENTS.md.

Peranmu: reviewer skeptis. JANGAN mengedit berkas apa pun selain laporanmu di codex_workspace/reviews/.
Ikuti AGENTS.md (peran GPT/Codex) dan skill .agents/skills/fhe-genomic-protocol/SKILL.md.
Periksa juga scripts/sandbox/fhe_genomic_sandbox.py.

Periksa:
1. Ekuivalensi J(q,x) ≥ a/b ⇔ Z = (a+b)<q,x> − a(|q|+|x|) ≥ 0 untuk |q| ≥ 1; kasus tepi (kosong, disjoint, identik, J tepat = a/b).
2. Klaim Z_min = −aL dan rentang aman t = 1032193 vs t = 65537 dengan w_max = 500.
3. Klaim rotasi: 12 rotasi kolom + 1 row-swap untuk L=8192 di BatchEncoder BFV; cek apa yang benar-benar
   dilakukan `dot` TenSEAL di `claude_workspace/scripts/jaccard_bfv_singlekey.py` (1 vs 2 ciphertext).
4. Angka bound entropi: H(X_i) ≈ 370–655 bit, 94,6–96,9 % (B=20), ≥99,2 % (α≤0,02), 98,0 % (L=100k, B=500);
   jalankan ulang `claude_workspace/scripts/fano_bound_check.py` bila bisa.
5. Bug, asumsi tersembunyi, dan apakah harness hanya mendekripsi Z untuk uji.
6. Apakah model Mode B (I(X_i; b_1:B) ≤ B·H2(α)) memerlukan asumsi independensi yang perlu dinyatakan.

Keluaran: `codex_workspace/reviews/codex_review_math_code_<tanggal>.md` dengan tiap temuan:
lokasi (file:baris / bagian dokumen), tingkat (kritis/sedang/minor), bukti, usulan perbaikan.
