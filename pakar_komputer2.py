import tkinter as tk
from tkinter import messagebox

# DATA KERUSAKAN, GEJALA, & SOLUSI
# Menggunakan nested dictionary untuk memenuhi kriteria struktur data tingkat lanjut
database_kerusakan = {
    "RAM Rusak": {
        "gejala": ["G01", "G02"],
        "solusi": "Coba bersihkan pin emas RAM dengan penghapus karet atau pindahkan ke slot memori lain."
    },
    "Power Supply (PSU) Lemah": {
        "gejala": ["G03", "G04"],
        "solusi": "Segera ganti PSU Anda dengan unit yang berkualitas (80+ certified) agar tidak merusak komponen lain."
    },
    "Overheat (Prosesor)": {
        "gejala": ["G05", "G06"],
        "solusi": "Bersihkan debu pada heatsink/kipas prosesor dan oleskan kembali thermal paste yang baru."
    },
    "VGA/Grafis Bermasalah": {
        "gejala": ["G07", "G08"],
        "solusi": "Update driver grafis terbaru atau pastikan kartu VGA terpasang dengan kencang di slotnya."
    },
    "Hardisk Corrupt/Rusak": {
        "gejala": ["G09", "G10"],
        "solusi": "Lakukan backup data segera dan pertimbangkan untuk mengganti hardisk dengan SSD."
    }
}

# DAFTAR SEMUA GEJALA
semua_gejala = [
    ("G01", "Apakah layar sering Blue Screen (BSOD)?"),
    ("G02", "Apakah terdengar bunyi bip berulang saat start?"),
    ("G03", "Apakah PC sering restart secara acak?"),
    ("G04", "Apakah tercium bau terbakar dari area PSU?"),
    ("G05", "Apakah PC sering mati mendadak saat kerja berat?"),
    ("G06", "Apakah kipas berputar sangat kencang/berisik?"),
    ("G07", "Apakah muncul garis atau artifact di layar?"),
    ("G08", "Apakah layar sering berkedip (flickering)?"),
    ("G09", "Apakah performa sangat lambat (lemot)?"),
    ("G10", "Apakah terdengar bunyi klik-klik pada hardisk?")
]

class AplikasiPakarKomputer:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar Hardware Komputer")
        self.root.geometry("480x350")
        
        self.gejala_terpilih = []
        self.index_pertanyaan = 0

        # Label Pertanyaan
        self.label_tanya = tk.Label(root, text="Klik tombol di bawah untuk mulai diagnosa", 
                                    font=("Segoe UI", 11), wraplength=420, justify="center")
        self.label_tanya.pack(pady=40, padx=20)

        # Tombol Mulai
        self.btn_mulai = tk.Button(root, text="Mulai Diagnosa", font=("Segoe UI", 10, "bold"),
                                   bg="#FFD5D9", fg="black", padx=20, pady=10, command=self.mulai_tanya)
        self.btn_mulai.pack()

        # Frame Jawaban
        self.frame_jawaban = tk.Frame(root)
        self.btn_ya = tk.Button(self.frame_jawaban, text="YA", width=12, bg="#B5D8F4", 
                                command=lambda: self.jawab('y'))
        self.btn_tidak = tk.Button(self.frame_jawaban, text="TIDAK", width=12, bg="#FF9E97", 
                                   command=lambda: self.jawab('t'))
        self.btn_ya.pack(side=tk.LEFT, padx=15)
        self.btn_tidak.pack(side=tk.LEFT, padx=15)

    def mulai_tanya(self):
        self.gejala_terpilih = []
        self.index_pertanyaan = 0
        self.btn_mulai.pack_forget()
        self.frame_jawaban.pack(pady=30)
        self.tampilkan_pertanyaan()

    def tampilkan_pertanyaan(self):
        if self.index_pertanyaan < len(semua_gejala):
            kode, teks = semua_gejala[self.index_pertanyaan]
            self.label_tanya.config(text=f"Pertanyaan {self.index_pertanyaan + 1} dari {len(semua_gejala)}:\n\n{teks}")
        else:
            self.proses_hasil()

    def jawab(self, respon):
        if respon == 'y':
            kode = semua_gejala[self.index_pertanyaan][0]
            self.gejala_terpilih.append(kode)

        self.index_pertanyaan += 1
        self.tampilkan_pertanyaan()

    def proses_hasil(self):
        hasil_diagnosa = []
        # Menggunakan loop pada dictionary sesuai kriteria tugas
        for nama, data in database_kerusakan.items():
            # Cek apakah gejala yang dipilih memenuhi syarat kerusakan
            match = all(g in self.gejala_terpilih for g in data["gejala"])
            if match:
                hasil_diagnosa.append((nama, data["solusi"]))

        if hasil_diagnosa:
            pesan = "HASIL DIAGNOSA:\n" + "="*30 + "\n"
            for nama, solusi in hasil_diagnosa:
                pesan += f"🔴 {nama}\n💡 Solusi: {solusi}\n\n"
        else:
            pesan = "Maaf, gejala tidak spesifik ke kerusakan tertentu.\n\nSaran: Periksakan ke teknisi atau berikan info gejala lebih lanjut."

        messagebox.showinfo("Kesimpulan Diagnosa", pesan)

        # Reset ke awal
        self.frame_jawaban.pack_forget()
        self.btn_mulai.pack(pady=20)
        self.label_tanya.config(text="Diagnosa Selesai. Ingin mengulang?")

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiPakarKomputer(root)
    root.mainloop()
