# GPT / Codex Workspace (`internal_review/`)

Peran Codex (GPT) di proyek ini: **reviewer independen & red-team** — memeriksa matematika, kode, sitasi/DOI,
dan mensimulasikan reviewer jurnal/konferensi. Ikuti `../AGENTS.md`, `../CLAUDE.md`, dan skill `../.agents/skills/`.

- Tulis laporan HANYA di `reviews/` (nama: `codex_<jenis>_<YYYY-MM-DD>.md`).
- Jangan mengedit kode, dokumen kanonik, naskah, atau skill. Usulan perbaikan ditulis di laporan; Claude
  (kode) atau Antigravity (dokumen) yang menerapkannya.
- Setiap temuan: lokasi (`file:baris`), tingkat (kritis/sedang/minor), bukti, usulan perbaikan, sumber (URL/DOI).
- Brief tugas ada di `../research_management/task_specs/`.
