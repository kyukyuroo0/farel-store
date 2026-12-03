# 🛒 FAREL STORE — Aplikasi Kasir Python

**FAREL STORE** adalah aplikasi simulasi kasir toko sederhana berbasis Python yang dibuat untuk membantu proses transaksi penjualan, pengelolaan produk, pemantauan stok, dan pencatatan riwayat transaksi.

Aplikasi ini menggunakan Streamlit sebagai antarmuka pengguna dan SQLite sebagai database penyimpanan.

## 🌐 Demo Aplikasi

**Live Demo:** https://farel-store.streamlit.app/

**GitHub Repository:** https://github.com/kyukyuroo0/farel-store

## ✨ Fitur Utama

### 1. Dashboard
- Menampilkan ringkasan transaksi.
- Menampilkan total pendapatan.
- Menampilkan jumlah produk dan stok.
- Grafik pendapatan harian, mingguan, dan bulanan.
- Menampilkan transaksi terbaru.

### 2. Manajemen Produk
- Menambahkan produk baru.
- Mengedit informasi produk.
- Menghapus produk.
- Mencari produk berdasarkan kode atau nama.
- Memantau kondisi stok produk.
- Memberikan peringatan stok menipis dan habis.

### 3. Menu Kasir
- Menampilkan daftar produk.
- Mencari produk.
- Menambahkan produk ke keranjang.
- Mengatur jumlah pembelian.
- Menghitung total belanja otomatis.
- Menghitung pembayaran dan kembalian.
- Menyimpan transaksi ke database.

### 4. Riwayat Transaksi
- Menampilkan seluruh transaksi.
- Mencari transaksi berdasarkan kode.
- Melihat detail barang yang dibeli.
- Melihat total belanja, pembayaran, dan kembalian.
- Mengunduh struk pembelian dalam format TXT.

## 🛠️ Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| Streamlit | Antarmuka aplikasi web |
| SQLite | Database penyimpanan |
| Pandas | Pengolahan data |
| Git | Version control |
| GitHub | Penyimpanan repository |
| Streamlit Community Cloud | Deployment aplikasi |

## 📁 Struktur Folder

```text
SimplePOS/
│
├── app.py
├── database.py
├── products.py
├── cashier.py
├── history.py
├── receipt.py
├── style.py
│
├── data/
│   └── .gitkeep
│
├── .streamlit/
│   └── config.toml
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Cara Menjalankan Aplikasi

### 1. Clone Repository

```bash
git clone https://github.com/kyukyuroo0/farel-store.git
```

### 2. Masuk ke Folder Proyek

```bash
cd farel-store
```

### 3. Buat Virtual Environment

```bash
python -m venv venv
```

### 4. Aktifkan Virtual Environment (Windows)

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Instal Dependencies

```bash
pip install -r requirements.txt
```

### 6. Jalankan Aplikasi

```bash
python -m streamlit run app.py
```

Aplikasi akan terbuka melalui browser pada alamat lokal yang diberikan Streamlit.

## 🗄️ Database

Aplikasi menggunakan SQLite untuk menyimpan data:

- Produk.
- Transaksi.
- Detail barang dalam transaksi.

Database akan dibuat secara otomatis ketika aplikasi pertama kali dijalankan.

## 🎯 Tujuan Pembuatan

Proyek ini dibuat sebagai bentuk penerapan pembelajaran pemrograman Python dalam membangun aplikasi sederhana yang memiliki fungsi pengelolaan data dan transaksi penjualan.

Melalui proyek ini, diharapkan dapat memahami penggunaan Python, database SQLite, Streamlit, serta penerapan konsep CRUD (Create, Read, Update, Delete).

---

**Dibuat oleh Farel**

© 2026 FAREL STORE — Aplikasi Kasir Python