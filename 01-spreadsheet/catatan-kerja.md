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

Flashdisk 32GB dan Tinta Printer Hitam memiliki kontribusi revenue yang hampir sama, masing-masing sebesar **17,5%**, dengan selisih nominal hanya **Rp1.750**. Keduanya disusul oleh Headset dengan kontribusi sebesar **14,9%**.

Secara keseluruhan, tiga produk teratas menyumbang **49,9% dari total revenue**.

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

## 4. Keterbatasan Analisis

1. **Cakupan waktu:** Data hanya mencakup satu bulan dan merupakan data rekaan. Oleh karena itu, pola yang ditemukan belum dapat dianggap mewakili kondisi penjualan sepanjang tahun.
2. **Preferensi metode pembayaran:** Selisih jumlah transaksi antar-metode pembayaran relatif kecil, yaitu QRIS sebanyak 53 transaksi, Transfer 52 transaksi, dan Tunai 48 transaksi. Perbedaan ini belum cukup kuat untuk menyimpulkan adanya preferensi pelanggan terhadap metode pembayaran tertentu.