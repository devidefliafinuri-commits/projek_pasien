import customtkinter as ctk
from tkinter import ttk, messagebox, Frame
from db import koneksi

class Pasien(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)

        ctk.CTkLabel(self, text="Data Pasien", font=("Arial", 20)).pack(pady=10)

        # ================= FORM INPUT =================
        form = ctk.CTkFrame(self)
        form.pack(pady=10)

        ctk.CTkLabel(form, text="Nama").grid(row=0, column=0, padx=5, pady=5)
        self.nama = ctk.CTkEntry(form)
        self.nama.grid(row=0, column=1)

        ctk.CTkLabel(form, text="Umur").grid(row=1, column=0, padx=5, pady=5)
        self.umur = ctk.CTkEntry(form)
        self.umur.grid(row=1, column=1)

        ctk.CTkLabel(form, text="Jenis Kelamin").grid(row=2, column=0)
        self.jk = ctk.CTkComboBox(form, values=["Laki-laki", "Perempuan"])
        self.jk.grid(row=2, column=1)

        ctk.CTkLabel(form, text="Alamat").grid(row=3, column=0)
        self.alamat = ctk.CTkEntry(form)
        self.alamat.grid(row=3, column=1)

        ctk.CTkButton(form, text="Simpan", command=self.simpan).grid(
            row=4, column=0, columnspan=2, pady=10
        )

        # ================= FRAME KHUSUS TABEL =================
        frame_tabel = Frame(self)
        frame_tabel.pack(fill="both", expand=True)

        kolom = ("ID", "Nama", "Umur", "JK", "Alamat")
        self.tabel = ttk.Treeview(frame_tabel, columns=kolom, show="headings")

        for col in kolom:
            self.tabel.heading(col, text=col)
            self.tabel.column(col, width=120)

        self.tabel.pack(fill="both", expand=True)

        self.tampilkan_data()

    def simpan(self):
        db = koneksi()
        cursor = db.cursor()
        cursor.execute(
            "INSERT INTO pasien (nama, umur, jenis_kelamin, alamat) VALUES (%s,%s,%s,%s)",
            (self.nama.get(), self.umur.get(), self.jk.get(), self.alamat.get())
        )
        db.commit()
        messagebox.showinfo("Sukses", "Data berhasil disimpan")
        self.tampilkan_data()

    def tampilkan_data(self):
        for i in self.tabel.get_children():
            self.tabel.delete(i)

        db = koneksi()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM pasien")
        for row in cursor.fetchall():
            self.tabel.insert("", "end", values=row)