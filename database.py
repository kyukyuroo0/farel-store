
import sqlite3
from pathlib import Path
from datetime import datetime
import uuid

# Menentukan lokasi database
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "simplepos.db"


# Membuat koneksi database
def get_connection():
    DATA_DIR.mkdir(exist_ok=True)

    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


# Membuat tabel database
def init_db():
    connection = get_connection()
    cursor = connection.cursor()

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

    # Produk contoh
    products = [
        ("P001", "Indomie Goreng", 3500, 100),
        ("P002", "Aqua 600ml", 4000, 100),
        ("P003", "Teh Pucuk", 4000, 100),
        ("P004", "Roti Cokelat", 5000, 50),
        ("P005", "Chitato", 10000, 50)
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO products
        (code, name, price, stock)
        VALUES (?, ?, ?, ?)
    """, products)

    connection.commit()
    connection.close()


# Mengambil seluruh produk
def get_products():
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM products
        ORDER BY id ASC
    """)

    products = cursor.fetchall()
    connection.close()

    return products

# Menambahkan produk baru
def add_product(code, name, price, stock):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO products (code, name, price, stock)
        VALUES (?, ?, ?, ?)
    """, (code, name, price, stock))

    connection.commit()
    connection.close()


# Mengubah produk
def update_product(product_id, code, name, price, stock):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE products
        SET code = ?, name = ?, price = ?, stock = ?
        WHERE id = ?
    """, (code, name, price, stock, product_id))

    connection.commit()
    connection.close()


# Menghapus produk
def delete_product(product_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM products
        WHERE id = ?
    """, (product_id,))

    connection.commit()
    connection.close()

def save_transaction(items, total, payment, change):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        transaction_code = (
            f"TRX-{datetime.now().strftime('%Y%m%d%H%M%S')}-"
            f"{uuid.uuid4().hex[:6].upper()}"
        )

        transaction_date = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        if payment < total:
            raise ValueError("Pembayaran tidak mencukupi.")

        # Simpan data transaksi utama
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

        # Simpan detail barang dan kurangi stok
        for item in items:

            cursor.execute("""
                UPDATE products
                SET stock = stock - ?
                WHERE id = ? AND stock >= ?
            """, (
                item["quantity"],
                item["id"],
                item["quantity"]
            ))

            if cursor.rowcount != 1:
                raise ValueError(
                    f"Stok {item['name']} tidak mencukupi."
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

def get_transactions():
    connection = get_connection()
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

    transactions = cursor.fetchall()
    connection.close()

    return transactions


def get_transaction_items(transaction_id):
    connection = get_connection()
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

    items = cursor.fetchall()
    connection.close()

    return items

def get_dashboard_stats():
    connection = get_connection()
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

    connection.close()

    return {
        "total_transactions": total_transactions,
        "total_revenue": total_revenue,
        "total_products": total_products,
        "total_stock": total_stock
    }


def get_recent_transactions():
    connection = get_connection()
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

    transactions = cursor.fetchall()
    connection.close()

    return transactions

def get_daily_sales():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            DATE(transaction_date) AS tanggal,
            SUM(total) AS pendapatan
        FROM transactions
        GROUP BY DATE(transaction_date)
        ORDER BY tanggal ASC
    """)

    sales = cursor.fetchall()
    connection.close()

    return sales


def get_sales_by_period(period):
    connection = get_connection()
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
                        (CAST(STRFTIME('%w', transaction_date) AS INTEGER) + 6) % 7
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
                STRFTIME('%Y-%m', transaction_date) AS bulan,
                SUM(total) AS pendapatan
            FROM transactions
            GROUP BY bulan
            ORDER BY bulan ASC
        """

    else:
        connection.close()
        raise ValueError("Periode tidak valid.")

    cursor.execute(query)
    sales = cursor.fetchall()

    connection.close()

    return sales
