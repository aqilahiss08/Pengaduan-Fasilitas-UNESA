import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import datetime
import csv
import os

CSV_FILE = "laporan_pengaduan.csv" 
USER_FILE = "users.csv"

# ===========================
# MODEL LOGIN
# ===========================
class UserModel:
    def __init__(self):
        self.users = {}
        self.load_users()

    def load_users(self):
        if not os.path.exists(USER_FILE):
            return
        with open(USER_FILE, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) == 2:
                    self.users[row[0]] = row[1]

    def save_user(self, username, password):
        with open(USER_FILE, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([username, password])

    def register_user(self, username, password):
        if username in self.users:
            return False
        self.users[username] = password
        self.save_user(username, password)
        return True

    def validate_user(self, username, password):
        return self.users.get(username) == password


# ===========================
# LOGIN PAGE
# ===========================
class LoginApp:
    def __init__(self, root):
        self.root = root
        root.title("Sistem Pengaduan UNESA")
        root.geometry("500x600")
        root.configure(bg="#0A3A63")

        self.user_model = UserModel()

        # Card
        card = tk.Frame(root, bg="white")
        card.place(x=50, y=70, width=385, height=500)

        # Logo
        try:
            logo = Image.open("logo_unesa-removebg-preview.png").resize((110,110))
            self.logo_img = ImageTk.PhotoImage(logo)
            tk.Label(card, image=self.logo_img, bg="white").pack(pady=10)
        except:
            tk.Label(card, text="[Logo Tidak Ditemukan]", bg="white").pack(pady=10)

        tk.Label(card, text="Login Sistem Pengaduan Unesa", font=("Segoe UI",16,"bold"),
                 bg="white", fg="#0A3A63").pack()

        # Username
        tk.Label(card, text="Username:", bg="white", fg="#0A3A63").pack(pady=10)
        self.username_entry = tk.Entry(card)
        self.username_entry.pack(pady=5)

        # Password
        tk.Label(card, text="Password:", bg="white", fg="#0A3A63").pack(pady=10)
        self.password_entry = tk.Entry(card, show="*")
        self.password_entry.pack(pady=5)

        # Buttons
        tk.Button(card, text="Login", bg="#0A3A63", fg="white", width=15, command=self.do_login).pack(pady=15)
        tk.Button(card, text="Register User", bg="#1E3A8A", fg="white", width=15, command=self.open_register).pack(pady=5)

        # CREATED BY 
        tk.Label(card, text="Created by SEDAP", bg="white", fg="gray",
                font=("Segoe UI", 9)).pack(side="bottom", pady=10)


    def do_login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        if username.lower() == "admin" and password == "000":
            messagebox.showinfo("Login", "Login sebagai Admin berhasil!")
            self.root.destroy()
            root_admin = tk.Tk()
            AdminApp(root_admin)
            root_admin.mainloop()
        elif self.user_model.validate_user(username, password):
            messagebox.showinfo("Login", f"Login sebagai {username} berhasil!")
            self.root.destroy()
            root_user = tk.Tk()
            UserApp(root_user, username)
            root_user.mainloop()
        else:
            messagebox.showerror("Error", "Username/Password salah!")

    def open_register(self):
        RegisterApp(self.root, self.user_model)


# ===========================
# REGISTER PAGE 
# ===========================
class RegisterApp:
    def __init__(self, master, user_model):
        self.user_model = user_model
        self.top = tk.Toplevel(master)
        self.top.title("Register User")
        self.top.geometry("500x600")
        self.top.configure(bg="#0A3A63")

        # CARD PUTIH
        card = tk.Frame(self.top, bg="white")
        card.place(relx=0.5, rely=0.5, anchor="center", width=380, height=500)

        # LOGO UNESA
        try:
            logo = Image.open("logo_unesa-removebg-preview.png").resize((110,110))
            self.logo_img = ImageTk.PhotoImage(logo)
            tk.Label(card, image=self.logo_img, bg="white").pack(pady=10)
        except:
            tk.Label(card, text="[Logo Tidak Ditemukan]", bg="white").pack(pady=10)

        # JUDUL FORM
        tk.Label(card, text="Register User", font=("Segoe UI", 16, "bold"),
                 bg="white", fg="#0A3A63").pack(pady=5)

        # INPUT USERNAME
        tk.Label(card, text="Username:", bg="white", fg="#0A3A63",
                 font=("Segoe UI", 11)).pack(pady=(20, 5))
        self.username_entry = tk.Entry(card, font=("Segoe UI", 11))
        self.username_entry.pack(pady=5)

        # INPUT PASSWORD
        tk.Label(card, text="Password:", bg="white", fg="#0A3A63",
                 font=("Segoe UI", 11)).pack(pady=(20, 5))
        self.password_entry = tk.Entry(card, show="*", font=("Segoe UI", 11))
        self.password_entry.pack(pady=5)

        # BUTTON DAFTAR
        tk.Button(card, text="Daftar", bg="#0A3A63", fg="white",
                  width=15, font=("Segoe UI", 11),
                  command=self.register).pack(pady=25)
        
        # CREATED BY 
        tk.Label(card, text="Created by SEDAP", bg="white", fg="gray",
                font=("Segoe UI", 9)).pack(side="bottom", pady=10)


    def register(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        if username == "" or password == "":
            messagebox.showwarning("Error", "Semua field harus diisi!")
            return

        if self.user_model.register_user(username, password):
            messagebox.showinfo("Success", "User berhasil didaftarkan!")
            self.top.destroy()
        else:
            messagebox.showerror("Error", "Username sudah ada!")


# ===========================
# USER APP
# ===========================
class UserApp:
    def __init__(self, root, username):
        self.root = root
        self.username = username
        root.title(f"Pengaduan UNESA - User {username}")
        root.geometry("1200x700")
        root.configure(bg="#0A3A63")

        self.data_deskripsi = {}
        self.data_gambar = {}
        self.data_status = {}

        # Header
        header_frame = tk.Frame(root, bg="#0A3A63")
        header_frame.pack(pady=10, fill="x")

        try:
            logo_img = Image.open("logo_unesa-removebg-preview.png").resize((80,80))
            self.logo_img_tk = ImageTk.PhotoImage(logo_img)
            tk.Label(header_frame, image=self.logo_img_tk, bg="#0A3A63").pack(side="left", padx=10)
        except:
            tk.Label(header_frame, text="[Logo Tidak Ditemukan]", bg="#0A3A63", fg="white").pack(side="left", padx=10)

        tk.Label(header_frame, text=f"Pengaduan Universitas Negeri Surabaya",
                font=("Segoe UI",24,"bold"), bg="#0A3A63", fg="white").pack(side="left", padx=10)

        # Main frame
        main = tk.Frame(root, bg="#B6D7E6")
        main.pack(fill="both", expand=True)

        # Form input pengaduan
        form = tk.LabelFrame(main, text="Tambah Pengaduan", bg="#C7E3F0")
        form.place(x=20, y=20, width=420, height=620)

        tk.Label(form, text="Nama:", bg="#C7E3F0").place(x=20, y=20)
        self.entry_nama = tk.Entry(form)
        self.entry_nama.insert(0, username)
        self.entry_nama.place(x=120, y=20, width=250)

        tk.Label(form, text="Kategori:", bg="#C7E3F0").place(x=20, y=60)
        self.combo_kategori = ttk.Combobox(form, values=["Fasilitas","Kebersihan","Layanan","Keamanan"])
        self.combo_kategori.place(x=120, y=60, width=250)

        tk.Label(form, text="Lokasi:", bg="#C7E3F0").place(x=20, y=100)
        self.entry_lokasi = tk.Entry(form)
        self.entry_lokasi.place(x=120, y=100, width=250)

        tk.Label(form, text="Deskripsi:", bg="#C7E3F0").place(x=20, y=140)
        self.text_desc = tk.Text(form, height=6, width=32)
        self.text_desc.place(x=120, y=140)

        tk.Button(form, text="Pilih Gambar", bg="#0A3A63", fg="white",
                  command=self.pilih_gambar).place(x=120, y=260)

        self.preview = tk.Label(form, bg="#C7E3F0")
        self.preview.place(x=120, y=300, width=200, height=150)

        tk.Button(form, text="Input", bg="#0A3A63", fg="white",
                  command=self.tambah).place(x=120, y=470, width=200)

        # Tabel pengaduan
        table = tk.LabelFrame(main, text="Daftar Pengaduan", bg="#C7E3F0")
        table.place(x=460, y=20, width=720, height=500)

        tk.Label(table, text="Cari:", bg="#C7E3F0").place(x=10, y=10)
        self.search_entry = tk.Entry(table)
        self.search_entry.place(x=60, y=10, width=250)
        tk.Button(table, text="Cari", bg="#0A3A63", fg="white", command=self.cari).place(x=320, y=8, width=70)
        tk.Button(table, text="Reset", bg="#0A3A63", fg="white", command=self.reset_cari).place(x=400, y=8, width=70)

        columns = ("Nama","Kategori","Lokasi","Tanggal","Status")
        self.tree = ttk.Treeview(table, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=140)
        self.tree.place(x=10, y=50, width=700, height=400)

        # Tombol Detail & Hapus
        tk.Button(table, text="Detail", bg="#0A3A63", fg="white", command=self.detail).place(x=10, y=460, width=80)
        tk.Button(table, text="Hapus", bg="#B22222", fg="white", command=self.hapus_pengaduan).place(x=100, y=460, width=80)
        # BUTTON TUTUP USER APP
        tk.Button(root, text="Tutup", bg="gray", fg="white",
          width=15, command=root.destroy).place(x=1030, y=610)
        # CREATED BY
        tk.Label(self.root, text="Created by SEDAP", bg="#0A3A63", fg="white",
         font=("Segoe UI", 9)).place(x=880, y=616)

        # Load CSV
        self.load_csv()

    # Pilih gambar
    def pilih_gambar(self):
        path = filedialog.askopenfilename(filetypes=[("Image Files","*.png;*.jpg;*.jpeg")])
        if not path: return
        self.file_gambar = path
        img = Image.open(path)
        img.thumbnail((200,150))
        self.preview.image = ImageTk.PhotoImage(img)
        self.preview.config(image=self.preview.image)

    # Tambah pengaduan
    def tambah(self):
        nama = self.entry_nama.get()
        kategori = self.combo_kategori.get()
        lokasi = self.entry_lokasi.get()
        deskripsi = self.text_desc.get("1.0", "end").strip()

        if not nama or not kategori or not lokasi:
            messagebox.showwarning("Error", "Lengkapi semua data!")
            return

        tgl = datetime.datetime.now().strftime("%d-%m-%Y")
        iid = self.tree.insert("", "end", values=(nama, kategori, lokasi, tgl, "Menunggu"))
        self.data_deskripsi[iid] = deskripsi
        self.data_gambar[iid] = getattr(self, "file_gambar", None)
        self.data_status[iid] = "Menunggu"

        # Reset form
        self.entry_lokasi.delete(0,"end")
        self.combo_kategori.set("")
        self.text_desc.delete("1.0","end")
        self.preview.config(image="")

        self.update_csv()

    # Detail pengaduan
    def detail(self):
        pilih = self.tree.selection()
        if not pilih: return
        iid = pilih[0]
        data = self.tree.item(iid)["values"]
        win = tk.Toplevel(self.root)
        win.title("Detail Pengaduan")
        win.geometry("450x600")
        win.config(bg="#0A3A63")

        box = tk.Frame(win, bg="white")
        box.pack(fill="both", expand=True, padx=20, pady=20)

        def info(t):
            tk.Label(box, text=t, bg="white", anchor="w").pack(fill="x", pady=3)

        info("Nama: " + data[0])
        info("Kategori: " + data[1])
        info("Lokasi: " + data[2])
        info("Tanggal: " + data[3])
        info("Status: " + data[4])
        info("Deskripsi:\n" + self.data_deskripsi.get(iid, "-"))

        gambar = self.data_gambar.get(iid)
        if gambar and os.path.exists(gambar):
            img = Image.open(gambar)
            img.thumbnail((350,250))
            imgTk = ImageTk.PhotoImage(img)
            lbl = tk.Label(box, image=imgTk, bg="white")
            lbl.image = imgTk
            lbl.pack(pady=10)
        tk.Button(box, text="Tutup", command=win.destroy).pack(pady=10)

    # Hapus pengaduan
    def hapus_pengaduan(self):
        pilih = self.tree.selection()
        if not pilih:
            messagebox.showwarning("Pilih Data", "Pilih pengaduan yang ingin dihapus!")
            return
        iid = pilih[0]
        confirm = messagebox.askyesno("Konfirmasi", "Apakah Anda yakin ingin menghapus pengaduan ini?")
        if confirm:
            self.tree.delete(iid)
            self.data_deskripsi.pop(iid, None)
            self.data_gambar.pop(iid, None)
            self.data_status.pop(iid, None)
            self.update_csv()
            messagebox.showinfo("Sukses", "Pengaduan berhasil dihapus!")

    # Cari pengaduan
    def cari(self):
        keyword = self.search_entry.get().lower()
        for item in self.tree.get_children():
            nilai = self.tree.item(item)["values"]
            if any(keyword in str(v).lower() for v in nilai):
                self.tree.reattach(item, "", "end")
            else:
                self.tree.detach(item)

    # Reset pencarian
    def reset_cari(self):
        self.search_entry.delete(0,"end")
        for item in self.tree.get_children():
            self.tree.reattach(item, "", "end")


    # Load CSV
    def load_csv(self):
        if not os.path.exists(CSV_FILE):
            return
        for i in self.tree.get_children():
            self.tree.delete(i)
        with open(CSV_FILE, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                iid = self.tree.insert("", "end", values=(row["Nama"], row["Kategori"], row["Lokasi"], row["Tanggal"], row["Status"]))
                self.data_deskripsi[iid] = row["Deskripsi"]
                self.data_gambar[iid] = row["Gambar"]
                self.data_status[iid] = row["Status"]

    # Update CSV
    def update_csv(self):
        rows = []
        for iid in self.tree.get_children():
            vals = self.tree.item(iid)["values"]
            deskripsi = self.data_deskripsi.get(iid,"")
            gambar = self.data_gambar.get(iid,"")
            status = self.data_status.get(iid, vals[4])
            rows.append([vals[0], vals[1], vals[2], vals[3], status, deskripsi, gambar])
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Nama","Kategori","Lokasi","Tanggal","Status","Deskripsi","Gambar"])
            writer.writerows(rows)


# ===========================
# ADMIN APP
# ===========================
class AdminApp:
    def __init__(self, root):
        self.root = root
        root.title("Admin - Daftar Pengaduan Univeritas Negeri Surabaya")
        root.geometry("1200x700")
        root.config(bg="#0A3A63")

        self.data_deskripsi = {}
        self.data_gambar = {}
        self.data_status = {}

        # HEADER
        header_frame = tk.Frame(root, bg="#0A3A63", height=50)
        header_frame.pack(fill="x")
        tk.Label(header_frame, text="Admin - Daftar Pengaduan UNESA",
                 fg="white", bg="#0A3A63", font=("Segoe UI", 20, "bold")).pack(side="left", padx=10)

        # SEARCH FRAME
        search_frame = tk.Frame(root, bg="#B6D7E6", height=40)
        search_frame.pack(fill="x", padx=10, pady=5)
        tk.Label(search_frame, text="Cari:", bg="#B6D7E6").pack(side="left", padx=(10,5))
        self.search_entry = tk.Entry(search_frame)
        self.search_entry.pack(side="left", padx=5)
        tk.Button(search_frame, text="Cari", bg="#0A3A63", fg="white", command=self.cari).pack(side="left", padx=5)
        tk.Button(search_frame, text="Reset", bg="#0A3A63", fg="white", command=self.reset_cari).pack(side="left")

        # MAIN FRAME
        main_frame = tk.Frame(root, bg="#B6D7E6")
        main_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Frame tabel
        table_frame = tk.Frame(main_frame, bg="#C7E3F0", width=700, height=500)
        table_frame.pack(side="left", fill="y")
        table_frame.pack_propagate(False)

        columns = ("Nama", "Kategori", "Lokasi", "Tanggal", "Status")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=25)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=130, anchor="center")
        self.tree.pack(fill="both", expand=True, padx=5, pady=5)
        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        # Frame detail/status
        detail_frame = tk.Frame(main_frame, bg="#C7E3F0", width=370, height=500)
        detail_frame.pack(side="left", fill="both", padx=10)
        detail_frame.pack_propagate(False)

        tk.Label(detail_frame, text="Detail Pengaduan", bg="#C7E3F0", font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=10, pady=10)
        self.detail_text = tk.Text(detail_frame, height=18, wrap="word", state="disabled")
        self.detail_text.pack(fill="x", padx=10, pady=5)
        self.img_label = tk.Label(detail_frame, bg="#C7E3F0")
        self.img_label.pack(pady=10)

        # Ubah status
        status_frame = tk.Frame(detail_frame, bg="#C7E3F0")
        status_frame.pack(fill="x", pady=10)
        tk.Label(status_frame, text="Ubah Status:", bg="#C7E3F0").pack(side="left", padx=10)
        self.status_var = tk.StringVar()
        self.status_combo = ttk.Combobox(status_frame, textvariable=self.status_var, values=["Menunggu","Diproses","Selesai"])
        self.status_combo.pack(side="left", padx=10)
        tk.Button(status_frame, text="Simpan Status", bg="#0A3A63", fg="white", command=self.simpan_status).pack(side="left", padx=10)

        self.load_csv()
        # BUTTON TUTUP ADMIN APP
        tk.Button(root, text="Tutup", bg="gray", fg="white",
          width=15, command=root.destroy).place(x=1030, y=600)
        
        # CREATED BY 
        tk.Label(self.root, text="Created by SEDAP", bg="#0A3A63", fg="white",
         font=("Segoe UI", 9)).place(x=880, y=606)


    def load_csv(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        if not os.path.exists(CSV_FILE): return
        with open(CSV_FILE,"r",encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                iid = self.tree.insert("", "end", values=(row["Nama"],row["Kategori"],row["Lokasi"],row["Tanggal"],row["Status"]))
                self.data_deskripsi[iid] = row["Deskripsi"]
                self.data_gambar[iid] = row["Gambar"]
                self.data_status[iid] = row["Status"]

    def on_select(self,event):
        pilih = self.tree.selection()
        if not pilih:
            self.clear_detail()
            return
        iid = pilih[0]
        vals = self.tree.item(iid)["values"]
        deskripsi = self.data_deskripsi.get(iid,"-")
        gambar_path = self.data_gambar.get(iid,None)
        status = self.data_status.get(iid, vals[4])

        detail_info = f"Nama: {vals[0]}\nKategori: {vals[1]}\nLokasi: {vals[2]}\nTanggal: {vals[3]}\nStatus: {status}\n\nDeskripsi:\n{deskripsi}"
        self.detail_text.config(state="normal")
        self.detail_text.delete("1.0","end")
        self.detail_text.insert("1.0", detail_info)
        self.detail_text.config(state="disabled")

        if gambar_path and os.path.exists(gambar_path):
            img = Image.open(gambar_path)
            img.thumbnail((300,200))
            self.imgTk = ImageTk.PhotoImage(img)
            self.img_label.config(image=self.imgTk)
        else:
            self.img_label.config(image="", text="Tidak ada gambar")

        self.status_var.set(status)

    def clear_detail(self):
        self.detail_text.config(state="normal")
        self.detail_text.delete("1.0","end")
        self.detail_text.config(state="disabled")
        self.img_label.config(image="", text="")

    def simpan_status(self):
        pilih = self.tree.selection()
        if not pilih:
            messagebox.showwarning("Pilih Data","Pilih pengaduan untuk ubah status!")
            return
        iid = pilih[0]
        new_status = self.status_var.get()
        if new_status not in ["Menunggu","Diproses","Selesai"]:
            messagebox.showwarning("Status Salah","Pilih status yang valid!")
            return
        self.tree.set(iid, column="Status", value=new_status)
        self.data_status[iid] = new_status
        self.update_csv()
        messagebox.showinfo("Sukses","Status berhasil diperbarui.")

    def update_csv(self):
        rows=[]
        for iid in self.tree.get_children():
            vals = self.tree.item(iid)["values"]
            deskripsi = self.data_deskripsi.get(iid,"")
            gambar = self.data_gambar.get(iid,"")
            status = self.data_status.get(iid, vals[4])
            rows.append([vals[0],vals[1],vals[2],vals[3],status,deskripsi,gambar])
        with open(CSV_FILE,"w",newline="",encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Nama","Kategori","Lokasi","Tanggal","Status","Deskripsi","Gambar"])
            writer.writerows(rows)

    def cari(self):
        keyword = self.search_entry.get().lower()
        for item in self.tree.get_children():
            nilai = self.tree.item(item)["values"]
            if any(keyword in str(v).lower() for v in nilai):
                self.tree.reattach(item,"","end")
            else:
                self.tree.detach(item)

    def reset_cari(self):
        self.search_entry.delete(0,"end")
        for item in self.tree.get_children():
            self.tree.reattach(item,"","end")


# ===========================
# RUN LOGIN
# ===========================
root = tk.Tk()
LoginApp(root)
root.mainloop()
