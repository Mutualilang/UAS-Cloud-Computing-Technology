# Aturan Anotasi (satu halaman)

Proyek: Deteksi gender pengunjung klub malam (UAS Cloud Computing, Universitas Prasetiya Mulya)

## Kelas
| Indeks | Nama | Arti |
| --- | --- | --- |
| 0 | Male | Orang yang tampak pria berdasarkan penampilan visual |
| 1 | Female | Orang yang tampak wanita berdasarkan penampilan visual |

Kelas ditentukan dari penampilan visual saja. Ini bukan penentuan identitas gender seseorang.

## Aturan
1. Beri satu kotak pada setiap orang yang tubuhnya terlihat jelas, dari kepala sampai bagian tubuh terlihat terbawah.
2. Kotak mencakup seluruh bagian tubuh yang terlihat dan seketat mungkin tanpa memotong tubuh.
3. Orang yang tertutup sebagian tetap diberi kotak bila bagian yang terlihat cukup untuk menilai kelasnya.
4. Orang yang terlalu gelap, terlalu terang (tersilau lampu), atau terlalu buram sehingga bentuk tubuh dan kelasnya tidak dapat dibedakan TIDAK diberi kotak.
5. Bingkai tanpa orang yang dapat dinilai dibiarkan tanpa kotak (gambar latar).
6. Satu orang hanya satu kotak; jangan membuat kotak ganda.
7. Bila ragu antara dua kelas, jangan diberi kotak (konsisten lebih penting daripada lengkap).

## Pemeriksaan kualitas
- Pemeriksaan silang 10% label oleh anggota lain: [isi tanggal, siapa memeriksa siapa, jumlah label yang diubah]
- Pemeriksaan dengan periksa_dataset.py: [isi hasil]
