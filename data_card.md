# Data Card

## Ringkasan
- Tugas: deteksi objek, dua kelas (Male, Female)
- Total: 417 gambar, 1.550 kotak (990 Male, 560 Female)
- Format: YOLO (data.yaml, images/, labels/), gambar .webp
- Versi ultralytics: 8.4.225 (lokal), 8.4.226 (Colab)

## Sumber dan izin
- Seluruh data adalah data primer: bingkai dari video yang kami rekam sendiri di klub malam (berkas IMG_4665 sampai IMG_4682, .MOV).
- Tidak ada dataset publik.
- Lokasi dan perangkat perekam: [isi]
- Tanggal perekaman: [isi]
- Izin pengambilan gambar: [isi]
- Data hanya dipakai untuk tugas mata kuliah ini. Sistem hanya menghitung orang dan tidak mengenali identitas individu.

## Pembagian (per video, tanpa kebocoran)
| Split | Video | Gambar | Male | Female |
| --- | --- | --- | --- | --- |
| Train | IMG_4665, 4668, 4670, 4671, 4672, 4673, 4675, 4676, 4678, 4679, 4681, 4682 | 326 | 804 | 459 |
| Val | IMG_4667, 4674, 4677 | 48 | 116 | 42 |
| Test | IMG_4669, 4680 | 43 | 70 | 59 |

Setiap video hanya berada di satu split. Set test memuat 19 gambar tanpa anotasi (gambar latar).

## Kondisi
Lampu merah dan hijau, kepadatan rendah sampai tinggi, jarak dan sudut kamera berbeda, malam berbeda.

## Keterbatasan
- Di bawah minimum 1.000 gambar dan set test 150 gambar.
- Satu lokasi, satu jenis perangkat.
- Male sekitar 1,8 kali lebih banyak daripada Female.
- Orang yang terlalu gelap atau terang tidak dianotasi.

## Aturan anotasi
Lihat annotation_rule.md.
