# H1D024115 – Pertemuan 4 Praktikum KB
Implementasi Sistem Pakar Diagnosa Kerusakan Hardware
Program yang dibuat menerapkan Sistem Pakar (Expert System) menggunakan metode Rule-Based Reasoning dengan antarmuka grafis (GUI) berbasis Tkinter.

1. Sistem Pakar Hardware Komputer (pakar_komputer2.py)
Program ini bertujuan untuk menentukan jenis kerusakan hardware berdasarkan gejala yang dialami pengguna melalui serangkaian pertanyaan interaktif.

a. Variabel Input (Gejala)
Terdapat 10 gejala (G01–G10) yang dipetakan sebagai dasar diagnosa, antara lain: BSOD, Bunyi bip, Restart acak, Bau terbakar, Mati mendadak, Kipas bising, Artifact, Flicker, Performa lambat, dan Bunyi klik hardisk.

b. Variabel Output (Kerusakan)
Diagnosa akhir menghasilkan 5 kategori kerusakan:
- RAM Rusak
- Power Supply (PSU) Lemah
- Overheat (Prosesor)
- VGA/Grafis Bermasalah
- Hardisk Corrupt/Rusak

c. Aturan Pakar (Rules)
Terdapat 5 aturan utama yang menggabungkan beberapa gejala untuk satu diagnosis:
- IF (G01 & G02) THEN RAM Rusak (+ Solusi)
- IF (G03 & G04) THEN PSU Lemah (+ Solusi)
- IF (G05 & G06) THEN Overheat (+ Solusi)
- IF (G07 & G08) THEN VGA Bermasalah (+ Solusi)
- IF (G09 & G10) THEN Hardisk Rusak (+ Solusi)

d. Data Input yang Digunakan (Contoh Skenario)
Jika pengguna menjawab "YA" pada pertanyaan:
- "Apakah layar sering Blue Screen (BSOD)?" (G01)
- "Apakah terdengar bunyi bip berulang saat start?" (G02)
Maka sistem akan mengeluarkan output: "Kerusakan: RAM Rusak" beserta solusinya.

e. Struktur Knowledge Base
Sistem menggunakan struktur **Nested Dictionary** untuk menyimpan data secara efisien dan sistematis (memenuhi kriteria tugas):
- Key: Nama Kerusakan
- Value: Dictionary berisi list [gejala] dan string [solusi]

2. Library yang Digunakan

a. tkinter: Berfungsi untuk menampilkan jendela aplikasi, label pertanyaan, dan tombol interaksi YA/TIDAK.

b. messagebox: Berfungsi untuk menampilkan jendela pop-up hasil diagnosa akhir kepada pengguna.

4. Cara Menjalankan Program
Pastikan Python sudah terinstal di sistem Anda. Program ini menggunakan library standar Python (tkinter).

Jalankan program:
python pakar_komputer2.py
