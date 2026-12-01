# Review independen playbook koordinator v1 — 2026-11-24

## Ringkasan

Playbook berguna sebagai peta kerja, tetapi **belum siap dipakai sebagai satu-satunya instruksi operasional**. Pagar persetujuan commit dan pembagian tiga peran utama pada umumnya sejalan dengan aturan proyek. Namun urutan resolve bertentangan dengan aturan Ghostex yang mensyaratkan perubahan sudah diambil dan di-commit, sementara pemasangan overrides belum berhasil menurut brief koordinator. Kebijakan review silang juga masih memungkinkan Claude memverifikasi hasil Claude sendiri sebagai pengganti review independen. Sejumlah gerbang riset dan persetujuan submit belum eksplisit, sedangkan beberapa klaim status, nama WP, dan langkah pembaruan bertabrakan dengan sumbernya. Angka ClinVar dan jadwal harus dibedakan antara bukti yang tersedia, rencana, dan keputusan yang belum diambil. Perbaiki temuan kritis dan penting sebelum mengandalkan otomasi atau memulai tahap yang tertahan; ini review dokumen, bukan audit ulang eksperimen.

## Verdict A–F

- **A — SEBAGIAN:** Peta fase utama cocok dengan STATUS, tetapi STATUS sebenarnya sudah disinkronkan, WP2/WP3/WP3b hilang dari peta, WP5–6 digabung, dan versi hidup melanggar aturan versi; rincian pada T1, T3, T5, T7. Path yang diperiksa ada kecuali direktori naskah yang baru direncanakan (T7); daftar ini terbatas pada path eksplisit yang diperiksa, bukan audit seluruh repo.
- **B — SEBAGIAN:** Larangan commit tanpa izin, bahasa, dan usulan CLAUDE.md sejalan; precedence sendiri tidak menyelesaikan urutan resolve, izin tulis, dan versi. CLAUDE.md menang atas playbook riset, tetapi belum menyatakan urutan lengkap AGENTS/standing instructions dan batas instruksi sistem (T1–T3).
- **C — SEBAGIAN:** Claude/Codex/Antigravity pada tabel sebagian besar sesuai CLAUDE.md:153–156 dan 179–180; izin Antigravity untuk laporan WP3b dan tindakan Claude terhadap CLAUDE.md butuh penyelarasan. Gemini/cloud perlu izin yang sudah dinyatakan, dan sebaiknya peran serta batasnya dicatat dalam aturan kanonik setelah disetujui; belum ada kewajiban eksplisit membuat entri baru. Review oleh thread Claude lain bukan review independen antaragen (T2).
- **D — TIDAK:** G-a–i belum mencakup beberapa keputusan terbuka dan gate submit; daftar G-j dst. di bawah membedakan keputusan baru dari pengecekan bukti dan pekerjaan tertunda (T5).
- **E — SEBAGIAN:** Batas beban dan jadwal adalah heuristik, belum dibuktikan kapasitasnya. Ketergantungan, izin memulai, pekerjaan paralel J1, dan pemeliharaan belum cukup operasional (T1, T3, T6).
- **F — SEBAGIAN:** Teks membatasi cakupan dengan “ignore” untuk proyek lain dan meminta baca setelah compact, tetapi belum terpasang menurut fakta brief; deteksi lewat git log melewatkan perubahan belum di-commit. Tidak ada jaminan mekanis baca atau keberhasilan pemasangan (T4).

## Temuan, menurut tingkat keparahan

### T1 — KRITIS: Resolve sebelum commit belum terselesaikan

**Lokasi:** `research_management/COORDINATOR_PLAYBOOK.md:40–43,134–139`; `/home/vipkas/.claude/skills/ghostex-orchestrator/SKILL.md:220–234`; `AGENTS.md:19`.

**Bukti:** Playbook riset berkata “usulkan commit → tutup thread (`resolve`) setelah diverifikasi”, sedangkan Ghostex mensyaratkan “verified, committed” dan melarang menutup jika ada “uncommitted changes you have not taken”. Aturan proyek melarang commit tanpa persetujuan. Precedence menyelesaikan larangan commit, tetapi tidak secara eksplisit mengganti syarat resolve, sehingga koordinator dapat menutup terlalu dini atau menunggu tanpa status yang jelas. Perilaku CLI pada kasus ini belum diuji.

**Saran:** Setelah verifikasi, usulkan daftar path dan pesan commit, tunggu izin; jangan resolve selama perubahan belum diambil/di-commit, kecuali ada mekanisme Ghostex yang secara eksplisit dan teruji memungkinkan hasil tanpa perubahan. Jika izin ditolak/tidak diberikan, pertahankan thread dan catat tunggu persetujuan; setelah commit yang disetujui dan pemeriksaan, resolve. Verifikasi aturan terhadap `ghostex coordinator guide` terpasang, karena skill sendiri menyatakan guide menang bila berbeda.

### T2 — KRITIS: Verifikasi sendiri dapat disalahartikan sebagai review independen

**Lokasi:** `research_management/COORDINATOR_PLAYBOOK.md:44–45,84–85,138–139`; `AGENTS.md:19`; `CLAUDE.md:153–156`.

**Bukti:** Playbook mengizinkan “perintah verifikasi **atau** thread review dari agen berbeda” dan “render dicek ulang oleh thread Claude lain”, sementara aturan menyatakan “No agent reviews its own work”. Thread baru atau coordinator Claude tetap Claude; cek render dapat menjadi QA teknis, tetapi bukan review silang independen. Koordinator Claude yang memeriksa hasil Claude sendiri juga tidak memenuhi syarat review tersebut.

**Saran:** Bedakan QA pembuat dan penerimaan independen: setiap artefak Claude, termasuk deck dan playbook yang ditulis koordinator, harus mendapat review Codex atau Antigravity sesuai keahlian; setiap hasil Antigravity direview Claude/Codex yang tidak membuatnya. Catat identitas agen pembuat, reviewer, cakupan, bukti, dan tindak lanjut; cek otomatis oleh pembuat boleh melengkapi, bukan menggantikan review silang. Batas kapasitas Codex tidak menjadi pengecualian otomatis.

### T3 — PENTING: Berkas hidup dan izin tulis saling bertentangan

**Lokasi:** `research_management/COORDINATOR_PLAYBOOK.md:9–10,33,48–50,151–159`; `CLAUDE.md:153–161,173–180`; `.agents/rules/project-context.md:11–13,16,18`; `research_management/WORKPLAN.md:43–47,58–59,76`.

**Bukti:** Playbook menetapkan “nama tetap” dan “koordinator boleh memperbarui sendiri”, padahal CLAUDE.md:160 menyatakan “new version = new file” untuk berkas yang berkembang. CLAUDE.md:153 membolehkan Claude mengedit root/canonical hanya ketika diminta @avip, sedangkan playbook:49–50 tidak menentukan siapa menyimpan CLAUDE.md setelah izin. WORKPLAN:76 menugaskan laporan `research_management/reports/` kepada Antigravity, tetapi CLAUDE.md:154 membatasi Antigravity pada root Markdown dan `papers/`; project-context:16 juga menyebut laporan lintas agen di sana. Sinkronisasi project-context:12 dapat dibaca sebagai langsung memperbarui CLAUDE.md, sementara CLAUDE.md:174–176 mewajibkan usulan dan persetujuan.

**Saran:** Minta @avip menentukan pengecualian eksplisit dan lokasinya dalam aturan kanonik untuk playbook berpath tetap, atau gunakan file versi baru serta mekanisme penunjuk yang juga mendapat izin; jangan menganggap log git sebagai pengganti aturan tanpa pengecualian. Tegaskan Antigravity menerapkan tambahan CLAUDE.md setelah persetujuan, atau Claude hanya bila diminta eksplisit. Selaraskan lokasi laporan WP3b dengan izin kanonik. Catat konflik sumber, bukan menetapkan pengecualian sendiri.

### T4 — PENTING: Override tidak aktif dan pemeriksaan perubahan tidak mencakup worktree

**Lokasi:** `research_management/COORDINATOR_OVERRIDES.md:1–6`; `research_management/COORDINATOR_PLAYBOOK.md:29–35,134–135`; `/home/vipkas/.claude/skills/ghostex-orchestrator/SKILL.md:20–32`.

**Bukti:** Override menyuruh membaca setelah compact dan memakai `git log -1 -- ...`; perubahan yang belum di-commit tidak mengubah log. Brief melaporkan perintah pemasangan koordinator ditolak dengan “A session can only manage its own threads and its own coordinator”; dampaknya adalah teks file belum terbukti aktif di guide. Playbook:35 menawarkan CLI atau UI tanpa menyatakan kegagalan tersebut. “Ignore” di baris 6 cukup jelas sebagai batas maksud, tetapi sifat global dan identifikasi clone/worktree tetap bergantung pada kepatuhan koordinator, bukan isolasi teknis.

**Saran:** Tulis status “belum terpasang; @avip pasang melalui UI” dan perlakukan pemasangan sebagai gerbang operasional. Setelah pemasangan, koordinator membaca `ghostex coordinator guide` dan memeriksa teks tampil; uji pula guide proyek lain agar instruksi diabaikan. Baca file setiap awal putaran/compact dan saat diberi tahu berubah, termasuk worktree kotor; bila tidak ada/tidak terbaca, hentikan kerja yang bergantung padanya dan laporkan. Jangan mengklaim tes pemasangan telah dilakukan.

### T5 — PENTING: Gate dan ketergantungan riset tidak lengkap

**Lokasi:** `research_management/COORDINATOR_PLAYBOOK.md:106–130`; `CLAUDE.md:248–271,287–297,303–304,319–325`; `research_management/WORKPLAN.md:73–84`; `research_management/STATUS.md:16–21,43`.

**Bukti:** WORKPLAN:83–84 memuat persetujuan “draf C1 sebelum submit”, tetapi G-a–i tidak memuatnya secara eksplisit. CLAUDE.md:261,269 menyebut jalur perbandingan/t, LR3, ukuran kasus/split dan ketersediaan 20 P/LP; baris 270–271 menyebut revisi WP4a/WP7, sedangkan baris 303–304 menyebut path naskah/brief lama. Playbook mengelompokkan revisi dalam G-h tetapi tidak merinci nasib brief tidur atau keputusan RQ/gap. Tahap 0 menunggu G-a–c, sementara STATUS:43 juga mensyaratkan kata “mulai”; G-d berlaku khusus ALL. Tahap 1 mencantumkan ROC dan panel tetapi tidak menyebut ablation S1 yang disetujui (`CLAUDE.md:296–297`), Hamming≡SMC, atau JPT subset EAS (`CLAUDE.md:253–254`).

**Saran:** Tambahkan gate dan tugas pada tabel di bawah, termasuk approval draf sebelum submit; tampilkan keputusan “mulai” dan dependensi per tier. S1 harus dilabeli SYNTHETIC sekalipun latar 1000G REAL. Cantumkan ablation, split per individu/signature, keterbatasan kohort dan baseline redundan dalam kriteria WP4a. Untuk IACR dan LR3 catat pilihan waktu/scope sebagai terbuka, bukan seolah disetujui.

### T6 — PENTING: Jadwal dan kapasitas tidak membuktikan kelayakan

**Lokasi:** `research_management/COORDINATOR_PLAYBOOK.md:71–73,87–100,106–116`; `CLAUDE.md:261,287–297`; `research_management/WORKPLAN.md:73–84`.

**Bukti:** Batas “3 thread Claude ... 1 ... Codex ... 1 ... Antigravity” tidak disertai pengukuran kuota atau estimasi pekerjaan; WP2, WP3 dan WP3b tidak muncul pada peta meskipun WP4 bergantung WP2 dan WP5 bergantung WP3 di WORKPLAN. Garis waktu hanya menyebut Desember, ±10 Januari, ±20 Januari dan memberi peringatan sesudah terlambat seminggu. J1 ditargetkan ≤ Maret, tetapi feasibility baru “sebelum Feb” dan prototipe besar belum mulai; alternatif EMBC bertanggal 24 Januari di CLAUDE.md:292, sehingga jadwal ICCE-TW tidak cukup untuk opsi full paper tersebut. Kondisi instalasi pustaka dan kerusakan sandbox adalah observasi bertanggal, bukan fakta permanen.

**Saran:** Tampilkan WP2/3/3b, dependensi dan status “belum diverifikasi” bila tidak ada bukti; pisahkan WP5 draf dan WP6 mock review. Susun milestone review, buffer, owner, waktu persetujuan serta jalur paralel feasibility J1 yang hanya berjalan setelah izin. Perlakukan 3/1/1 sebagai batas awal yang disesuaikan hasil kuota dan antrean, bukan jaminan kapasitas; siapkan tanggal keputusan/pemicu eskalasi sebelum deadline setiap venue. Uji lingkungan sebelum dispatch.

### T7 — MINOR: Status/path dan nomenklatur perlu lebih presisi

**Lokasi:** `research_management/COORDINATOR_PLAYBOOK.md:22–24,29–37,102–113,123`; `research_management/STATUS.md:3–4,11–23`; `research_management/WORKPLAN.md:30,36,73–81`; `CLAUDE.md:265–269,276–281`.

**Bukti:** Playbook:33 menyebut STATUS “masih versi awal” dan perlu sinkron, padahal STATUS:4 menyatakan sudah disinkronkan 24 November dan baris 14–22 cocok dengan sebagian besar fase playbook; STATUS menambah LR1/LR2/REV1 dan ClinVar, bukan bukti fase baru selesai. WORKPLAN:30 menyebut deck PR1 v2 sebagai terbaru, sedangkan STATUS:22 menyebut PR2 v2; ini deskripsi cakupan yang harus dijelaskan, bukan otomatis dua versi satu deck. WORKPLAN:36 menyebut `papers/C1_ICCE-TW_2027/` dan `papers/J1_IEEE_Access/`, tetapi pencarian `rg --files papers` hanya menemukan `papers/README.md`; direktori atau draf tersebut belum terbukti ada (direktori kosong tidak terdeteksi). Playbook menyebut 43 SNV P/LP, sesuai `experiments/results/clinvar_chr22_REAL_2026-11-15/clinvar_chr22_PLP_REAL.md:13–17`, tetapi itu kecocokan POS/REF/ALT, bukan bukti 20 lokus layak untuk satu gen atau kriteria panel tertentu. Target J1 tanggal terbit dan venue adalah rencana, bukan hasil aktual.

**Saran:** Perbarui penjelasan STATUS; tandai path naskah sebagai rencana hingga direktori/draf dibuat dan diverifikasi. Sertakan bukti kelayakan 20 lokus sesuai filter dan pilihan gen; hindari menyimpulkan layak hanya dari total 43. Bedakan target publikasi dari capaian. Tambahkan catatan bahwa WORKPLAN adalah versi lama sampai revisi disetujui dan jangan menukar identitas WP.

## Gerbang dan pekerjaan yang diusulkan

| Kode | Keputusan/pengecekan | Memblokir |
|---|---|---|
| G-j | @avip menyetujui draf C1 akhir dan pengiriman ke venue yang dipilih, setelah WP6; otorisasi submit eksplisit terpisah bila belum tercakup. | Submit C1; WORKPLAN:83–84. |
| G-k | Pilih jalur perbandingan MP-SPDZ, field/t, representasi dan Guard 2 setelah feasibility/review; `CLAUDE.md:248–251,261`. | Implementasi dan klaim kebenaran J1, bukan uji feasibility yang telah diizinkan. |
| G-l | Putuskan ukuran kasus, pembagian kalibrasi/uji per individu dan signature serta strategi kebocoran/split; `CLAUDE.md:265–269`. | Finalisasi desain Tahap 0/1 dan interpretasi ROC. |
| G-m | Verifikasi jumlah lokus P/LP yang layak setelah filter, panel, dan pilihan gen; jika kurang dari 20, minta keputusan ubah k atau sumber/panel. | Penanaman S1 final; bukti 43 total tidak otomatis memenuhi kriteria satu gen. |
| G-n | Pilih rumusan RQ/gap dan bagian U1–U11 yang akan diterapkan; `CLAUDE.md:252–255,261`. G-h dapat menampung pekerjaan implementasinya setelah keputusan. | Klaim novelty final dan revisi kanonik terkait. |
| G-o | Tentukan kapan LR3 dan prioritas jalur IACR; `CLAUDE.md:244–246,287–291`. | Penjadwalan LR3/IACR; tidak memblokir C1 tanpa keputusan lain. |
| G-p | Setujui dan terapkan revisi WORKPLAN dan brief aktif/tidur, termasuk WP4a, Enc2Share dan path naskah lama; `CLAUDE.md:270–271,303–304`. Dapat menjadi rincian G-h, bukan persetujuan ganda. | Dispatch yang mengandalkan brief lama; koreksi dokumen terkait. |
| G-q | @avip memasang override melalui UI; koordinator memeriksa guide aktif dan cakupan proyek lain. Fakta kegagalan pemasangan berasal dari brief, belum diverifikasi ulang dalam review ini. | Ketergantungan pada override global; instruksi eksplisit dalam brief tetap berlaku sementara. |
| G-r | Konfirmasi pengecualian nama tetap/versi dan siapa menulis CLAUDE.md atau laporan WP3b. | Perubahan yang bertentangan dengan aturan kanonik; status dapat dicatat dengan cara yang telah diizinkan. |

G-m adalah pemeriksaan bukti terlebih dahulu, bukan keputusan ulang jika bukti dan keputusan yang ada sudah memadai. G-o tidak boleh menghalangi pekerjaan C1 yang tidak bergantung padanya. Gate mulai eksplisit yang sudah tercatat di STATUS:43 harus tetap dipenuhi, tanpa menganggap keputusan G-a–c sebagai kata mulai.

## Usulan teks pengganti

Usulan ini memerlukan penyelarasan dan persetujuan sesuai aturan proyek; reviewer tidak mengubah playbook.

```diff
- verifikasi (jalankan perintah cek atau thread review agen lain) → perbarui STATUS.md → ... → usulkan commit → tutup thread (`resolve`) setelah diverifikasi.
+ Catat QA teknis dan minta review independen oleh agen berbeda dari pembuat; verifikasi bukti dan tindak lanjut → perbarui status sesuai izin tulis → usulkan commit dengan daftar path → tunggu persetujuan eksplisit @avip → commit path yang disetujui → resolve setelah hasil diambil dan diverifikasi. Jika belum disetujui, jangan resolve; catat menunggu persetujuan.
```

```diff
- Deck/gambar Claude → Codex atau Antigravity (isi), render dicek ulang oleh thread Claude lain.
+ Deck/gambar Claude → Codex atau Antigravity untuk review independen; Claude boleh melakukan QA render tambahan. Thread Claude lain atau koordinator Claude tidak menggantikan review silang.
```

```diff
- STATUS.md — ... per 2026-11-24 masih versi awal, sinkronkan dari §6.
+ STATUS.md — disinkronkan 2026-11-24; periksa bukti dan perbarui setelah laporan, jangan menimpa riwayat.
- Overrides ... dipasang @avip lewat ... atau Settings ...
+ Overrides global belum terpasang: upaya koordinator ditolak menurut brief REV2. @avip memasang melalui Settings; koordinator memeriksa guide dan cakupan setelahnya. Sampai terpasang, teruskan aturan proyek secara eksplisit dalam standing instructions dan brief.
```

```diff
- re-read it after every context compaction and whenever `git log -1 -- ...` shows a change
+ Re-read it at the start of each turn and after compaction, including uncommitted worktree changes. If it is missing or unreadable, stop work dependent on it and report the issue. In all other projects ignore this project-specific override.
```

Untuk §10, jangan menerapkan penggantian nama tetap sebelum @avip menetapkan pengecualian terhadap `CLAUDE.md:158–161`; setelah itu rumuskan mekanisme versi, arsip, dan penunjuk sesuai keputusan. Untuk §7 tambahkan G-j–r atau padankan dengan gate yang ada tanpa menggandakan permintaan.

## Lingkup dan verifikasi review

Dibaca versi worktree Linux, termasuk playbook, overrides, CLAUDE.md, AGENTS.md, project-context, WORKPLAN, STATUS, MASTER dan skill Ghostex yang dirujuk; baris di atas mengacu keadaan worktree pada 2026-11-24. `git status --short --branch` dan `git log -1` diperiksa; ada banyak perubahan dan file tak terlacak yang sudah ada. Pemeriksaan path menggunakan `rg --files`; tidak membuktikan ketiadaan direktori kosong atau isi clone Windows. Tidak memasang override, menjalankan eksperimen, menguji CLI resolve, memverifikasi tanggal venue di internet, atau mengubah sumber. Fakta penolakan override dikutip dari brief koordinator, bukan pengujian independen.
