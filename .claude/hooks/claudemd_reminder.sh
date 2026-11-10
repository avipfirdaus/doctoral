#!/usr/bin/env bash
# Pengingat CLAUDE.md §6 (instruksi tetap). Dipanggil oleh hook di .claude/settings.json.
#   precompact  -> pesan ke @avip tepat sebelum percakapan diringkas
#   postcompact -> konteks untuk Claude setelah ringkasan (SessionStart matcher "compact")
cat >/dev/null  # buang JSON stdin dari hook
case "$1" in
  precompact)
    printf '%s\n' '{"systemMessage":"🔔 Percakapan akan diringkas. Sesuai CLAUDE.md §6: pertahankan keputusan metode, parameter, file yang diubah, dan tugas yang belum selesai. Setelah ringkasan, Claude akan menampilkan usulan tambahan CLAUDE.md untuk Anda setujui."}'
    ;;
  postcompact)
    printf '%s\n' '{"hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":"Percakapan baru saja diringkas. Ikuti CLAUDE.md §6: (1) bandingkan ringkasan ini dengan CLAUDE.md; (2) susun usulan tambahan HANYA untuk hal yang belum tercatat (keputusan metode, parameter penting, file yang diubah, tugas belum selesai) — jangan menghapus atau menulis ulang isi lama; (3) tampilkan usulan itu ke @avip di balasan berikutnya dan simpan ke CLAUDE.md §7 hanya setelah disetujui; (4) di akhir percakapan yang mengubah file/keputusan, ingatkan @avip lagi."}}'
    ;;
esac
exit 0
