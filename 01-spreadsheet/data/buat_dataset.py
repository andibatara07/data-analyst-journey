"""
Pembuat dataset latihan Modul 1 (Spreadsheet).
Data SINTETIS (rekaan) untuk toko fiktif "Toko Maju Jaya" (perlengkapan kantor).
Dijalankan dengan seed tetap, jadi hasilnya selalu sama.
Penggunaan:  python buat_dataset.py
Keluaran  :  folder 'dataset-modul1' berisi produk.csv, penjualan/ (12 file bulanan 2025),
             dan tambahan/penjualan-2026-01.csv (untuk uji refresh).
Catatan   :  data sengaja dibuat 'kotor' (penulisan tidak konsisten, duplikat, sel kosong)
             sebagai bahan latihan pembersihan data.
"""
import csv, os, random, calendar
from datetime import date

random.seed(2025)

PRODUK = [  # kode, nama, kategori, harga_jual, harga_modal, bobot_populer
    ("P01", "Kertas A4 80gr (rim)",   "ATK",               52000,  43000, 14),
    ("P02", "Pulpen Gel (lusin)",     "ATK",               28000,  20000,  8),
    ("P03", "Buku Tulis 38 lbr (pak)","ATK",               24000,  17000,  8),
    ("P04", "Map Plastik (pak)",      "ATK",               15000,   9000,  5),
    ("P05", "Stapler Besar",          "ATK",               32000,  22000,  3),
    ("P06", "Tinta Printer Hitam",    "Aksesori Komputer", 95000,  72000, 14),
    ("P07", "Lakban Bening",          "ATK",               12000,   7000,  4),
    ("P08", "Spidol Whiteboard (set)","ATK",               36000,  25000,  4),
    ("P09", "Kalkulator Ilmiah",      "Elektronik",       145000, 110000,  8),
    ("P10", "Flashdisk 32GB",         "Elektronik",        78000,  55000, 14),
    ("P11", "Mouse Wireless",         "Aksesori Komputer", 89000,  62000,  8),
    ("P12", "Headset",                "Elektronik",       165000, 115000, 10),
]
KOTA = [("Makassar", 45), ("Maros", 20), ("Gowa", 15), ("Parepare", 10), ("Pangkep", 10)]
KOTA_KOTOR = {
    "Makassar": ["makassar", "MAKASSAR", " Makassar", "Makassar "],
    "Maros":    ["maros ", "MAROS"],
    "Parepare": ["parepare", "PAREPARE", "Pare Pare"],
    "Gowa":     ["gowa", " Gowa"],
    "Pangkep":  ["pangkep"],
}
METODE = ["Tunai", "Transfer", "QRIS"]
BASE_TRX = {1:150, 2:140, 3:155, 4:160, 5:165, 6:150, 7:158, 8:162, 9:170, 10:235, 11:175, 12:190}

def pilih(pasangan):
    nilai = [p[0] for p in pasangan]; bobot = [p[1] for p in pasangan]
    return random.choices(nilai, weights=bobot, k=1)[0]

def buat_bulan(tahun, bulan, n_trx, promo=False):
    baris = []
    hari_max = calendar.monthrange(tahun, bulan)[1]
    kode_list = [p[0] for p in PRODUK]; bobot_list = [p[5] for p in PRODUK]
    harga = {p[0]: p[3] for p in PRODUK}
    for i in range(1, n_trx + 1):
        kode = random.choices(kode_list, weights=bobot_list, k=1)[0]
        kota = pilih(KOTA)
        tgl = date(tahun, bulan, random.randint(1, hari_max)).isoformat()
        jumlah = random.randint(1, 4) if harga[kode] >= 90000 else random.randint(1, 8)
        diskon = random.choice([10, 15, 20, 20, 25, 30]) if promo else random.choice([0, 0, 0, 0, 5, 5, 10])
        metode = random.choice(METODE)
        # --- bumbu 'kotor' ---
        if random.random() < 0.12:
            kota = random.choice(KOTA_KOTOR[kota])
        kode_tampil = kode
        r = random.random()
        if r < 0.05: kode_tampil = kode.lower()
        elif r < 0.07: kode_tampil = kode + " "
        diskon_tampil = "" if random.random() < 0.03 else diskon
        metode_tampil = "" if random.random() < 0.02 else metode
        baris.append([f"TRX-{tahun}-{bulan:02d}-{i:04d}", tgl, kode_tampil, kota,
                      jumlah, harga[kode], diskon_tampil, metode_tampil])
    # duplikat persis (~1%)
    for _ in range(max(1, int(n_trx * 0.01))):
        baris.append(list(random.choice(baris)))
    random.shuffle(baris)
    return baris

def tulis(path, header, baris):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(baris)

HEADER = ["ID_Transaksi","Tanggal","Kode_Produk","Kota","Jumlah","Harga_Satuan","Diskon_Persen","Metode_Bayar"]
out = "dataset-modul1"
os.makedirs(f"{out}/penjualan", exist_ok=True); os.makedirs(f"{out}/tambahan", exist_ok=True)
tulis(f"{out}/produk.csv", ["Kode_Produk","Nama_Produk","Kategori","Harga_Modal"],
      [[p[0], p[1], p[2], p[4]] for p in PRODUK])
for b in range(1, 13):
    tulis(f"{out}/penjualan/penjualan-2025-{b:02d}.csv", HEADER, buat_bulan(2025, b, BASE_TRX[b], promo=(b == 10)))
tulis(f"{out}/tambahan/penjualan-2026-01.csv", HEADER, buat_bulan(2026, 1, 150))
print("Selesai: folder", out)
