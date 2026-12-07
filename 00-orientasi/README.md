# Modul 0: Orientasi

# Learning Progress Log
## Data Analyst Learning Journey

Dokumen ini merupakan catatan perkembangan pembelajaran dalam mempersiapkan diri menjadi seorang **Data Analyst**. Seluruh materi yang tercantum merupakan materi yang telah dipelajari, dipahami, dan dipraktikkan secara mandiri.

### Tujuan Dokumentasi

- Mencatat materi dan keterampilan yang telah dipelajari.
- Mendokumentasikan praktik dan eksperimen teknis.
- Mengukur perkembangan kompetensi secara bertahap.
- Menjadi referensi untuk mengulang materi yang telah dipelajari.
- Menjadi dasar dalam menentukan materi pembelajaran berikutnya.

---

# 1. Development Environment Setup

## 1.1 Akun dan Perangkat Lunak

Saya telah menyelesaikan persiapan lingkungan pengembangan (*development environment*) dengan konfigurasi sebagai berikut:

| Komponen | Keterangan |
|---|---|
| GitHub Username | `andibatara07` |
| Version Control | Git |
| Remote Repository | GitHub |
| Terminal | Git Bash |
| Code Editor | Visual Studio Code |
| Default Terminal VS Code | Git Bash |
| Operating System | Windows |

Seluruh perangkat lunak telah berhasil diinstal dan dikonfigurasi sehingga dapat digunakan untuk mendukung proses pembelajaran dan pengembangan proyek.

## 1.2 Pengenalan Shell

Saya telah menyelesaikan video pembelajaran **[Missing Semester: Course Overview and the Shell](https://missing.csail.mit.edu/)**.

Dari materi tersebut, saya telah memahami konsep dasar mengenai cara kerja Shell, interaksi antara pengguna dengan sistem operasi melalui terminal, serta penggunaan perintah untuk mengelola berkas dan direktori.

---

# 2. Bash and Shell Fundamentals

## 2.1 Perintah Dasar Bash

Saya telah mempelajari dan mempraktikkan sejumlah perintah dasar Bash untuk mengelola direktori, berkas, serta menampilkan informasi melalui terminal.

| Perintah | Fungsi |
|---|---|
| `pwd` | Menampilkan lokasi direktori saat ini (*present working directory*). |
| `cd` | Berpindah ke direktori lain. |
| `cd ..` | Berpindah ke direktori induk (*parent directory*). |
| `cd .` | Tetap berada pada direktori saat ini. |
| `cd -` | Kembali ke direktori sebelumnya. |
| `cd ~` | Berpindah ke direktori Home pengguna. |
| `ls` | Menampilkan daftar isi direktori. |
| `touch` | Membuat berkas baru atau memperbarui timestamp berkas. |
| `mkdir` | Membuat direktori baru. |
| `cat` | Menampilkan atau menggabungkan isi berkas. |
| `echo` | Menampilkan teks atau nilai ke standard output. |
| `mv` | Memindahkan atau mengubah nama berkas maupun direktori. |
| `cp` | Menyalin berkas maupun direktori. |
| `rm` | Menghapus berkas atau direktori. |
| `rmdir` | Menghapus direktori kosong. |

Saya juga telah memahami penggunaan opsi rekursif `-r` pada perintah seperti `cp` dan `rm` untuk memproses direktori beserta isinya.

## 2.2 Standard Streams

Saya telah memahami konsep dasar tiga standard streams yang digunakan oleh Shell:

| Stream | Nomor | Fungsi |
|---|---:|---|
| STDIN | `0` | Sumber masukan bagi suatu perintah. |
| STDOUT | `1` | Keluaran standar dari suatu perintah. |
| STDERR | `2` | Keluaran yang digunakan untuk menampilkan pesan kesalahan. |

Ketiga stream tersebut merupakan dasar dalam memahami bagaimana suatu perintah menerima input dan menghasilkan output.

## 2.3 Input and Output Redirection

Saya telah memahami konsep pengalihan input dan output menggunakan operator redirection.

| Operator | Fungsi |
|---|---|
| `<` | Mengalihkan isi berkas atau sumber lain menjadi input suatu perintah. |
| `>` | Mengalihkan output ke berkas dan mengganti isi sebelumnya (*overwrite*). |
| `>>` | Menambahkan output ke bagian akhir berkas tanpa menghapus isi sebelumnya (*append*). |
| `\|` | Menghubungkan output suatu perintah sebagai input bagi perintah berikutnya (*pipeline*). |

Saya telah mempraktikkan penggunaan redirection dan pipeline untuk memproses data melalui beberapa perintah Bash.

Contoh penggunaan pipeline:

```bash
cat ls.txt | wc -w
```

Dibandingkan dengan:

```bash
wc -w < ls.txt
```

Kedua perintah tersebut menghasilkan jumlah kata yang sama, tetapi menggunakan mekanisme input yang berbeda.

Saya juga telah memahami bahwa pipeline memungkinkan beberapa perintah dikombinasikan menjadi satu rangkaian pemrosesan data.

## 2.4 Path Management

Saya telah memahami perbedaan antara dua jenis path:

- **Absolute Path:** Alamat lengkap suatu berkas atau direktori yang dimulai dari direktori root.
- **Relative Path:** Alamat berkas atau direktori berdasarkan lokasi direktori saat ini.

Pemahaman ini membantu saya menavigasi struktur direktori dan menjalankan perintah dengan lebih efektif.

## 2.5 File Permissions

Saya telah mempelajari konsep dasar permission pada sistem berbasis Unix/Linux, khususnya tiga jenis izin akses:

| Permission | Simbol | Fungsi |
|---|---|---|
| Read | `r` | Memberikan izin untuk membaca berkas atau melihat isi direktori. |
| Write | `w` | Memberikan izin untuk mengubah berkas atau isi direktori. |
| Execute | `x` | Memberikan izin untuk menjalankan berkas atau mengakses direktori. |

## 2.6 Root and Sudo

Saya telah memahami konsep dasar `root` sebagai pengguna dengan hak akses tertinggi dalam sistem operasi berbasis Unix/Linux, serta `sudo` sebagai mekanisme untuk menjalankan perintah dengan hak akses administratif.

Saya memahami bahwa konsep tersebut tidak diterapkan dengan cara yang sama pada lingkungan Windows yang saya gunakan saat ini.

---

# 3. Git and Version Control

## 3.1 Pengenalan Version Control

Saya telah membaca bagian *Version Control* dari buku **Pro Git** dan memahami konsep dasar pengelolaan versi dalam pengembangan perangkat lunak.

Materi yang telah dipelajari meliputi:

- Sejarah dan perkembangan Git.
- Pengertian Version Control System (VCS).
- Perbedaan Centralized Version Control System (CVCS) dan Distributed Version Control System (DVCS).
- Perbedaan Git dengan sistem version control lainnya.
- Peran Git dalam mencatat perubahan proyek.

Saya memahami bahwa Version Control sangat penting untuk menjaga riwayat perubahan, mempermudah kolaborasi, serta meningkatkan efektivitas dan efisiensi pengelolaan proyek, baik secara individu maupun bersama tim.

## 3.2 Tiga Tahapan Utama Git

Saya telah memahami tiga tahapan utama dalam alur kerja Git:

| Tahapan | Lokasi | Penjelasan |
|---|---|---|
| Modified | Working Directory | Berkas telah mengalami perubahan, tetapi belum dimasukkan ke staging area. |
| Staged | Staging Area | Perubahan telah dipersiapkan untuk dimasukkan ke dalam commit berikutnya. |
| Committed | Git Repository | Perubahan telah disimpan sebagai bagian dari riwayat repository. |

Pemahaman ini menjadi dasar dalam menggunakan Git untuk mengelola perubahan proyek.

## 3.3 Konfigurasi Git

Saya telah melakukan konfigurasi Git pada perangkat lokal, termasuk pengaturan identitas pengguna dan preferensi repository.

Pemeriksaan konfigurasi dilakukan menggunakan:

```bash
git config --list
```

Saya juga telah memahami bahwa konfigurasi Git dapat diterapkan pada beberapa tingkat, seperti:

- **System:** Berlaku untuk seluruh pengguna pada sistem.
- **Global:** Berlaku untuk seluruh repository milik pengguna.
- **Local:** Berlaku khusus untuk repository yang sedang digunakan.

Untuk mengatur nama branch utama secara default, saya menggunakan konfigurasi `init.defaultBranch`.

Saya telah menetapkan `main` sebagai nama branch utama untuk repository pembelajaran.

## 3.4 Inisialisasi Repository dan Commit Pertama

Saya telah berhasil membuat Git Repository pertama melalui terminal menggunakan perintah:

```bash
git init
```

Selanjutnya, saya membuat berkas `README.md` sebagai dokumentasi awal repository.

Saya telah mempraktikkan proses commit pertama dengan perintah:

```bash
git add README.md
git commit -m "Tambah README awal"
```

Setelah commit pertama, saya melakukan perubahan terhadap `README.md` sebanyak dua kali dan menyimpan perubahan tersebut melalui commit berikutnya.

Saya juga telah mempraktikkan proses pembatalan perubahan menggunakan:

```bash
git restore --staged README.md
```

Perintah tersebut digunakan untuk mengeluarkan berkas dari staging area tanpa menghapus perubahan pada working directory.

Sementara itu:

```bash
git restore README.md
```

Digunakan untuk membatalkan perubahan pada working directory dengan mengembalikan isi berkas ke kondisi pada commit terakhir.

Dalam proses pembelajaran, saya membiasakan diri memeriksa kondisi repository menggunakan:

```bash
git status
git log --oneline
```

## 3.5 Menghubungkan Repository Lokal dengan GitHub

Saya telah berhasil menghubungkan repository lokal dengan repository GitHub.

Proses konfigurasi remote dilakukan menggunakan:

```bash
git remote add origin <repository-url>
```

Saya kemudian memeriksa konfigurasi remote:

```bash
git remote -v
```

Mengubah nama branch utama menjadi `main`:

```bash
git branch -M main
```

Terakhir, saya melakukan push pertama ke GitHub:

```bash
git push -u origin main
```

Proses tersebut berhasil dan branch lokal `main` telah terhubung dengan branch `main` pada repository GitHub.

## 3.6 Branching, Merging, and Deleting Branch

Saya telah memahami dan mempraktikkan konsep branching dalam Git, termasuk membuat branch baru, berpindah antarbranch, menggabungkan branch, dan menghapus branch.

### Membuat branch baru

```bash
git switch -c latihan-branch
```

### Membuat perubahan pada branch

```bash
echo "Catatan percobaan" > percobaan.txt
git add percobaan.txt
git commit -m "Tambah file percobaan di branch latihan"
```

### Memeriksa daftar branch

```bash
git branch
```

### Berpindah ke branch utama

```bash
git switch main
```

### Menggabungkan branch

```bash
git merge latihan-branch
```

Saya juga sempat melakukan kesalahan penulisan nama branch saat menjalankan perintah merge, kemudian memperbaikinya dengan nama branch yang benar.

Proses merge berhasil menggunakan metode *fast-forward*.

### Menghapus branch

```bash
git branch -d latihan-branch
```

Setelah proses merge dan penghapusan branch selesai, saya melakukan push untuk menyinkronkan perubahan ke repository GitHub:

```bash
git push
```

## 3.7 Cloning Repository

Saya telah mempraktikkan proses cloning repository dari GitHub ke perangkat lokal.

Perintah yang digunakan:

```bash
git clone <repository-url> latihan-clone
```

Perintah tersebut berhasil membuat salinan repository dengan nama direktori `latihan-clone`.

Saya kemudian memeriksa hasil cloning menggunakan:

```bash
ls latihan-clone
```

Saya juga mempraktikkan penghapusan direktori hasil cloning menggunakan:

```bash
rm -r latihan-clone
```

Dalam proses tersebut, saya menemukan kendala karena beberapa berkas di dalam direktori `.git` memiliki atribut *write-protected*. Setelah memahami permasalahannya, saya menggunakan:

```bash
rm -rf latihan-clone
```

Perintah tersebut berhasil menghapus direktori beserta seluruh isinya secara rekursif tanpa meminta konfirmasi untuk setiap berkas.

## 3.8 Pull Request, Compare, and Merge

Saya telah menyelesaikan kursus interaktif **GitHub Skills**.

Melalui kursus tersebut, saya telah mempelajari dan memahami alur kerja kolaborasi di GitHub, khususnya:

- Membandingkan perubahan melalui fitur Compare.
- Membuat Pull Request (PR).
- Meninjau perubahan sebelum digabungkan.
- Melakukan Merge Pull Request.

Pemahaman ini menjadi dasar untuk berkolaborasi dalam pengembangan proyek menggunakan GitHub.

## 3.9 Membuat File .gitignore

Saya telah mempelajari fungsi dan cara membuat berkas `.gitignore`.

Berkas ini digunakan untuk menentukan berkas atau direktori yang tidak perlu dilacak oleh Git.

Saya membuat `.gitignore` pada repository pembelajaran dengan konfigurasi berikut:

```gitignore
# Data mentah (sampel kecil boleh, data besar atau sensitif jangan)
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

Konfigurasi tersebut bertujuan untuk menghindari masuknya data mentah berukuran besar, kredensial, informasi rahasia, serta berkas sementara dari sistem dan aplikasi editor ke dalam repository.

Saya memahami bahwa `.gitignore` hanya mengatur berkas yang belum dilacak oleh Git dan bukan mekanisme penghapusan informasi sensitif dari riwayat commit.

## 3.10 Penyempurnaan Repository Pertama

Saya telah menyelesaikan penyusunan struktur awal repository GitHub pertama saya.

Penyempurnaan yang telah dilakukan meliputi:

- Membuat dan memperbarui README.md.
- Menambahkan tujuan pembelajaran.
- Membuat struktur direktori berdasarkan modul pembelajaran.
- Menambahkan berkas `.gitignore`.
- Membuat jurnal pembelajaran mingguan.
- Melakukan commit dan push terhadap perubahan.
- Menghapus berkas percobaan yang tidak lagi diperlukan.

Saya telah memeriksa riwayat commit menggunakan:

```bash
git log --oneline
```

Repository telah berhasil disinkronkan dengan GitHub dan memiliki riwayat perubahan yang dapat ditelusuri.

---

# 4. Evaluasi Pembelajaran

Berdasarkan materi dan praktik yang telah diselesaikan, saya telah memperoleh pemahaman dasar mengenai:

1. Penggunaan terminal dan Bash untuk navigasi serta pengelolaan berkas.
2. Konsep standard streams, redirection, dan pipeline.
3. Struktur direktori, path, dan file permissions.
4. Konsep dasar Version Control System.
5. Penggunaan Git untuk mengelola perubahan proyek.
6. Penggunaan GitHub sebagai platform penyimpanan repository dan kolaborasi.
7. Workflow branching, merging, cloning, dan pull request.
8. Penggunaan `.gitignore` untuk mengelola berkas yang tidak perlu dilacak.

Saya juga telah berhasil membangun repository GitHub pertama sebagai tempat dokumentasi perjalanan pembelajaran Data Analyst.

---