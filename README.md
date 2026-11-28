# Portal Data Kampus - Django CMS & Bootstrap 5

Proyek web portal data dan informasi kampus berbasis **Python** dengan framework **Django CMS** dan template responsif **Bootstrap 5**.

---

## 📁 Struktur Direktori

```text
d:\M_Ibnu_Sajidin\
└── data_kampus\
    ├── env\                      # Virtual Environment Python
    ├── requirements.txt          # Daftar dependensi paket
    └── mysite\                   # Django CMS Project
        ├── manage.py
        ├── setup_cms.py          # Script inisialisasi awal CMS
        ├── db.sqlite3            # Database SQLite
        ├── mysite\               # Konfigurasi Django (settings.py, urls.py, dll.)
        ├── templates\            # Template Bootstrap 5
        │   ├── base.html         # Layout utama (Navbar, Footer, Bootstrap 5 CDN)
        │   ├── home.html         # Halaman Beranda Kampus
        │   ├── page.html         # Halaman Standar dengan Sidebar
        │   ├── fullwidth.html    # Halaman Lebar Penuh (Full Width)
        │   └── menu\             # Template navigasi dinamis CMS
        │       ├── navbar_menu.html
        │       └── breadcrumb.html
        ├── static\               # Aset statis kustom (CSS, JS, Gambar)
        └── media\                # Direktori upload media CMS
```

---

## 🚀 Cara Menjalankan Proyek

Sesuai instruksi yang diinginkan, jalankan perintah berikut di terminal (PowerShell atau Command Prompt):

### 1. Masuk ke folder `data_kampus`
```powershell
cd data_kampus
```

### 2. Aktifkan Virtual Environment (`env`)
- **Di PowerShell**:
  ```powershell
  .\env\Scripts\Activate.ps1
  ```
  *(Jika muncul peringatan ExecutionPolicy di PowerShell, jalankan `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` terlebih dahulu)*
- **Di Command Prompt (CMD)**:
  ```cmd
  env\Scripts\activate.bat
  ```

### 3. Masuk ke folder `mysite`
```powershell
cd mysite
```

### 4. Jalankan Server Web Django
```powershell
python manage.py runserver
```

Akses situs melalui browser di:
👉 **http://127.0.0.1:8000/**

---

## 🔑 Akses Administrator CMS & Akun Default

Halaman panel admin Django CMS dapat diakses di:
👉 **http://127.0.0.1:8000/admin/**

- **Username**: `admin`
- **Password**: `admin123`

Setelah login, Anda juga dapat mengedit konten halaman langsung dari tampilan depan (*Live Frontend Editing*) menggunakan bilah **Toolbar Django CMS** di bagian atas halaman web.

---

## 🎨 Fitur Template Bootstrap 5 yang Disediakan
1. **Top Bar Header**: Informasi kontak kampus, link ke portal PMB, dan akses admin.
2. **Navbar Responsif**: Navigasi multi-level dinamis yang terhubung dengan sistem halaman Django CMS.
3. **Hero Banner Modern**: Gradient banner dengan tombol Call to Action (CTA) dan badge statistik (Akreditasi Unggul, 28+ Prodi, 18.500+ Mahasiswa, 95% Siap Kerja).
4. **Section Tentang Kampus**: Visi misi & keunggulan kampus terintegrasi dengan placeholder CMS (`{% placeholder "tentang_kampus" %}`).
5. **Section Fakultas & Prodi**: Card fakultas dengan hover lift effect (`{% placeholder "fakultas_dan_prodi" %}`).
6. **Section Berita & Pengumuman**: Tampilan artikel berita kampus (`{% placeholder "berita_terbaru" %}`).
7. **Footer Kampus**: Link navigasi akademik, media sosial, dan alamat lengkap.
