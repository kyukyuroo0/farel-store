
import streamlit as st
import pandas as pd

from database import (
    init_db,
    get_dashboard_stats,
    get_recent_transactions
)
from products import show_products
from cashier import show_cashier
from history import show_history


# Konfigurasi halaman
st.set_page_config(
    page_title="Farel Store",
    page_icon="🛒",
    layout="wide"
)

# Inisialisasi database
init_db()


# =========================
# SIDEBAR
# =========================

st.sidebar.title("🛒 FAREL STORE")
st.sidebar.caption("Sistem Informasi Kasir")

st.sidebar.divider()

menu = st.sidebar.radio(
    "MENU UTAMA",
    [
        "Dashboard",
        "Manajemen Produk",
        "Kasir",
        "Riwayat Transaksi"
    ]
)

st.sidebar.divider()

st.sidebar.caption("FAREL STORE © 2026")
st.sidebar.caption("Aplikasi Kasir Python")


# =========================
# DASHBOARD
# =========================

if menu == "Dashboard":

    st.title("🏪 Dashboard Farel Store")

    st.write(
        "Selamat datang di Sistem Informasi Kasir Farel Store!"
    )

    st.divider()

    stats = get_dashboard_stats()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            label="Total Transaksi",
            value=stats["total_transactions"],
            help="Jumlah seluruh transaksi"
        )

    with col2:
        st.metric(
            label="Total Pendapatan",
            value=f"Rp{stats['total_revenue']:,}",
            help="Akumulasi seluruh penjualan"
        )

    with col3:
        st.metric(
            label="Jumlah Produk",
            value=stats["total_products"],
            help="Jumlah jenis produk terdaftar"
        )

    with col4:
        st.metric(
            label="Total Stok",
            value=stats["total_stock"],
            help="Jumlah seluruh stok produk"
        )

    st.divider()

    st.subheader("📋 Transaksi Terbaru")

    recent_transactions = get_recent_transactions()

    if recent_transactions:

        recent_df = pd.DataFrame(
            recent_transactions,
            columns=[
                "Kode Transaksi",
                "Tanggal",
                "Total"
            ]
        )

        recent_df["Total"] = recent_df["Total"].apply(
            lambda x: f"Rp{x:,}"
        )

        st.dataframe(
            recent_df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("Belum ada transaksi.")


# =========================
# MANAJEMEN PRODUK
# =========================

elif menu == "Manajemen Produk":
    show_products()


# =========================
# KASIR
# =========================

elif menu == "Kasir":
    show_cashier()


# =========================
# RIWAYAT TRANSAKSI
# =========================

elif menu == "Riwayat Transaksi":
    show_history()
