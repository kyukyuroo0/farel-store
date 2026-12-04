
import sqlite3
from pathlib import Path
from datetime import datetime
import uuid


# =========================================
# KONFIGURASI DATABASE
# =========================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "simplepos.db"


# =========================================
# KONEKSI DATABASE
# =========================================

def get_connection():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


# =========================================
# INISIALISASI DATABASE
# =========================================

def init_db():
    connection = get_connection()
    cursor = connection.cursor()

    try:
        # Periksa apakah tabel produk sudah ada
        cursor.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name = 'products'
        """)

        products_table_exists = cursor.fetchone() is not None

        # Tabel produk
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                price INTEGER NOT NULL,
                stock INTEGER DEFAULT 0
            )
        """)

        # Tabel transaksi
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                transaction_code TEXT UNIQUE NOT NULL,
                transaction_date TEXT NOT NULL,
                total INTEGER NOT NULL,
                payment INTEGER NOT NULL,
                change_amount INTEGER NOT NULL
            )
        """)

        # Tabel detail transaksi
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transaction_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                transaction_id INTEGER NOT NULL,
                product_id INTEGER,
                product_name TEXT NOT NULL,
                price INTEGER NOT NULL,
                quantity INTEGER NOT NULL,
                subtotal INTEGER NOT NULL,

                FOREIGN KEY (transaction_id)
                    REFERENCES transactions(id),

                FOREIGN KEY (product_id)
                    REFERENCES products(id)
                    ON DELETE SET NULL
            )
        """)

        # Masukkan produk contoh hanya ketika tabel pertama dibuat
        if not products_table_exists:

            default_products = [
                ("P001", "Indomie Goreng", 3500, 100),
                ("P002", "Aqua 600ml", 4000, 100),
                ("P003", "Teh Pucuk", 4000, 100),
                ("P004", "Roti Cokelat", 5000, 50),
                ("P005", "Chitato", 10000, 50)
            ]

            cursor.executemany("""
                INSERT INTO products (code, name, price, stock)
                VALUES (?, ?, ?, ?)
            """, default_products)

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


# =========================================
# MANAJEMEN PRODUK
# =========================================

def get_products():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, code, name, price, stock
            FROM products
            ORDER BY id ASC
        """)

        return cursor.fetchall()

    finally:
        connection.close()


def add_product(code, name, price, stock):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO products (
                code, name, price, stock
            )
            VALUES (?, ?, ?, ?)
        """, (code, name, price, stock))

        connection.commit()

        return cursor.lastrowid

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def update_product(product_id, code, name, price, stock):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE products
            SET
                code = ?,
                name = ?,
                price = ?,
                stock = ?
            WHERE id = ?
        """, (code, name, price, stock, product_id))

        connection.commit()

        return cursor.rowcount > 0

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def delete_product(product_id):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM products
            WHERE id = ?
        """, (product_id,))

        deleted = cursor.rowcount > 0

        connection.commit()

        return deleted

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


# =========================================
# TRANSAKSI KASIR
# =========================================

def save_transaction(items, total, payment, change):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        if payment < total:
            raise ValueError("Pembayaran tidak mencukupi.")

        transaction_code = (
            f"TRX-{datetime.now().strftime('%Y%m%d%H%M%S')}-"
            f"{uuid.uuid4().hex[:6].upper()}"
        )

        transaction_date = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        # Simpan transaksi utama
        cursor.execute("""
            INSERT INTO transactions (
                transaction_code,
                transaction_date,
                total,
                payment,
                change_amount
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            transaction_code,
            transaction_date,
            total,
            payment,
            change
        ))

        transaction_id = cursor.lastrowid

        # Simpan detail transaksi dan kurangi stok
        for item in items:

            cursor.execute("""
                UPDATE products
                SET stock = stock - ?
                WHERE id = ?
                AND stock >= ?
            """, (
                item["quantity"],
                item["id"],
                item["quantity"]
            ))

            if cursor.rowcount != 1:
                raise ValueError(
                    f"Stok {item['name']} tidak mencukupi "
                    "atau produk sudah tidak tersedia."
                )

            cursor.execute("""
                INSERT INTO transaction_items (
                    transaction_id,
                    product_id,
                    product_name,
                    price,
                    quantity,
                    subtotal
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                transaction_id,
                item["id"],
                item["name"],
                item["price"],
                item["quantity"],
                item["price"] * item["quantity"]
            ))

        connection.commit()

        return transaction_code

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


# =========================================
# RIWAYAT TRANSAKSI
# =========================================

def get_transactions():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                id,
                transaction_code,
                transaction_date,
                total,
                payment,
                change_amount
            FROM transactions
            ORDER BY id DESC
        """)

        return cursor.fetchall()

    finally:
        connection.close()


def get_transaction_items(transaction_id):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                product_name,
                price,
                quantity,
                subtotal
            FROM transaction_items
            WHERE transaction_id = ?
        """, (transaction_id,))

        return cursor.fetchall()

    finally:
        connection.close()


# =========================================
# DASHBOARD
# =========================================

def get_dashboard_stats():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                COUNT(*),
                COALESCE(SUM(total), 0)
            FROM transactions
        """)

        total_transactions, total_revenue = cursor.fetchone()

        cursor.execute("""
            SELECT
                COUNT(*),
                COALESCE(SUM(stock), 0)
            FROM products
        """)

        total_products, total_stock = cursor.fetchone()

        return {
            "total_transactions": total_transactions,
            "total_revenue": total_revenue,
            "total_products": total_products,
            "total_stock": total_stock
        }

    finally:
        connection.close()


def get_recent_transactions():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                transaction_code,
                transaction_date,
                total
            FROM transactions
            ORDER BY id DESC
            LIMIT 5
        """)

        return cursor.fetchall()

    finally:
        connection.close()


def get_daily_sales():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                DATE(transaction_date) AS tanggal,
                SUM(total) AS pendapatan
            FROM transactions
            GROUP BY DATE(transaction_date)
            ORDER BY tanggal ASC
        """)

        return cursor.fetchall()

    finally:
        connection.close()


# =========================================
# GRAFIK PENJUALAN
# =========================================

def get_sales_by_period(period):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        if period == "Harian":

            query = """
                SELECT
                    DATE(transaction_date) AS tanggal,
                    SUM(total) AS pendapatan
                FROM transactions
                GROUP BY DATE(transaction_date)
                ORDER BY tanggal ASC
            """

        elif period == "Mingguan":

            query = """
                SELECT
                    DATE(
                        transaction_date,
                        '-' || (
                            (
                                CAST(
                                    STRFTIME('%w', transaction_date)
                                    AS INTEGER
                                ) + 6
                            ) % 7
                        ) || ' days'
                    ) AS minggu,
                    SUM(total) AS pendapatan
                FROM transactions
                GROUP BY minggu
                ORDER BY minggu ASC
            """

        elif period == "Bulanan":

            query = """
                SELECT
                    STRFTIME(
                        '%Y-%m',
                        transaction_date
                    ) AS bulan,
                    SUM(total) AS pendapatan
                FROM transactions
                GROUP BY bulan
                ORDER BY bulan ASC
            """

        else:
            raise ValueError("Periode tidak valid.")

        cursor.execute(query)

        return cursor.fetchall()

    finally:
        connection.close()
