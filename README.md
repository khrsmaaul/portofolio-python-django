# Portofolio Kharisma

Website portofolio pribadi yang dibuat dengan **Django** untuk menampilkan profil, skill, dan project. Daftar project dikelola lewat halaman admin, dan pengunjung bisa mengirim pesan lewat form kontak yang tersimpan di database.


## Fitur

- Halaman utama dengan bagian Home, About, Skills, Projects, dan Contact
- Project dikelola lewat Django Admin (judul, deskripsi, gambar, tag, link demo dan GitHub)
- Form kontak yang menyimpan pesan ke database, bisa dibaca lewat admin
- Tampilan responsif
- Animasi mengetik di bagian hero dan header yang berubah saat di-scroll

## Teknologi

- Python dan Django
- SQLite
- HTML, CSS, JavaScript
- Font Awesome dan Google Fonts

## Struktur Project

```
portofolio-django/
├── config/          # Pengaturan project Django
├── portfolio/       # App utama (models, views, admin, templates)
├── static/          # CSS, JavaScript, dan gambar
├── manage.py
└── requirements.txt
```

## Cara Menjalankan

1. Clone repo ini

   ```bash
   git clone https://github.com/kharismaa109/portofolio-django.git
   cd portofolio-django
   ```

2. Buat dan aktifkan virtual environment

   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # macOS / Linux
   source venv/bin/activate
   ```

3. Install dependensi

   ```bash
   pip install -r requirements.txt
   ```

4. Jalankan migrasi database

   ```bash
   python manage.py migrate
   ```

5. Buat akun admin

   ```bash
   python manage.py createsuperuser
   ```

6. Jalankan server

   ```bash
   python manage.py runserver
   ```

7. Buka di browser
   - Website: http://127.0.0.1:8000/
   - Admin: http://127.0.0.1:8000/admin/

## Menambah Project

Login ke halaman admin, pilih **Projects → Add project**, lalu isi judul, deskripsi, gambar, tag (pisahkan dengan koma), serta link demo dan GitHub. Project baru otomatis tampil di halaman utama.

## Kontak

- Email: kharismaaulia682@gmail.com
- GitHub: [khrsmaaul](https://github.com/khrsmaaul)
- LinkedIn: [Kharisma Fitriatul Aulia](https://linkedin.com/in/kharisma-fitriatul-aulia-3a30aa295/)
