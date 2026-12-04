
# 🛒 FAREL STORE
### Aplikasi Kasir Sederhana Berbasis Python

FAREL STORE merupakan aplikasi simulasi kasir berbasis Python yang dirancang untuk membantu proses transaksi penjualan, pengelolaan produk, pemantauan persediaan, dan pencatatan riwayat transaksi.

Aplikasi ini dibangun menggunakan **Python, Streamlit, dan SQLite** dengan tampilan modern bertema Dark Liquid Glass.

## 🌐 Demo Aplikasi

- **Live Demo:** https://farel-store.streamlit.app/
- **GitHub Repository:** https://github.com/kyukyuroo0/farel-store

## ✨ Fitur Utama

### 1. Dashboard
- Ringkasan jumlah transaksi.
- Total pendapatan.
- Jumlah produk dan stok.
- Grafik penjualan harian, mingguan, dan bulanan.
- Daftar transaksi terbaru.

### 2. Manajemen Produk
- Menambahkan produk baru.
- Mengedit informasi produk.
- Menghapus produk.
- Mencari produk berdasarkan kode atau nama.
- Memantau persediaan produk.
- Peringatan stok menipis dan habis.

### 3. Menu Kasir
- Menampilkan dan mencari produk.
- Menambahkan produk ke keranjang.
- Mengatur jumlah pembelian.
- Menghitung total belanja secara otomatis.
- Memvalidasi pembayaran.
- Menghitung uang kembalian.
- Menyimpan transaksi ke database.
- Mengurangi stok secara otomatis setelah transaksi berhasil.

### 4. Riwayat Transaksi
- Menampilkan seluruh transaksi.
- Mencari transaksi berdasarkan kode.
- Melihat detail barang yang dibeli.
- Melihat total pembayaran dan kembalian.
- Mengunduh struk pembelian dalam format TXT.

## 🎨 Tampilan Aplikasi

Aplikasi menggunakan desain Dark Liquid Glass dengan aksen ungu, panel transparan, efek cahaya, dan animasi transisi.

## 🛠️ Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| Streamlit | Framework antarmuka web |
| SQLite | Database penyimpanan |
| Pandas | Pengolahan data |
| Altair | Visualisasi grafik |
| Git | Version control |
| GitHub | Penyimpanan source code |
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

Setelah berhasil dijalankan, aplikasi dapat diakses melalui alamat lokal yang diberikan Streamlit.

## 🗄️ Database

FAREL STORE menggunakan SQLite sebagai sistem penyimpanan data.

Data yang disimpan meliputi:
- Data produk.
- Data transaksi.
- Detail barang dalam transaksi.

Database dibuat secara otomatis ketika aplikasi pertama kali dijalankan.

## 🎯 Tujuan Pembuatan

Proyek ini dibuat sebagai penerapan pembelajaran pemrograman Python dalam membangun aplikasi pengelolaan data dan transaksi penjualan sederhana.

Melalui proyek ini, proses pembelajaran mencakup:
- Penerapan bahasa pemrograman Python.
- Penggunaan database SQLite.
- Pembuatan antarmuka menggunakan Streamlit.
- Penerapan konsep CRUD (Create, Read, Update, Delete).
- Pengolahan dan visualisasi data.
- Penggunaan Git dan GitHub.
- Deployment aplikasi berbasis web.

---

**Dibuat oleh Farel**

© 2026 FAREL STORE — Aplikasi Kasir Python
