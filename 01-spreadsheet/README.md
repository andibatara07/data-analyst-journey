# Modul 1: Spreadsheet untuk Analisis

## Tujuan

Modul ini mendokumentasikan penerapan spreadsheet sebagai alat analisis data, mulai dari pemeriksaan kualitas data (*data cleaning*), pengolahan data menggunakan rumus Excel dan Power Query, hingga penyusunan ringkasan analisis menggunakan PivotTable.

Proyek ini menggunakan dataset penjualan untuk mengidentifikasi pola transaksi, kinerja penjualan, profitabilitas, serta hubungan antara pemberian diskon dan hasil penjualan.

## Isi Folder

- `lembar-maret.xlsx`: Praktik analisis data satu bulan menggunakan rumus Excel, termasuk pemeriksaan kualitas data dan perhitungan metrik penjualan.
- `analisis-penjualan-2025.xlsx`: Analisis data penjualan selama 12 bulan menggunakan Power Query dan PivotTable.
- `query-transaksi.m.txt`: Salinan kode Power Query yang digunakan dalam proses transformasi dan pengolahan data.
- `catatan-kerja.md`: Dokumentasi proses audit, asumsi, temuan analisis, dan keterbatasan data.
- `ujian-mandiri.md`: Dokumentasi jawaban dan hasil pengerjaan ujian mandiri Modul 1.
- `data/buat_dataset.py`: Skrip Python untuk menghasilkan dataset latihan. Data mentah tidak disertakan dalam repository.

## Cara Mereproduksi

1. Siapkan data mentah pada direktori `data/raw/`, baik melalui dataset yang disediakan maupun dengan menjalankan `buat_dataset.py`.
2. Buka berkas `analisis-penjualan-2025.xlsx`.
3. Sesuaikan jalur folder sumber pada query transaksi di Power Query. Jalur sumber yang tersimpan merupakan jalur absolut pada komputer pembuat.
4. Pilih **Data > Refresh All** untuk memperbarui hasil pengolahan dan PivotTable.

## Temuan Utama

Audit awal terhadap dataset menemukan 156 baris data mentah dan indikasi duplikasi pada kolom `ID_Transaksi`, sehingga pemeriksaan kualitas data diperlukan sebelum analisis dilakukan.

Pada ringkasan bulanan, Januari 2026 tercatat memiliki 150 transaksi dengan total revenue sebesar Rp34.174.950 dan total profit sebesar Rp8.362.950.

Analisis profitabilitas juga mencakup identifikasi transaksi merugi, perhitungan margin, serta tingkat transaksi merugi (*loss transaction rate*).

Analisis diskon menunjukkan bahwa hubungan antara besaran diskon dan profitabilitas perlu dilihat bersama metrik lainnya, bukan hanya berdasarkan rata-rata diskon. Hasil analisis lebih lanjut didokumentasikan dalam `catatan-kerja.md`.

## Keterbatasan

Dataset yang digunakan merupakan data rekaan untuk keperluan latihan analisis. Cakupan analisis terbatas pada periode satu tahun dan tidak dapat digunakan untuk menggambarkan kondisi bisnis sebenarnya.

Selain itu, dataset tidak mencatat alasan pemberian diskon maupun konteks keputusan bisnis di balik setiap transaksi. Oleh karena itu, analisis hanya dapat mengidentifikasi pola dan hubungan antarvariabel, bukan memastikan hubungan sebab-akibat.