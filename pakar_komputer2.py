import tkinter as tk
from tkinter import messagebox

# DATA KERUSAKAN & GEJALA
database_kerusakan = {
    "RAM Rusak": ["G01", "G02"],
    "Power Supply (PSU) Lemah": ["G03", "G04"],
    "Overheat (Prosesor)": ["G05", "G06"],
    "VGA/Grafis Bermasalah": ["G07", "G08"],
    "Hardisk Corrupt/Rusak": ["G09", "G10"]
}

# DAFTAR SEMUA GEJALA
# Struktur: (Kode, Pertanyaan)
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
        self.root.geometry("450x300")
        
        self.gejala_terpilih = []
        self.index_pertanyaan = 0

        # Label Judul/Pertanyaan
        self.label_tanya = tk.Label(root, text="Klik tombol di bawah untuk mulai diagnosa", 
                                    font=("Segoe UI", 12), wraplength=400, justify="center")
        self.label_tanya.pack(pady=40)

        # Tombol Mulai
        self.btn_mulai = tk.Button(root, text="Mulai Diagnosa", font=("Segoe UI", 10),
                                   bg="#FFD5D9", fg="black", padx=20, pady=10, command=self.mulai_tanya)
        self.btn_mulai.pack()

        # Frame Jawaban (Disembunyikan di awal)
        self.frame_jawaban = tk.Frame(root)
        self.btn_ya = tk.Button(self.frame_jawaban, text="YA", width=12, bg="#B5D8F4", fg="black", 
                                command=lambda: self.jawab('y'))
        self.btn_tidak = tk.Button(self.frame_jawaban, text="TIDAK", width=12, bg="#FF9E97", fg="black", 
                                   command=lambda: self.jawab('t'))
        self.btn_ya.pack(side=tk.LEFT, padx=15)
        self.btn_tidak.pack(side=tk.LEFT, padx=15)

    def mulai_tanya(self):
        self.gejala_terpilih = []
        self.index_pertanyaan = 0
        self.btn_mulai.pack_forget()
        self.frame_jawaban.pack(pady=20)
        self.tampilkan_pertanyaan()

    def tampilkan_pertanyaan(self):
        if self.index_pertanyaan < len(semua_gejala):
            kode, teks = semua_gejala[self.index_pertanyaan]
            self.label_tanya.config(text=f"Pertanyaan {self.index_pertanyaan + 1}:\n\n{teks}")
        else:
            self.proses_hasil()

    def jawab(self, respon):
        if respon == 'y':
            kode = semua_gejala[self.index_pertanyaan][0]
            self.gejala_terpilih.append(kode)

        self.index_pertanyaan += 1
        self.tampilkan_pertanyaan()

    def proses_hasil(self):
        hasil = []
        for nama, syarat in database_kerusakan.items():
            # Jika semua gejala syarat ada dalam daftar jawaban user
            if all(s in self.gejala_terpilih for s in syarat):
                hasil.append(nama)

        if hasil:
            pesan = "Kemungkinan Kerusakan:\n- " + "\n- ".join(hasil)
        else:
            pesan = "Maaf, tidak ada kerusakan yang terdeteksi secara spesifik."

        messagebox.showinfo("Hasil Diagnosa", pesan)

        # Reset ke awal
        self.frame_jawaban.pack_forget()
        self.btn_mulai.pack(pady=20)
        self.label_tanya.config(text="Diagnosa Selesai. Ingin mencoba lagi?")

if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiPakarKomputer(root)
    root.mainloop()
