# Deploy Suap.in ke Render

Repo ini berdiri sendiri dari repo PWS. Push ke repo ini tidak mengubah repo
`suap.in` dan tidak menjalankan workflow PWS.

## Blueprint

`render.yaml` membuat satu Django web service dan satu PostgreSQL di region
Singapore. Render akan meminta nilai `GROQ_API_KEY` dan konfigurasi SMTP saat
Blueprint diterapkan. Masukkan rahasia lewat Render Dashboard; jangan commit ke
Git atau kirim lewat chat.

Build command menjalankan `build.sh` untuk memasang requirements dan
`collectstatic`. Start command menjalankan migrasi lalu Gunicorn. Render
mengisi `RENDER_EXTERNAL_HOSTNAME`; Django mengizinkan host tersebut, menambah
HTTPS origin untuk CSRF, dan mengaktifkan secure cookies.

1. Masuk ke Render Dashboard.
2. Pilih **New > Blueprint**, lalu hubungkan repo `pbp-c-kelompok-1/suapin-render`.
3. Periksa resource dan tier pada layar konfirmasi. Blueprint ini memakai tier
   gratis, lalu masukkan `GROQ_API_KEY` jika ingin AI scan aktif.
4. Terapkan Blueprint dan tunggu deploy selesai.
5. Buka URL `.onrender.com` yang diberikan Render. Buat akun admin dari Render
   Shell hanya bila diperlukan: `python manage.py createsuperuser`.

## Email dan lupa kata sandi

Reset kata sandi mengirim OTP lewat SMTP. Isi `EMAIL_HOST`, `EMAIL_HOST_USER`,
`EMAIL_HOST_PASSWORD`, dan `DEFAULT_FROM_EMAIL` dengan kredensial provider email
yang sudah memverifikasi alamat pengirim. Blueprint memakai port `587`, TLS,
dan Django SMTP backend. Jangan memakai backend console di production karena
email hanya akan masuk ke log server. Jika provider belum dikonfigurasi atau
pengiriman gagal, form akan menyatakan bahwa layanan email tidak tersedia dan
tidak membuat OTP yang tidak mungkin diterima pengguna.

Database Render yang baru mulai kosong. Data PWS tidak disalin; migrasi Django
mengisi data awal yang memang didefinisikan proyek.

## Batas tier gratis

Render menyatakan tier gratis ditujukan untuk eksperimen dan preview, bukan
produksi. Web service tidur setelah tidak ada trafik, dan database PostgreSQL
gratis kedaluwarsa setelah 30 hari. Untuk pemakaian produksi berkelanjutan,
naikkan web service dan database ke tier berbayar sebelum membuat data penting.
Blueprint ini tidak memilih tier berbayar atau membuat biaya tanpa persetujuan.

- [Deploy Django di Render](https://render.com/docs/deploy-django)
- [Blueprint YAML](https://render.com/docs/blueprint-spec)
- [Batas tier gratis](https://render.com/docs/free)
- [Masa berlaku PostgreSQL gratis](https://render.com/changelog/free-postgresql-instances-now-expire-after-30-days-previously-90)
