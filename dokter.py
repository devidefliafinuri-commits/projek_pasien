import customtkinter as ctk
from db import koneksi
from tkinter import messagebox

class Dokter(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)

        ctk.CTkLabel(self, text="Data Dokter", font=("Arial", 20)).pack(pady=10)

        self.nama = ctk.CTkEntry(self, placeholder_text="Nama Dokter")
        self.nama.pack(pady=5)

        self.spesialis = ctk.CTkEntry(self, placeholder_text="Spesialis")
        self.spesialis.pack(pady=5)

        self.hp = ctk.CTkEntry(self, placeholder_text="No HP")
        self.hp.pack(pady=5)

        self.alamat = ctk.CTkEntry(self, placeholder_text="Alamat")
        self.alamat.pack(pady=5)

        ctk.CTkButton(self, text="Simpan", command=self.simpan).pack(pady=10)

    def simpan(self):
        db = koneksi()
        cursor = db.cursor()
        sql = "INSERT INTO dokter (nama_dokter, spesialis, no_hp, alamat) VALUES (%s,%s,%s,%s)"
        data = (self.nama.get(), self.spesialis.get(), self.hp.get(), self.alamat.get())
        cursor.execute(sql, data)
        db.commit()
        messagebox.showinfo("Sukses", "Data dokter berhasil disimpan")