# Catatan Kerja Modul 1: Lembar Maret

**Proyek:** Analisis Penjualan Dummy Claude  
**Data:** 156 baris mentah  
**Tanggal:** 10 Desember 2026

## 1. Temuan Audit

- **ID_Transaksi:** Ditemukan data ganda (duplikat).
- **Kota:** Terdapat entri yang bermasalah. Beberapa baris `Maros` dan `Makassar` memiliki spasi di depan dan belakang. Selain itu, `Pare Pare` dan `Parepare` terhitung sebagai dua entri berbeda.
- **Kode_Produk:** Terdapat 16 entri unik, padahal seharusnya hanya 12. Empat entri berlebih disebabkan oleh spasi di akhir kode.
- **Diskon_Persen:** Terdapat 5 sel kosong.
- **Metode_Bayar:** Terdapat 2 sel kosong.

## 2. Langkah Pembersihan

| Kolom | Tindakan Pembersihan |
|---|---|
| `ID_Transaksi` | Menghapus baris duplikat. |
| `Kota` | Menyeragamkan penulisan entri dan menghapus spasi yang tidak diperlukan. |
| `Kode_Produk` | Menyeragamkan penulisan entri dan menghapus spasi yang tidak diperlukan. |
| `Diskon_Persen` | Mengisi sel kosong dengan nilai `0`. |
| `Metode_Bayar` | Mengisi sel kosong dengan label `Tidak Tercatat`. |

Untuk menjaga data mentah tetap tersedia, setiap kolom yang dibersihkan dibuatkan kolom baru:

| Kolom Asli | Kolom Hasil Pembersihan |
|---|---|
| `Kota` | `Kota_Bersih` |
| `Kode_Produk` | `Kode_Bersih` |
| `Diskon_Persen` | `Diskon_Bersih` |
| `Metode_Bayar` | `Metode_Bersih` |

## 3. Temuan Analisis

### 3.1. Kontribusi Revenue per Produk

Flashdisk 32GB memiliki kontribusi revenue terbesar sebesar **18,6%**, disusul Headset sebesar **17,3%**, dan Kertas A4 sebesar **13,6%**.

Secara keseluruhan:
- Tiga produk teratas menyumbang **49,5% dari total revenue**.
- Enam produk teratas menyumbang **85,7% dari total revenue**.

Temuan ini menunjukkan bahwa sebagian besar revenue terkonsentrasi pada sejumlah produk tertentu.

### 3.2. Perbandingan Kinerja Kategori Produk

| Kategori | Jumlah Transaksi | Revenue | Profit | Margin |
|---|---:|---:|---:|---:|
| ATK | 68 | Rp9.548.650 | Rp2.116.650 | 22,17% |
| Aksesori Komputer | 41 | Rp10.843.350 | Rp2.733.350 | 25,21% |
| Elektronik | 46 | Rp14.849.500 | Rp3.904.500 | 26,29% |

ATK memiliki jumlah transaksi terbanyak, yaitu 68 transaksi. Namun, kategori ini menghasilkan revenue paling kecil, yakni Rp9.548.650, serta margin terendah sebesar 22,17%.

Sebaliknya, Elektronik hanya mencatatkan 46 transaksi, tetapi menghasilkan revenue dan profit terbesar, masing-masing sebesar Rp14.849.500 dan Rp3.904.500. Kategori ini juga memiliki margin tertinggi, yaitu 26,29%.

### 3.3. Tren Revenue berdasarkan Hari

- **Sabtu:** Rp7.320.900 (tertinggi).
- **Jumat:** Rp7.119.100.
- **Rabu:** Rp3.277.200 (terendah).

Sabtu dan Jumat mencatatkan revenue tertinggi, sedangkan Rabu menjadi hari dengan revenue terendah.

Namun, analisis ini hanya mencakup satu bulan sehingga belum cukup untuk menyimpulkan adanya pola penjualan berdasarkan hari yang berlaku secara konsisten.

Perlu diperhatikan pula bahwa pembagian minggu pada Maret tidak seluruhnya memiliki rentang hari yang sama. Minggu ke-9 dan ke-14 hanya mencakup sebagian hari, yaitu 1–2 Maret dan 31 Maret. Oleh karena itu, perbandingan dengan minggu penuh perlu dilakukan secara hati-hati.

### 3.4. Perbandingan Kinerja Penjualan September–Oktober

Perbandingan September dan Oktober menunjukkan adanya peningkatan aktivitas transaksi, tetapi tidak diikuti peningkatan profitabilitas.

| Indikator | September | Oktober | Perubahan |
|---|---:|---:|---:|
| Jumlah Transaksi | 170 | 235 | +38% |
| Revenue | Rp46.565.100 | Rp51.338.400 | +10% |
| Profit | Rp11.403.100 | Rp5.383.400 | -53% |
| Rata-rata Diskon | 2,9% | 19,3% | +16,4 poin persentase |
| Margin | 24,5% | 10,5% | -14 poin persentase |
| Revenue per Transaksi | Rp273.900 | Rp218.500 | -20% |
| Transaksi Merugi | 0 | 47 | +47 transaksi |

Peningkatan jumlah transaksi sebesar 38% dan revenue sebesar 10% tidak sejalan dengan kinerja profitabilitas. Profit justru turun sebesar 53%, disertai penurunan margin dari 24,5% menjadi 10,5%.

Pada periode yang sama, rata-rata diskon meningkat dari 2,9% menjadi 19,3%. Revenue per transaksi juga turun sekitar 20%, dari Rp273.900 menjadi Rp218.500. Selain itu, Oktober mencatatkan 47 transaksi merugi, sedangkan September tidak memiliki transaksi merugi.

Temuan ini menunjukkan adanya kondisi ketika peningkatan volume transaksi tidak menghasilkan peningkatan profit yang sebanding.

Namun, data hanya menunjukkan bahwa lonjakan transaksi **terjadi bersamaan dengan peningkatan diskon dan penurunan profitabilitas**. Data belum membuktikan bahwa diskon merupakan penyebab kenaikan transaksi ataupun penurunan profit. Data juga tidak menjelaskan apakah transaksi akan tetap meningkat tanpa pemberian diskon.

Untuk menguji hubungan tersebut, diperlukan data tambahan, seperti jenis kampanye promosi, biaya promosi, serta informasi mengenai transaksi yang memperoleh diskon dan yang tidak memperoleh diskon.

## 4. Asumsi Pengolahan Data

Beberapa asumsi digunakan selama proses pembersihan dan pengolahan data:

1. **Diskon kosong:** Sel kosong pada `Diskon_Persen` dianggap sebagai transaksi tanpa diskon dan diisi dengan nilai `0`.
2. **Metode pembayaran kosong:** Sel kosong pada `Metode_Bayar` tidak diasumsikan sebagai metode pembayaran tertentu, melainkan diberi label `Tidak Tercatat`.
3. **Identifikasi duplikat:** Duplikasi transaksi ditentukan berdasarkan kesamaan nilai `ID_Transaksi`. Baris dengan ID transaksi yang sama diperlakukan sebagai duplikat.
4. **Standardisasi teks:** Perbedaan penulisan yang disebabkan oleh spasi dan variasi format nama dianggap sebagai ketidakkonsistenan data, bukan sebagai entitas yang berbeda.

## 5. Keterbatasan Analisis

1. **Cakupan waktu:** Data hanya mencakup periode tertentu dan merupakan data rekaan. Oleh karena itu, pola yang ditemukan belum dapat dianggap mewakili kondisi penjualan sepanjang tahun atau kondisi bisnis nyata.
2. **Preferensi metode pembayaran:** Selisih jumlah transaksi antar-metode pembayaran relatif kecil, yaitu QRIS sebanyak 53 transaksi, Transfer 52 transaksi, dan Tunai 48 transaksi. Perbedaan ini belum cukup kuat untuk menyimpulkan adanya preferensi pelanggan terhadap metode pembayaran tertentu.
3. **Analisis tren harian:** Analisis hanya mencakup satu bulan sehingga belum cukup untuk menyimpulkan pola penjualan berdasarkan hari secara konsisten.
4. **Perbandingan mingguan:** Pembagian minggu pada Maret tidak seluruhnya memiliki rentang hari yang sama. Minggu ke-9 dan ke-14 hanya mencakup sebagian hari sehingga perbandingan dengan minggu penuh perlu dilakukan secara hati-hati.
5. **Hubungan diskon dan profitabilitas:** Peningkatan diskon yang terjadi bersamaan dengan kenaikan transaksi dan penurunan profit belum membuktikan hubungan sebab-akibat. Diperlukan data tambahan mengenai kampanye, biaya promosi, serta karakteristik transaksi untuk menguji hubungan tersebut.
6. **Keterbatasan data rekaan:** Seluruh temuan merupakan hasil simulasi berdasarkan data dummy sehingga tidak dapat digunakan sebagai bukti kondisi operasional bisnis yang sebenarnya.