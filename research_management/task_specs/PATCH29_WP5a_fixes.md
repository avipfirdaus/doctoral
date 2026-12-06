# PATCH29 — Perbaikan WP5a setelah REV29 (TERIMA DENGAN REVISI), 2026-12-07

**Agen:** thread Claude penulis WP5a (G22pz). **Review:** `internal_review/reviews/review_WP5a_C1_figures_tables_v1_2026-12-07.md` (baca penuh).
**Recheck terjadwal:** REV29b (thread review Antigravity yang sama).

## Kerjakan
- Tutup **M1–M4** dan **m1–m6** dari review. Bila Anda tidak setuju dengan satu temuan, tulis alasannya di laporan (jangan diam-diam dilewati).
- Catatan koordinator per temuan:
  - M1: T4 pakai `table*` (2 kolom) atau pecah daftar kontrol negatif (ringkas + rujukan ke berkas sumber); semua tabel harus muat pada lebar targetnya.
  - M2: semua `<`, `>` di mode matematika; `c_i` dsb. konsisten; tulis prasyarat paket (`amssymb`, `stmaryrd`, `booktabs`) di header `.tex` sebagai komentar.
  - M3: F1 — bedakan model ancaman per pihak (cloud & RS semi-honest, non-kolusi; klinisi boleh mengirim kueri tidak sah → cek biner + batas |q|); tampilkan τ = a/b,
    ⟦|q|⟧ dari jumlah slot (rotasi) pada ⟦q⟧ terkemas, ⟦γ_1..k⟧ (k = 3), keputusan terima/tolak. Jangan menambah klaim baru.
  - M4: ganti simbol modulus Paillier (mis. n_P atau "r^{n} mod n^2" dengan n ≠ N, konsisten di T3/F3/keterangan); label tier di titik F3; legend "r^N single-use precomputed".
  - m4 (metadata): **kosongkan Author** di PDF/PNG/SVG (naskah double-blind); tanpa nama orang.
  - m3: generator memeriksa BFV timing CSV vs JSON bila keduanya diberikan; teks kondisi mesin di keterangan dibaca dari JSON input, bukan hard-coded.
  - m6: pakai path relatif repo di process log baru (yang lama tetap sebagai riwayat).
- Versi: generator → `_v2` (v1 → `_archive/` via `git mv` hanya bila sudah terlacak; bila belum terlacak, `mv` ke `_archive/<path>/`), keluaran → `figures/C1_*_v2_<tgl>.*` dan
  `experiments/results/c1_tables_v2_<tgl>/`; v1 keluaran dipindah ke `_archive/` dengan path yang sama. Jangan menghapus berkas.
- Batas CPU: `OMP_NUM_THREADS=1 nice -n 19`. Matplotlib boleh di `~/.venvs/doctoral-figures` (izin @avip), tidak wajib.

## Bukti selesai
Tabel temuan → perbaikan (berkas + baris); dua run sha256 identik; pemeriksaan tamper yang dulu lolos (G4) kini berhenti; PNG baru dirender dan dicek; PNG proses baru di
`experiments/figures/process_log_2026-12-07/`. Tidak commit/push.
