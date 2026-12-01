# Investigasi SYS1 — sandbox Codex di Linux: `bwrap: loopback: Failed RTM_NEWADDR`

- Tanggal: 2026-11-24. Brief: SYS1 (koordinator `G734p`). Pelaksana: thread Claude `G9kjy`.
- Sifat: investigasi sistem, baca-saja. **Tidak ada** perubahan sysctl, AppArmor, paket, `sudo`, atau `~/.codex/config.toml`.
  Satu-satunya berkas yang ditulis di repo adalah laporan ini. Draf profil AppArmor dicek sintaksnya di scratchpad saja (tidak dimuat ke kernel).

## 1. Gejala
Setiap perintah Codex yang memakai sandbox (termasuk perintah baca-saja dan `apply_patch`) langsung gagal dengan
`bwrap: loopback: Failed RTM_NEWADDR: Operation not permitted`. Codex lalu meminta izin escalated untuk tiap perintah, sehingga @avip harus
mengklik banyak kartu izin. Masalah ini tercatat sejak 2026-11-15.

## 2. Lingkungan (diukur 2026-11-24)
| Item | Nilai |
|---|---|
| OS / kernel | Ubuntu 24.04.5 LTS, `7.0.0-43-generic` (HWE) |
| bubblewrap | `0.9.0-1ubuntu0.3`, `/usr/bin/bwrap` (bukan setuid, tanpa file capabilities) |
| apparmor | `4.0.1really4.0.1-0ubuntu0.24.04.9`; LSM aktif: `lockdown,capability,landlock,yama,apparmor,bpf,ima,evm` |
| `kernel.apparmor_restrict_unprivileged_userns` | **1** |
| `kernel.apparmor_restrict_unprivileged_unconfined` | 0 |
| `kernel.unprivileged_userns_clone` | 1 |
| `user.max_user_namespaces` / `user.max_net_namespaces` | 116168 / 116168 |
| Profil AppArmor untuk bwrap | **tidak ada** (tidak ada berkas di `/etc/apparmor.d/` yang menyebut `bwrap`). Profil serupa memang ada untuk `flatpak`, `code`, `chrome`, `lxc-*` |
| Codex | **0.172.0** (brief menyebut 0.169.0; sudah diperbarui otomatis), `~/.codex/packages/standalone/releases/0.172.0-x86_64-unknown-linux-musl` |
| bwrap yang dijalankan Codex | **`/usr/bin/bwrap`** (dari `execpath` di log audit). Codex juga membawa `codex-resources/bwrap` ("bubblewrap built for Codex"), tetapi memakai bwrap sistem bila tersedia di PATH |
| `~/.codex/config.toml` | Tidak ada `sandbox_mode`, `approval_policy`, atau `[features]`; proyek `doctoral` = `trust_level = "trusted"` |

Shell pengujian berjalan di namespace user awal (`user:[4026531837]`, `uid_map 0 0 4294967295`), jadi hasilnya adalah perilaku host yang sebenarnya,
bukan efek sandbox lain.

## 3. Reproduksi minimal dan hasil
Semua dijalankan sebagai user biasa dari `/tmp`:

| # | Perintah | Hasil |
|---|---|---|
| 1 | `bwrap --ro-bind / / true` | `bwrap: setting up uid map: Permission denied` (rc=1) |
| 2 | `bwrap --unshare-user --ro-bind / / true` | `bwrap: setting up uid map: Permission denied` (rc=1) |
| 3 | `bwrap --unshare-net --ro-bind / / true` | **`bwrap: loopback: Failed RTM_NEWADDR: Operation not permitted`** (rc=1) |
| 4 | `bwrap --unshare-all --ro-bind / / --dev /dev --proc /proc true` | sama dengan #3 |
| 5 | `bwrap --unshare-user --unshare-net --ro-bind / / true` | sama dengan #3 |
| 6 | `unshare -Ur id` (util-linux) | `unshare: write failed /proc/self/uid_map: Operation not permitted` |
| 7 | `codex sandbox -- true` | **`bwrap: loopback: Failed RTM_NEWADDR: Operation not permitted`** (rc=1) |
| 8 | `codex sandbox -- ls .../CLAUDE.md` | sama dengan #7 |
| 9 | `codex sandbox --enable use_legacy_landlock -- true` | panic: `filesystem-restricted execution requires bubblewrap to isolate app-server sockets` (rc=101) |

Kesimpulan: kegagalan terjadi di semua program yang membuat user namespace tanpa hak istimewa, bukan hanya di Codex.
Mode Landlock lama di Codex (#9) tidak bisa dipakai sebagai jalan keluar di versi 0.172.0.

## 4. Penyebab (dengan bukti)
**AppArmor di Ubuntu 24.04 membatasi user namespace tanpa hak istimewa** (`kernel.apparmor_restrict_unprivileged_userns = 1`).
Program yang tidak punya profil (label `unconfined`) dan membuat user namespace dipindahkan ke profil `unprivileged_userns`. Profil itu
(`/etc/apparmor.d/unprivileged_userns`) berisi `audit deny capability,`, sehingga di dalam namespace baru bwrap tidak punya `CAP_NET_ADMIN`
untuk menyalakan antarmuka loopback (pesan netlink `RTM_NEWADDR`) dan tidak bisa menulis `uid_map`.

Bukti dari `journalctl -k` saat reproduksi (2026-11-24 11:05, dipotong):
```
apparmor="AUDIT"  operation="userns_create" info="Userns create - transitioning profile" profile="unconfined"
                  comm="bwrap" target="unprivileged_userns" execpath="/usr/bin/bwrap"
apparmor="DENIED" operation="capable" profile="unprivileged_userns" comm="bwrap" capability=8  capname="setpcap"
apparmor="DENIED" operation="capable" profile="unprivileged_userns" comm="bwrap" capability=12 capname="net_admin"
apparmor="DENIED" operation="open" profile="unprivileged_userns" name="proc/<pid>/uid_map" comm="bwrap" requested_mask="wr"
```
`capname="net_admin"` yang ditolak adalah penyebab langsung `Failed RTM_NEWADDR`. Penolakan tulis `uid_map` menjelaskan
`setting up uid map: Permission denied` pada #1–#2. Kernel 7.0 bukan penyebabnya; bug yang sama dilaporkan di kernel 6.17 (issue #29908 di bawah).

Ubuntu 24.04 tidak membawa profil AppArmor untuk `/usr/bin/bwrap`. Profil `bwrap-userns-restrict` baru tersedia di rilis Ubuntu yang lebih baru
dan tidak ada di mesin ini (`/usr/share/apparmor/extra-profiles/` tidak memuatnya).

## 5. Laporan serupa (sumber publik)
- openai/codex #34207 — "Ubuntu bwrap failure causes excessive permission prompts for every read-only command" (gejalanya sama persis, terbuka): https://github.com/openai/codex/issues/34207
- openai/codex #29908 — `apply_patch` dan sandbox gagal di Ubuntu 24.04, bwrap 0.9.0, `apparmor_restrict_unprivileged_userns = 1`, uji bwrap minimal sama dengan #1/#3 (terbuka): https://github.com/openai/codex/issues/29908
- openai/codex #24806 — `apply_patch` gagal dengan RTM_NEWADDR: https://github.com/openai/codex/issues/24806
- openai/codex #57802 — kegagalan sandbox AppArmor di Ubuntu 24.04 menyembunyikan status PR/Git: https://github.com/openai/codex/issues/57802
- openai/codex #49717 — percakapan samping gagal menjalankan `/bin/true` karena RTM_NEWADDR: https://github.com/openai/codex/issues/49717
- Launchpad #2069526 — "bubblewrap cannot create namespace - Failed RTM_NEWADDR: Operation not permitted" (Ubuntu 24.04): https://bugs.launchpad.net/ubuntu/+source/apparmor/+bug/2069526
- Launchpad #2072811 — pembaruan AppArmor (profil `bwrap-userns-restrict`) merusak Flatpak: https://bugs.launchpad.net/ubuntu/noble/+source/apparmor/+bug/2072811
- Russell Coker, "Ubuntu 24.04 and Bubblewrap" (profil `/etc/apparmor.d/bwrap` dengan `flags=(unconfined) { userns, }`): https://etbe.coker.com.au/2024/04/24/ubuntu-24-04-bubblewrap/
- J.D. Hodges, "How to Fix Codex Sandbox Errors on Ubuntu 24.04": https://www.jdhodges.com/blog/codex-sandbox-ubuntu-24-04-fix/
- Laporan yang sama di sandbox Claude Code (anthropics/claude-code #14719, #55585), lewat mirror: https://claudeissues.com/issue/14719-bug-sandbox-fails-with-bwrap-loopback-failed-rtm-newaddr-operation-not-permitted

Isi tiap issue hanya dibaca sekilas (judul + isi awal). Sumber blog adalah tulisan komunitas, bukan dokumentasi resmi Ubuntu/OpenAI.

## 6. Opsi perbaikan

### Opsi A (DIREKOMENDASIKAN) — profil AppArmor yang memberi nama dan izin `userns` hanya ke `/usr/bin/bwrap`
Polanya sama persis dengan profil bawaan Ubuntu untuk `flatpak` dan `code` (VS Code) yang sudah ada di mesin ini. Draf sudah lolos
`apparmor_parser -Q -K` (cek sintaks saja, tanpa memuat ke kernel).

Perintah (butuh `sudo`, dijalankan @avip sendiri):
```bash
sudo tee /etc/apparmor.d/bwrap >/dev/null <<'EOF'
# This profile allows everything and only exists to give the
# application a name instead of having the label "unconfined"

abi <abi/4.0>,
include <tunables/global>

profile bwrap /usr/bin/bwrap flags=(unconfined) {
  userns,

  # Site-specific additions and overrides. See local/README for details.
  include if exists <local/bwrap>
}
EOF
sudo apparmor_parser -r /etc/apparmor.d/bwrap
```
Verifikasi (tanpa sudo):
```bash
bwrap --unshare-net --ro-bind / / true && echo OK
~/.local/bin/codex sandbox -- true && echo CODEX_OK
```
- **Risiko keamanan:** program apa pun di mesin ini bisa memakai `/usr/bin/bwrap` untuk membuat user namespace dengan capability di dalam namespace itu
  (bwrap juga menerima `--cap-add`). Jadi pembatasan Ubuntu terlewati **lewat satu jalur ini**, sehingga celah kernel yang membutuhkan userns bisa
  dijangkau lewat bwrap. Untuk desktop satu pengguna risikonya kecil dan sama dengan yang sudah diterima untuk Flatpak/VS Code/Chrome.
  Pembatasan tetap berlaku untuk program lain (mis. `unshare`).
- **Catatan:** Codex memakai bwrap sistem (`execpath="/usr/bin/bwrap"`), jadi bwrap bawaan Codex di `codex-resources/bwrap` tidak perlu profil.
  Kalau nanti Codex beralih ke bwrap bawaannya, profil ini tidak berlaku dan butuh profil kedua (path-nya berganti tiap versi). Jika pembaruan apparmor
  Ubuntu kelak membawa `bwrap-userns-restrict` untuk path yang sama, hapus profil ini agar tidak bentrok.
- **Membatalkan:** `sudo apparmor_parser -R /etc/apparmor.d/bwrap && sudo rm /etc/apparmor.d/bwrap`.

### Opsi B — matikan pembatasan userns di seluruh sistem
```bash
sudo sysctl -w kernel.apparmor_restrict_unprivileged_userns=0          # sementara, hilang saat reboot
echo 'kernel.apparmor_restrict_unprivileged_userns=0' | sudo tee /etc/sysctl.d/60-apparmor-namespace.conf   # permanen
```
- Butuh `sudo`. Cara ini disebut di catatan rilis Ubuntu 24.04 (menurut sumber di atas; teks resminya belum saya buka [PERLU VERIFIKASI]).
- **Risiko:** lebih luas dari A. Semua program tanpa hak istimewa bisa lagi membuat user namespace dengan capability penuh, sehingga hardening
  Ubuntu 24.04 hilang sepenuhnya.
- **Membatalkan:** `sudo sysctl -w kernel.apparmor_restrict_unprivileged_userns=1 && sudo rm /etc/sysctl.d/60-apparmor-namespace.conf`.

### Opsi C — tanpa sudo: matikan sandbox Codex (`danger-full-access`)
Contoh per sesi: `codex --sandbox danger-full-access`, atau di config: `sandbox_mode = "danger-full-access"`.
- Tidak butuh sudo, dan kartu izin berkurang karena tidak ada sandbox yang gagal lalu meminta eskalasi.
- **Risiko:** Codex bisa menulis ke mana saja dan memakai jaringan tanpa batas. Peran Codex di proyek ini adalah reviewer **baca-saja** di
  `internal_review/reviews/`; opsi ini membuat jaminan itu hanya bergantung pada instruksi, bukan pada sandbox. Tidak direkomendasikan.
- Alternatif tanpa sudo lain sudah dicoba dan **tidak jalan**: `features.use_legacy_landlock` panic di 0.172.0 (uji #9), dan `sandbox_mode = "read-only"`
  tetap memakai bwrap sehingga gagal dengan error yang sama.
- **Membatalkan:** jalankan tanpa flag, atau hapus baris `sandbox_mode` dari config.

### Rekomendasi
**Opsi A.** Cakupannya paling sempit (hanya `/usr/bin/bwrap`), mengikuti pola yang sudah dipakai Ubuntu untuk Flatpak/VS Code, mengembalikan sandbox
Codex (baca-saja tetap ditegakkan), dan bisa dibatalkan dengan dua perintah. Sesi Codex yang sedang berjalan sebaiknya dimulai ulang setelah profil dimuat
(belum diuji apakah sesi lama langsung ikut sembuh).
