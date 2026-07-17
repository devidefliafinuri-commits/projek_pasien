import customtkinter as ctk
from db import koneksi

# ===== CUSTOMTKINTER ETTINGS =====
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

# ===== WINDOW =====
app = ctk.CTk()
app.title("Aplikasi DB Main Dashboard")
app.geometry("1000x600")

# ===== SIDEBAR =====
sidebar = ctk.CTkFrame(app, width=200)
sidebar.pack(side="left", fill="y")

btn_dashboard = ctk.CTkButton(sidebar, text="Dashboard")
btn_dashboard.pack(pady=20, padx=20)

btn_data = ctk.CTkButton(sidebar, text="Data dokter")
btn_data.pack(pady=20, padx=20)

btn_data = ctk.CTkButton(sidebar, text="Data perawat")
btn_data.pack(pady=20, padx=20)

btn_data = ctk.CTkButton(sidebar, text="Data Pasien")
btn_data.pack(pady=20, padx=20)


btn_exit = ctk.CTkButton(sidebar, text="Keluar", command=app.destroy)
btn_exit.pack(pady=20, padx=20)

# ===== FRAME UTAMA =====
main_frame = ctk.CTkFrame(app)
main_frame.pack(side="left", fill="both", expand=True)

label = ctk.CTkLabel(
    main_frame,
    text="Selamat Datang di Dashboard",
    font=("Arial", 20)
)
label.pack(pady=50)

app.mainloop()