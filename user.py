from customtkinter import CTkFrame,CTkLabel,CTkButton,CTkEntry,CTkToplevel
from tkinter import messagebox,ttk

class userpage(CTkFrame):
    def __init__(self,parent):
        super().__init__(parent,fg_color='white')
        self.frame_top=CTkFrame(
            self,
            fg_color='white'
        )

        self.frame_top.pack(fill='x')
        self.judul=CTkLabel(
            self.frame_top,
            text='manajemen pengguna',
            font=('century gothic',24,'bold'),
            anchor='w',
            compound='left'
        )
        self.judul.pack(side='left',pady=10,padx=10)
        self.frame_top=CTkFrame(self,fg_color='white',height=50)
        self.frame_top.propagate(False)
        self.frame_top.pack(fill='x',padx=10)
        self.frame_top.columnconfigure(0,weight=0)
        self.frame_top.columnconfigure(1,weight=0)
        self.frame_top.columnconfigure(2,weight=0)
        self.frame_top.columnconfigure(3,weight=1)
        self.frame_top.columnconfigure(4,weight=0)
        self.btn_add=CTkButton(self.frame_top,text='tambah',width=100,height=30,corner_radius=10,
                               fg_color='#09937A',hover_color='#0DA98C',command=lambda:self.tambah())
        self.btn_add.grid(row=0,column=0)
        self.btn_edit=CTkButton(self.frame_top,text='ubah',
                                width=100,height=30,corner_radius=10,fg_color="#11140A",
                                hover_color="#B8CF24")
        self.btn_edit.grid(row=0,column=1)

        self.btn_del=CTkButton(self.frame_top,text='hapus',
                                width=100,height=30,corner_radius=10,fg_color="#AD2E23",
                                hover_color="#EE3F14",command=lambda:self.hapus())
        self.btn_del.grid(row=0,column=2)
        self.entry_search=CTkEntry(
            self.frame_top,
            width=250,
            height=30,
            corner_radius=10,
            placeholder_text='cari pengguna...'
        )
        self.entry_search.grid(row=0,column=4,padx=10)
        self.tabel=ttk.Treeview(self,columns=('id','nama','alamat','telp'),
                                show='headings')
        self.tabel.heading('id',text='ID')
        self.tabel.heading('nama',text='nama lengkap')
        self.tabel.heading('alamat',text='alamat pengguna')
        self.tabel.heading('telp',text='telepon pengguna')
        self.tabel.column('id',width=50,anchor='center')
        self.tabel.column('nama',width=200,anchor='w')
        self.tabel.column('alamat',width=200,anchor='w')
        self.tabel.column('telp',width=100,anchor='center')
        self.tabel.pack(fill='both',expand=True,pady=10,padx=10)
        self.load_users()
        self.entry_search.bind('<KeyRelease>', self.cari_user)
    
    def cari_user(self,event):
        nama= self.entry_search.get()
        self.load_users(nama)

    def load_users(self,nama=''):
        from config.database import Database
        try:
            self.conn=Database().get_connection()
            cursor=self.conn.cursor()
            cursor.execute('select* from pengguna where nama_pengguna like %s',
                           ('%' +nama+'%'))
            rows=cursor.fetchall()
            self.tabel.delete(*self.tabel.get_children())
            for row in rows:
                self.tabel.insert('','end',values=(row[0],row[1],row[2],row[3]))
        except Exception as e:
            messagebox.showerror('error',str(e))
        finally:
            if self.conn:
                self.conn.close()

    def tambah(self):
        userform(self)

    def hapus(self):
        item=self.tabel.selection()
        if not item:
            messagebox.showwarning('peringatan','belum ada data yang dipilih')
            return
        id=self.tabel.item(item)['values'][0]
        konfirmasi=messagebox.askyesno('konfirmasi',
                                       'apakah anda yakin ingin menghapus data ini?')
        if konfirmasi:
            from config.database import Database
            try:
                self.conn=Database().get_connection()
                cursor=self.conn.cursor()
                cursor.execute('delete* from pengguna where id_pengguna like %s',
                           ('id,'))
                self.conn.commit()
                messagebox.showinfo('informasi','data berhasil dihapus')
                self.load_users()
            except Exception as e:
                messagebox.showerror('error',str(e))
            finally:
                if self.conn:
                    self.conn.close()

class userform(CTkToplevel):
    def __init__(self,parent,user=None ):
        super().__init__(parent)
        self.parent=parent
        self.user=user
        title='ubah pengguna' if self.user else 'tambah pengguna'
        self.title(title)
        self.geometry('400x500+500+100')
        self.resizable(False,False)
        self.transient(parent)
        self.grab_set()
        self.focus()
        self.frame_top=CTkFrame(self,fg_color='white',height=80)
        self.frame_top.propagate(False)
        self.frame_top.pack(fill='x')
        self.title=CTkLabel(self.frame_top,text=title,
                            font=('century gothic', 24, 'bold'),anchor='w', compound='left')
        self.title.pack(pady=10,padx=10,anchor='w')
        self.frame_body=CTkFrame(self,fg_color='white')
        self.frame_body.propagate(False)
        self.frame_body.pack(fill='both',expand=True)
        self.label_id = CTkLabel(self.frame_body, text='ID Pengguna',
            font=('century gothic', 12, 'bold'))
        self.label_id.grid(row=0, column=0, padx=10, pady=10, sticky='w')
        self.entry_id = CTkEntry(self.frame_body, width=250, height=30,
            corner_radius=10)
        self.entry_id.grid(row=0, column=1, padx=10, pady=10)
        self.label_nama = CTkLabel(self.frame_body, text='Nama Pengguna',
            font=('century gothic', 12, 'bold'))
        self.label_nama.grid(row=1, column=0, padx=10, pady=10, sticky='w')
        self.entry_nama = CTkEntry(self.frame_body, width=250, height=30,
            corner_radius=10)
        self.entry_nama.grid(row=1, column=1, padx=10, pady=10)
        self.label_telp = CTkLabel(self.frame_body, text='Telepon Pengguna',
            font=('century gothic', 12, 'bold'))
        self.label_telp.grid(row=2, column=0, padx=10, pady=10, sticky='w')
        self.entry_telp = CTkEntry(self.frame_body, width=250, height=30,
            corner_radius=10)
        self.entry_telp.grid(row=2, column=1, padx=10, pady=10)
        self.label_alamat = CTkLabel(self.frame_body, text='Alamat Pengguna',
            font=('century gothic', 12, 'bold'))
        self.label_alamat.grid(row=3, column=0, padx=10, pady=10, sticky='w')
        self.entry_alamat = CTkEntry(self.frame_body, width=250, height=30,
            corner_radius=10)
        self.entry_alamat.grid(row=3, column=1, padx=10, pady=10)
        self.label_username = CTkLabel(self.frame_body, text='Username',
            font=('century gothic', 12, 'bold'))
        self.label_username.grid(row=4, column=0, padx=10, pady=10, sticky='w')
        self.entry_username = CTkEntry(self.frame_body, width=250, height=30,
            corner_radius=10)
        self.entry_username.grid(row=4, column=1, padx=10, pady=10)
        self.label_password = CTkLabel(self.frame_body, text='Password',
            font=('century gothic', 12, 'bold'))
        self.label_password.grid(row=5, column=0, padx=10, pady=10, sticky='w')
        self.entry_password = CTkEntry(self.frame_body, width=250, height=30,
            corner_radius=10)
        self.entry_password.grid(row=5, column=1, padx=10, pady=10)
        
        self.btn_simpan=CTkButton(self.frame_body,text='simpan',
                                  height=30,width=100,corner_radius=10, command=lambda:self.simpan())
        self.btn_simpan.grid(row=6,column=1,padx=10,pady=10,sticky='e',)
        
    def simpan(self):
        id=self.entry_id.get()
        nama=self.entry_nama.get()
        telp=self.entry_telp.get()
        alamat=self.entry_alamat.get()
        username=self.entry_username.get()
        password=self.entry_password.get()
        from config.database import database
        if self.user:
            sql="update pengguna set nama_pengguna=%s, telepon_pengguna=%s," \
            "alamat_pengguna=%s, username=%s,password=%s where "\
            "id_pengguna=%s"
        else:
            sql="insert pengguna set nama_pengguna=%s, telepon_pengguna=%s," \
            "alamat_pengguna=%s, username=%s,password=%s  "\
            "id_pengguna=%s"

        try:
            self.conn= database().get_connection()
            cursor=self.conn.cursor()
            cursor.execute(sql,(nama,telp,alamat,username,password,id))
            self.conn.commit()
            self.destroy()
        except Exception as e:
                messagebox.showerror('error',str(e))
        finally:
                if self.conn:
                    self.conn.close()