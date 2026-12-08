# API Manajemen Perpustakaan

## Identitas Praktikan

- **Nama:** Fadilla Andia Putri
- **NIM:** 124140136
- **Program Studi:** Teknik Informatika
- **Mata Kuliah:** Praktikum Pemrograman WebS

## Deskripsi Proyek

API Manajemen Perpustakaan merupakan REST API sederhana yang digunakan untuk mengelola data kategori buku dan buku. Aplikasi ini dibangun menggunakan Pyramid, SQLAlchemy, dan PostgreSQL.

Aplikasi memiliki dua model utama:

1. **KategoriBuku**: menyimpan data kategori buku, berupa nama kategori dan deskripsi.
2. **Buku**: menyimpan data buku, berupa judul, pengarang, penerbit, tahun terbit, dan kategori buku.

Kedua model memiliki relasi one-to-many. Satu kategori buku dapat memiliki banyak buku, sedangkan setiap buku hanya terhubung dengan satu kategori. Relasi tersebut diterapkan melalui `kategori_id` sebagai foreign key pada tabel `buku` yang mengacu pada `id` di tabel `kategori_buku`.

## Teknologi yang Digunakan

- Python
- Pyramid
- SQLAlchemy
- PostgreSQL
- Alembic
- Marshmallow
- Pytest

## Instalasi dan Konfigurasi

### 1. Masuk ke Folder Proyek

```bash
cd products_api
```

### 2. Aktifkan Virtual Environment

Virtual environment berada satu folder di atas folder proyek.

```bash
..\venv\Scripts\activate
```

### 3. Instal Dependensi

```bash
python -m pip install -e .
python -m pip install -e ".[testing]"
python -m pip install "psycopg2-binary>=2.9.10" python-dotenv "marshmallow>=3.19.0,<4.0.0"
```

### 4. Konfigurasi Environment

Buat file `.env` di direktori yang sama dengan `development.ini`.

Isi file `.env`:

```env
DB_USER=postgres
DB_PASSWORD=password_postgresql
DB_HOST=localhost
DB_PORT=5432
DB_NAME=products_api
```

Sesuaikan `DB_PASSWORD` dengan password PostgreSQL yang digunakan.

Buat database dengan nama `products_api` melalui PostgreSQL atau pgAdmin.

## Migrasi Database dengan Alembic

Untuk menerapkan migrasi database yang sudah tersedia, jalankan:

```bash
python -m alembic -c development.ini upgrade head
```

Jika terdapat perubahan model dan perlu membuat migrasi baru, gunakan:

```bash
python -m alembic -c development.ini revision --autogenerate -m "deskripsi perubahan"
```

Kemudian terapkan migrasi menggunakan perintah `upgrade head` di atas.

## Menjalankan Server

Jalankan aplikasi menggunakan perintah:

```bash
python -m pyramid.scripts.pserve development.ini --reload
```

Server berjalan pada alamat:

```text
http://127.0.0.1:6543
```

## Daftar Endpoint API

### Kategori Buku

| Method | Endpoint | Keterangan |
|---|---|---|
| GET | `/api/kategori-buku` | Menampilkan semua kategori |
| GET | `/api/kategori-buku/{id}` | Menampilkan detail kategori |
| POST | `/api/kategori-buku` | Menambahkan kategori |
| PUT | `/api/kategori-buku/{id}` | Mengubah kategori |
| DELETE | `/api/kategori-buku/{id}` | Menghapus kategori |

Contoh data kategori:

```json
{
    "nama_kategori": "Fiksi",
    "deskripsi": "Novel dan cerita"
}
```

### Buku

| Method | Endpoint | Keterangan |
|---|---|---|
| GET | `/api/buku` | Menampilkan semua buku |
| GET | `/api/buku/{id}` | Menampilkan detail buku |
| POST | `/api/buku` | Menambahkan buku |
| PUT | `/api/buku/{id}` | Mengubah data buku |
| DELETE | `/api/buku/{id}` | Menghapus buku |

Contoh data buku:

```json
{
    "judul": "Laskar Pelangi",
    "pengarang": "Andrea Hirata",
    "penerbit": "Bentang Pustaka",
    "tahun_terbit": 2005,
    "kategori_id": 1
}
```

`kategori_id` harus merujuk pada kategori yang sudah terdaftar.

## Validasi Data

Validasi input dan output menggunakan Marshmallow. Apabila data yang dikirim tidak memenuhi ketentuan, API akan memberikan respons HTTP 400 beserta informasi kesalahan.

## Menjalankan Pengujian

Pengujian dilakukan menggunakan Pytest. Jalankan perintah berikut:

```bash
python -m pytest
```

Pengujian mencakup endpoint pembuatan kategori buku dan validasi input buku.