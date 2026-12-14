# Eksperimen opsional: AUC per super-populasi (TIDAK dijalankan; keputusan @avip 2026-12-13)
Status: ditunda; dijalankan hanya bila Sensei atau reviewer meminta. Tidak mengubah panel varian maupun ruang kandidat C1.
Desain awal (rekomendasi @avip): panel ALL global (panel yang sama dengan hasil utama); kandidat dari seluruh ALL tanpa pembatasan ancestry; 20 seed seperti eksperimen utama; AUC dilaporkan per super-populasi kueri.
Prasyarat sebelum run: tentukan apakah kasus spike-in dan kueri uji dipilih per super-populasi atau dari ALL campuran; apakah AUC dihitung dari pasangan kueri-kasus saja atau semua pasangan; kalibrasi τ tetap dari split kalibrasi ALL (jangan kalibrasi ulang per ancestry). Hasil seed 0 sudah ada (`experiments/results/wp4a_*superpop*`, commit 324dd20) tetapi belum boleh dikutip.
Larangan klaim: ancestry fairness, ancestry-independent performance, generalisasi lintas ancestry, kecuali didukung run ini.
