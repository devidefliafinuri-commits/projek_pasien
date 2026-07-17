import customtkinter as ctk
from tkinter import messagebox
from db import koneksi

ctk.set_appearance_mode("System")   # Dark / Light mode
ctk.set_default_color_theme("blue") # Tema biru

# ====== WINDOW ======
app = ctk.CTk()
app.title("RSaplikasi_db")
app.geometry("800x500")

# ====== FORM INPUT ======
frame_input = ctk.CTkFrame(app)
frame_input.place(x=20, y=20, width=350, height=200)

ctk.CTkLabel(frame_input, text="Nama").place(x=10, y=10)
ctk.CTkLabel(frame_input, text="Umur").place(x=10, y=50)
ctk.CTkLabel(frame_input, text="Alamat").place(x=10, y=90)

nama = ctk.CTkEntry(frame_input)
umur = ctk.CTkEntry(frame_input)
alamat = ctk.CTkEntry(frame_input)

nama.place(x=100, y=10)
umur.place(x=100, y=50)
alamat.place(x=100, y=90)

# ====== TABEL ======
frame_table = ctk.CTkFrame(app)
frame_table.place(x=400, y=20, width=380, height=450)

import tkinter as tk
from tkinter import ttk

tabel = ttk.Treeview(frame_table, columns=("ID","Nama","Umur","Alamat"), show="headings")
tabel.heading("ID", text="ID")
tabel.heading("Nama", text="Nama")
tabel.heading("Umur", text="Umur")
tabel.heading("Alamat", text="Alamat")
tabel.pack(fill="both", expand=True)

# ====== FUNGSI CRUD ======
def tampil():
    for i in tabel.get_children():
        tabel.delete(i)
    db = koneksi()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM pasien")
    for row in cursor.fetchall():
        tabel.insert("", tk.END, values=row)
    db.close()

def tambah():
    if nama.get()=="" or umur.get()=="" or alamat.get()=="":
        messagebox.showwarning("Warning", "Data tidak boleh kosong")
        return
    db = koneksi()
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO pasien (nama, umur, alamat) VALUES (%s,%s,%s)",
        (nama.get(), umur.get(), alamat.get())
    )
    db.commit()
    db.close()
    tampil()
    messagebox.showinfo("Sukses", "Data berhasil ditambahkan")
    nama.delete(0, 'end')
    umur.delete(0, 'end')
    alamat.delete(0, 'end')

def hapus():
    item = tabel.selection()
    if not item:
        messagebox.showwarning("Warning", "Pilih data dulu")
        return
    id = tabel.item(item)['values'][0]
    db = koneksi()
    cursor = db.cursor()
    cursor.execute("DELETE FROM pasien WHERE id=%s", (id,))
    db.commit()
    db.close()
    tampil()
    messagebox.showinfo("Sukses", "Data berhasil dihapus")

# ====== BUTTON ======
ctk.CTkButton(frame_input, text="Tambah", command=tambah).place(x=100, y=130)
ctk.CTkButton(frame_input, text="Hapus", command=hapus).place(x=200, y=130)

tampil()
app.mainloop()
