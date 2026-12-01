# Brief SYS1 — Selidiki error sandbox Codex di Linux: `bwrap: loopback: Failed RTM_NEWADDR`

> Dibuat 2026-11-24 oleh koordinator atas permintaan @avip. Investigasi sistem, bukan riset.

## Masalah
Di mesin Linux ini (Ubuntu, kernel 7.0.0-43-generic) sandbox Codex gagal dengan `bwrap: loopback: Failed RTM_NEWADDR`
(tercatat sejak 2026-11-15). Akibatnya setiap perintah Codex, termasuk perintah baca-saja, butuh izin escalated dan @avip
harus mengklik banyak kartu. Codex terpasang di `~/.local/bin/codex` → `~/.codex/packages/standalone/current/bin/codex` (0.169.0).

## Yang diselidiki
1. Reproduksi minimal di luar Codex: mis. `bwrap --unshare-net --ro-bind / / true` dan variasinya. Catat pesan error persis.
2. Penyebab yang mungkin: AppArmor `kernel.apparmor_restrict_unprivileged_userns` (Ubuntu 23.10+), `kernel.unprivileged_userns_clone`,
   `user.max_user_namespaces`, versi bubblewrap, kemampuan membuat netns + loopback (RTM_NEWADDR) di kernel 7.0, profil AppArmor untuk bwrap/codex.
   Baca `sysctl`, `/etc/apparmor.d/`, `dmesg`/`journalctl -k` (bila bisa tanpa sudo), `bwrap --version`, konfigurasi Codex di `~/.codex/config.toml`.
3. Cari bug report/issue yang cocok (repo openai/codex, bubblewrap, Ubuntu Launchpad) dan cantumkan URL.

## Batasan
- **Jangan mengubah konfigurasi sistem** (sysctl, AppArmor, paket, sudo apa pun) dan jangan mengubah `~/.codex/config.toml`. Hanya baca dan uji tanpa efek samping.
- Jangan mengganggu sesi Codex yang sedang berjalan. Tidak menyentuh repo selain berkas laporan.

## Keluaran
`research_management/reports/codex_bwrap_loopback_investigation_v1_2026-11-24.md`: gejala, langkah reproduksi + hasil, penyebab paling mungkin dengan bukti,
dan 1–3 opsi perbaikan (perintah persis, butuh sudo atau tidak, risiko keamanan masing-masing, cara membatalkannya), termasuk opsi konfigurasi Codex
(mis. mode sandbox) bila ada. Rekomendasikan satu. Laporan akhir: ringkasan + opsi yang direkomendasikan.
