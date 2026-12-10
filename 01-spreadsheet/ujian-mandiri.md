# Jawaban Ujian Mandiri Modul 1

## Jawaban 1. Perbedaan Rumus Excel dan Power Query

Rumus Excel dan Power Query merupakan dua pendekatan yang dapat digunakan untuk mengolah data, tetapi memiliki karakteristik dan tujuan penggunaan yang berbeda.

**1. Rumus Excel (Pekan 2)**

Rumus Excel digunakan untuk melakukan perhitungan, manipulasi, dan analisis data secara langsung pada worksheet.

Dalam praktiknya, saya menggunakan rumus seperti `SUMIFS`, `COUNTIFS`, `XLOOKUP`, dan `IF` untuk menghitung metrik, mencari data berdasarkan kriteria, serta mengidentifikasi kondisi tertentu.

Rumus Excel lebih sesuai digunakan ketika:

- Analisis membutuhkan perhitungan langsung pada data.
- Dataset relatif sederhana dan tidak memerlukan transformasi yang kompleks.
- Hasil perhitungan perlu diperbarui secara dinamis berdasarkan perubahan nilai atau kriteria.
- Saya membutuhkan fleksibilitas untuk melakukan eksplorasi dan pengujian hipotesis sederhana.

**2. Power Query (Pekan 3)**

Power Query digunakan untuk mengambil, membersihkan, menggabungkan, dan mentransformasikan data melalui serangkaian langkah yang dapat disimpan dan dijalankan kembali.

Dalam praktiknya, saya menggunakan Power Query untuk menggabungkan data transaksi dari beberapa periode, melakukan pemeriksaan dan transformasi kolom, serta menyiapkan dataset sebelum dianalisis menggunakan PivotTable.

Power Query lebih sesuai digunakan ketika:

- Data berasal dari beberapa file atau sumber berbeda.
- Proses pembersihan dan transformasi perlu dilakukan secara berulang.
- Dataset memiliki struktur yang membutuhkan pengolahan sebelum dianalisis.
- Saya ingin membuat proses pengolahan yang konsisten dan dapat direproduksi melalui fitur *Refresh*.

**Kesimpulan**

Saya memilih rumus Excel untuk kebutuhan perhitungan dan analisis langsung, sedangkan Power Query untuk proses pengambilan, pembersihan, dan transformasi data yang berulang.

Keduanya tidak saling menggantikan. Dalam pekerjaan analisis data, saya dapat mengombinasikan keduanya sesuai kebutuhan.

## Jawaban 2. Memahami Fungsi SUMIFS

Rumus:

```excel
=SUMIFS(tbl[Revenue],tbl[Kota],"Maros",tbl[Kategori],"ATK")
```

Rumus tersebut digunakan untuk menjumlahkan nilai `Revenue` berdasarkan dua kriteria, yaitu transaksi yang berasal dari Kota Maros dan memiliki Kategori ATK.

Fungsi `SUMIFS` memiliki struktur argumen sebagai berikut:

```excel
=SUMIFS(sum_range,criteria_range1,criteria1,[criteria_range2,criteria2],...)
```

Penjelasan setiap argumen:

| Argumen | Fungsi |
|---|---|
| `tbl[Revenue]` | Kolom yang nilainya akan dijumlahkan. |
| `tbl[Kota]` | Kolom yang digunakan untuk pemeriksaan kriteria pertama. |
| `"Maros"` | Kriteria pertama, yaitu hanya mengambil baris dengan kota Maros. |
| `tbl[Kategori]` | Kolom yang digunakan untuk pemeriksaan kriteria kedua. |
| `"ATK"` | Kriteria kedua, yaitu hanya mengambil baris dengan kategori ATK. |

Kedua kriteria tersebut diterapkan secara bersamaan menggunakan logika AND. Artinya, hanya transaksi yang memenuhi kedua kondisi yang akan dijumlahkan.

**Bagaimana jika urutannya ditukar?**

Urutan pasangan `criteria_range` dan `criteria` dapat ditukar selama keduanya tetap berpasangan dengan benar.

Contohnya:

```excel
=SUMIFS(tbl[Revenue],tbl[Kategori],"ATK",tbl[Kota],"Maros")
```

Rumus tersebut tetap menghasilkan nilai yang sama karena kedua kriteria tetap diterapkan secara bersamaan.

Namun, posisi `sum_range` harus tetap berada pada argumen pertama. Selain itu, setiap `criteria_range` harus memiliki ukuran yang sesuai dengan `sum_range`.

## Jawaban 3. Memahami Merge dengan Left Outer dan Inner Join

Dalam proses penggabungan tabel (*merge*) menggunakan Power Query, pemilihan jenis join menentukan baris mana yang dipertahankan berdasarkan kecocokan nilai pada kolom penghubung.

**1. Left Outer Join**

Left Outer digunakan untuk mempertahankan seluruh baris dari tabel utama (*left table*) dan mengambil data yang cocok dari tabel kedua (*right table*).

Dalam praktik analisis penjualan, pendekatan ini berguna ketika saya ingin mempertahankan seluruh transaksi, kemudian menambahkan informasi pendukung seperti nama produk, kategori, atau atribut lainnya dari tabel referensi.

Apabila suatu transaksi tidak memiliki pasangan pada tabel kedua, baris transaksi tetap dipertahankan, tetapi kolom hasil penggabungan akan berisi nilai `null`.

**2. Inner Join**

Inner Join hanya mempertahankan baris yang memiliki pasangan pada kedua tabel.

Risiko penggunaan Inner Join adalah hilangnya baris dari tabel utama yang tidak memiliki pasangan pada tabel referensi.

Sebagai contoh, apabila terdapat transaksi dengan kode produk yang tidak ditemukan pada tabel produk, transaksi tersebut akan dihilangkan dari hasil penggabungan.

Hal ini dapat menyebabkan jumlah transaksi dan nilai revenue dalam hasil analisis menjadi lebih kecil dibandingkan data sumber.

**Kesimpulan**

Saya memilih Left Outer Join ketika tabel utama harus dipertahankan secara utuh, terutama dalam proses penggabungan data transaksi dengan tabel referensi.

Inner Join digunakan apabila kebutuhan analisis memang mengharuskan hanya data yang memiliki pasangan pada kedua tabel.

## Jawaban 4. Pentingnya Menjaga Data Mentah

Data mentah (*raw data*) merupakan sumber awal yang menjadi dasar seluruh proses pengolahan dan analisis. Oleh karena itu, data mentah tidak boleh diubah secara langsung.

Mengubah data mentah tanpa dokumentasi dapat menghilangkan informasi awal, menyulitkan penelusuran kesalahan, dan mengurangi kemampuan untuk mereproduksi hasil analisis.

Dalam praktik saya, prinsip tersebut diterapkan melalui beberapa langkah:

1. Menyimpan data mentah secara terpisah dari hasil pengolahan.
2. Menggunakan Power Query untuk melakukan transformasi tanpa mengubah sumber data.
3. Mendokumentasikan proses pembersihan, asumsi, dan perubahan yang dilakukan.
4. Menyimpan hasil analisis dalam workbook terpisah.

Dengan pendekatan tersebut, apabila ditemukan kesalahan dalam proses pengolahan, saya dapat kembali memeriksa data sumber dan mengulangi proses transformasi tanpa kehilangan kondisi awal dataset.

Prinsip ini juga membantu menjaga transparansi dan konsistensi hasil analisis.

## Jawaban 5. Revenue Naik 10%, tetapi Profit Turun 53%

Kondisi tersebut menunjukkan bahwa peningkatan pendapatan tidak selalu diikuti oleh peningkatan keuntungan.

Revenue merupakan total pendapatan dari penjualan, sedangkan profit merupakan keuntungan setelah memperhitungkan biaya yang relevan.

Secara sederhana:

```plaintext
Profit = Revenue - Total Biaya
```

Apabila revenue meningkat sebesar 10%, tetapi profit turun sebesar 53%, terdapat indikasi bahwa biaya atau komponen pengurang keuntungan meningkat secara signifikan dibandingkan periode sebelumnya.

Beberapa kemungkinan mekanismenya antara lain:

- **Peningkatan biaya:** Biaya pengadaan produk, operasional, atau komponen lainnya meningkat lebih cepat daripada revenue.
- **Perubahan komposisi penjualan:** Produk dengan margin keuntungan rendah memiliki kontribusi penjualan yang lebih besar.
- **Pemberian diskon:** Peningkatan diskon dapat mengurangi keuntungan yang diperoleh dari setiap transaksi.
- **Penurunan margin:** Pendapatan meningkat, tetapi keuntungan yang dihasilkan dari setiap rupiah penjualan semakin kecil.

**Hal yang tidak dapat saya simpulkan**

Saya tidak dapat menyimpulkan bahwa peningkatan diskon merupakan penyebab langsung turunnya profit sebesar 53%.

Meskipun diskon dapat memengaruhi profitabilitas, data tersebut belum cukup untuk memastikan hubungan sebab-akibat. Diperlukan informasi tambahan mengenai struktur biaya, harga pokok produk, komposisi penjualan, dan kebijakan pemberian diskon.

## Jawaban 6. Troubleshooting Power Query Refresh All

Apabila rekan kerja menerima workbook yang saya buat, tetapi mengalami kegagalan ketika menjalankan *Refresh All*, terdapat beberapa hal pertama yang perlu saya periksa.

**1. Jalur Sumber Data (Source Path)**

Saya akan memeriksa apakah jalur folder atau file sumber yang tersimpan dalam Power Query masih sesuai dengan lokasi data pada komputer rekan kerja.

Power Query dapat menyimpan jalur absolut yang merujuk pada direktori komputer pembuat workbook. Ketika workbook dibuka pada komputer lain, jalur tersebut mungkin tidak lagi ditemukan.

**2. Ketersediaan dan Struktur Data Sumber**

Saya akan memastikan bahwa file sumber tersedia dan dapat diakses.

Selain itu, saya akan memeriksa apakah nama file, nama sheet, nama tabel, dan struktur kolom masih sesuai dengan yang digunakan dalam query.

Perubahan struktur data sumber dapat menyebabkan tahapan transformasi berikutnya mengalami kesalahan.

**3. Konfigurasi Query dan Hak Akses**

Saya akan memeriksa pengaturan koneksi, konfigurasi sumber data, serta hak akses terhadap lokasi penyimpanan data.

Apabila sumber data berada pada folder atau direktori yang memerlukan izin khusus, rekan kerja harus memiliki akses yang sesuai.

Saya juga akan memeriksa pesan kesalahan pada Power Query untuk mengidentifikasi tahapan transformasi yang menyebabkan kegagalan.

**Kesimpulan**

Ketiga pemeriksaan tersebut merupakan langkah awal untuk mengidentifikasi apakah kegagalan *Refresh All* disebabkan oleh jalur sumber data, perubahan struktur dataset, atau konfigurasi akses dan koneksi.

Dengan demikian, workbook analisis tidak hanya harus menghasilkan output yang benar pada komputer pembuatnya, tetapi juga perlu memiliki proses pengolahan yang dapat dijalankan kembali oleh pengguna lain.