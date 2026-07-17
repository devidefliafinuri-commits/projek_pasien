import customtkinter as ctk
from dokter import Dokter
from perawat import Perawat
from pasien import Pasien

class Dashboard(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)

        # FRAME MENU (KIRI)
        menu = ctk.CTkFrame(self, width=200)
        menu.pack(side="left", fill="y")

        # FRAME KONTEN (KANAN)
        self.konten = ctk.CTkFrame(self)
        self.konten.pack(side="right", fill="both", expand=True)

        # ====== FUNGSI PINDAH HALAMAN ======
        def tampil(frame_class):
            for widget in self.konten.winfo_children():
                widget.destroy()

            frame_class(self.konten).pack(fill="both", expand=True)

        # ====== TOMBOL MENU ======
        ctk.CTkButton(menu, text="Dashboard",
                      command=lambda: tampil(HalamanUtama)).pack(pady=10)

        ctk.CTkButton(menu, text="Data Dokter",
                      command=lambda: tampil(Dokter)).pack(pady=10)

        ctk.CTkButton(menu, text="Data Perawat",
                      command=lambda: tampil(Perawat)).pack(pady=10)

        ctk.CTkButton(menu, text="Data Pasien",
                      command=lambda: tampil(Pasien)).pack(pady=10)

        ctk.CTkButton(menu, text="Keluar",
                      command=parent.quit).pack(side="bottom", pady=20)

        tampil(HalamanUtama)


# ====== HALAMAN AWAL ======
class HalamanUtama(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        ctk.CTkLabel(self,
            text="Selamat Datang di Dashboard",
            font=("Arial", 22)
        ).pack(expand=True)