
# Ujian Mandiri

# Soal Ujian Mandiri

### Soal 1

Gambarkan dari ingatan alur antara Working Directory, Staging Area, Git Repository (riwayat commit), dan GitHub. Kemudian, tuliskan perintah yang digunakan untuk memindahkan perubahan pada setiap tahap beserta alasan mengapa Staging Area diperlukan.

### Soal 2

Kamu melakukan perubahan terhadap tiga berkas, tetapi hanya ingin memasukkan satu berkas ke dalam commit. Bagaimana langkah yang harus dilakukan?

### Soal 3

Jelaskan fungsi setiap bagian dari perintah berikut:

```bash
git push -u origin main
```

### Soal 4

Mengapa `.gitignore` penting dalam proyek analisis data? Jelaskan pula batasan perlindungannya.

### Soal 5

Tuliskan tiga contoh pesan commit yang baik dan satu contoh pesan commit yang buruk. Kemudian, jelaskan alasan mengapa pesan tersebut termasuk baik atau buruk.

### Soal 6

Bayangkan seorang perekrut membuka repository GitHub milikmu selama 60 detik. Apa hal pertama yang kemungkinan akan dilihatnya? Apakah tampilan tersebut sudah memberikan kesan profesional dan sesuai dengan citra yang ingin kamu bangun?

---

# Jawaban Ujian Mandiri

## Jawaban 1. Alur Kerja Git

Working Directory merupakan direktori kerja lokal pada komputer tempat saya membuat, mengubah, dan mengelola berkas dalam sebuah proyek.

Staging Area merupakan area persiapan tempat saya memilih perubahan yang akan dimasukkan ke dalam commit. Area ini berfungsi sebagai ruang peninjauan sebelum perubahan disimpan ke dalam riwayat repository.

Git Repository merupakan tempat Git menyimpan riwayat perubahan proyek dalam bentuk commit. Riwayat tersebut dapat diperiksa menggunakan perintah `git log`.

Sementara itu, GitHub merupakan platform hosting repository Git yang memungkinkan proyek disimpan secara remote, dikelola, dan dikolaborasikan dengan pengguna lain. Git menggunakan pendekatan Distributed Version Control System (DVCS).

Alur perpindahan perubahan antartahap adalah sebagai berikut:

```text
Working Directory
       |
       | git add
       v
  Staging Area
       |
       | git commit
       v
 Git Repository
       |
       | git push
       v
     GitHub
```

Perintah yang digunakan pada setiap tahapan:

**1. Working Directory ke Staging Area**

```bash
git add NAMA_FILE
```

Perintah ini digunakan untuk memasukkan perubahan pada berkas tertentu ke dalam Staging Area.

**2. Staging Area ke Git Repository**

```bash
git commit -m "Pesan commit"
```

Perintah ini digunakan untuk menyimpan perubahan yang telah dipersiapkan dalam Staging Area ke dalam riwayat repository.

Opsi `-m` digunakan untuk memberikan pesan yang menjelaskan perubahan dalam commit tersebut.

**3. Git Repository ke GitHub**

```bash
git push
```

Perintah ini digunakan untuk mengirimkan commit lokal ke repository remote yang telah dikonfigurasi.

Staging Area penting karena memberikan kesempatan untuk memilih dan meninjau perubahan sebelum dimasukkan ke dalam commit. Dengan demikian, saya tidak harus memasukkan seluruh perubahan dalam Working Directory ke dalam satu commit.

Saya dapat memeriksa perubahan menggunakan:

```bash
git status
git diff
git diff --staged
```

`git status` digunakan untuk melihat kondisi berkas dalam repository, sedangkan `git diff` dan `git diff --staged` digunakan untuk memeriksa perubahan sebelum dan sesudah masuk ke Staging Area.

## Jawaban 2. Melakukan Commit terhadap Satu Berkas

Jika saya mengubah tiga berkas, tetapi hanya ingin memasukkan satu berkas ke dalam commit, saya cukup menambahkan berkas yang sudah siap di-commit ke Staging Area.

Misalnya, saya mengubah tiga berkas:

- `README.md`
- `notes.md`
- `analysis.py`

Namun, hanya `README.md` yang ingin saya commit.

Langkah pertama adalah memasukkan berkas tersebut ke Staging Area:

```bash
git add README.md
```

Selanjutnya, saya memeriksa kondisi repository:

```bash
git status
```

Setelah memastikan hanya `README.md` yang berada dalam Staging Area, saya melakukan commit:

```bash
git commit -m "Memperbarui dokumentasi README"
```

Dengan cara ini, hanya perubahan pada `README.md` yang dimasukkan ke dalam commit, sedangkan perubahan pada `notes.md` dan `analysis.py` tetap berada di Working Directory.

## Jawaban 3. Memahami Perintah git push -u origin main

Perintah:

```bash
git push -u origin main
```

Terdiri atas empat bagian:

| Bagian | Fungsi |
|---|---|
| `git push` | Mengirimkan commit dari repository lokal ke repository remote. |
| `-u` | Singkatan dari `--set-upstream`, digunakan untuk menetapkan upstream tracking branch. |
| `origin` | Nama atau alias remote repository yang menjadi tujuan pengiriman commit. |
| `main` | Nama branch lokal yang akan dikirimkan ke remote. |

Opsi `-u` memungkinkan Git menghubungkan branch lokal `main` dengan branch remote `main` pada `origin`.

Setelah hubungan tersebut terbentuk, saya dapat menggunakan:

```bash
git push
```

atau:

```bash
git pull
```

tanpa harus selalu menuliskan nama remote dan branch secara eksplisit, selama konfigurasi tracking branch tetap berlaku.

## Jawaban 4. Pentingnya File .gitignore

File `.gitignore` penting dalam proyek analisis data karena membantu mencegah berkas tertentu yang tidak perlu dilacak oleh Git masuk ke dalam repository.

Dalam proyek analisis data, terdapat berbagai jenis berkas yang sebaiknya tidak dipublikasikan, seperti:

- Dataset mentah berukuran besar.
- Dataset yang mengandung informasi pribadi atau sensitif.
- File konfigurasi yang berisi kredensial.
- API Key dan token autentikasi.
- File sementara dari aplikasi dan sistem operasi.
- Cache dan checkpoint dari proses analisis.

Sebagai contoh:

```gitignore
# Data mentah
data/raw/

# Kredensial dan rahasia
.env
*.key
credentials*.json

# Berkas sistem dan editor
.DS_Store
Thumbs.db
.vscode/
__pycache__/
.ipynb_checkpoints/
```

Namun, `.gitignore` memiliki batasan. File ini hanya mencegah Git melacak berkas yang belum masuk ke dalam tracking repository.

Jika suatu berkas sudah pernah di-commit, menambahkannya ke `.gitignore` tidak otomatis menghapusnya dari repository maupun riwayat commit.

Oleh karena itu, `.gitignore` bukan mekanisme enkripsi atau sistem keamanan yang menjamin kerahasiaan data.

## Jawaban 5. Pesan Commit yang Baik dan Buruk

Pesan commit sebaiknya menjelaskan perubahan yang dilakukan secara singkat, spesifik, dan mudah dipahami.

**Contoh pesan commit yang baik:**

```text
Menambahkan struktur folder untuk setiap modul pembelajaran
Memperbarui dokumentasi README pada bagian tujuan pembelajaran
Menambahkan konfigurasi .gitignore untuk mengabaikan dataset mentah
```

Ketiga pesan tersebut termasuk baik karena menjelaskan perubahan yang dilakukan sehingga riwayat proyek lebih mudah dipahami dan ditelusuri.

**Contoh pesan commit yang buruk:**

```text
Selesai
```

Pesan tersebut terlalu umum dan tidak memberikan informasi mengenai perubahan yang dilakukan.

Prinsip utama dalam membuat pesan commit adalah memberikan deskripsi yang jelas mengenai perubahan agar riwayat perkembangan proyek dapat dipahami oleh diri sendiri maupun orang lain.

Hal ini merupakan salah satu tujuan utama penggunaan Version Control.

## Jawaban 6. Kesan Repository di Mata Perekrut

Jika seorang perekrut membuka repository GitHub saya selama 60 detik, hal pertama yang kemungkinan dilihat adalah struktur repository, README, deskripsi proyek, dokumentasi, dan aktivitas commit.

Saya ingin repository tersebut memberikan kesan bahwa saya memiliki proses belajar yang serius, terstruktur, dan terdokumentasi dengan baik.

Repository bukan hanya tempat menyimpan kode, tetapi juga dapat menjadi representasi proses pembelajaran, kemampuan teknis, pola berpikir, dan konsistensi dalam mengembangkan kompetensi.

Dengan dokumentasi yang sistematis dan riwayat commit yang jelas, saya ingin menunjukkan bahwa proses belajar yang saya jalani bukan sekadar mengumpulkan materi, melainkan upaya memahami dan menerapkan ilmu secara bertahap.

Namun, saya juga menyadari bahwa dokumentasi pembelajaran saja belum cukup untuk membuktikan kompetensi sebagai Data Analyst. Oleh karena itu, saya perlu melengkapinya dengan proyek analisis data yang menunjukkan kemampuan teknis dan analitis secara nyata.

---

