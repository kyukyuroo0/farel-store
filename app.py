
import streamlit as st
import pandas as pd

from database import (
    init_db,
    get_dashboard_stats,
    get_recent_transactions,
    get_sales_by_period
)

from products import show_products
from cashier import show_cashier
from history import show_history
from style import apply_custom_style


# =========================
# KONFIGURASI HALAMAN
# =========================

st.set_page_config(
    page_title="Farel Store",
    page_icon="🛒",
    layout="wide"
)

apply_custom_style()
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

    st.title("🛒 FAREL STORE")

    with st.container(border=True):
        st.subheader("Selamat Datang di FAREL STORE! 👋")
        st.write(
            "Kelola penjualan, produk, dan pantau "
            "perkembangan toko melalui dashboard ini."
        )
        st.caption("Sistem Informasi Kasir dan Manajemen Toko")

    st.divider()

    # =========================
    # RINGKASAN BISNIS
    # =========================

    st.subheader("📊 Ringkasan Bisnis")

    stats = get_dashboard_stats()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        with st.container(border=True):
            st.caption("🛒 TOTAL TRANSAKSI")
            st.metric(
                "Transaksi",
                stats["total_transactions"],
                label_visibility="collapsed"
            )
            st.caption("Jumlah seluruh transaksi")

    with col2:
        with st.container(border=True):
            st.caption("💰 TOTAL PENDAPATAN")
            st.metric(
                "Pendapatan",
                f"Rp{stats['total_revenue']:,}",
                label_visibility="collapsed"
            )
            st.caption("Akumulasi seluruh penjualan")

    with col3:
        with st.container(border=True):
            st.caption("📦 JUMLAH PRODUK")
            st.metric(
                "Produk",
                stats["total_products"],
                label_visibility="collapsed"
            )
            st.caption("Jenis produk terdaftar")

    with col4:
        with st.container(border=True):
            st.caption("🏪 TOTAL STOK")
            st.metric(
                "Stok",
                stats["total_stock"],
                label_visibility="collapsed"
            )
            st.caption("Seluruh stok produk")

    st.divider()

    # =========================
    # GRAFIK PENDAPATAN
    # =========================

    st.subheader("📈 Analisis Pendapatan")

    chart_col, info_col = st.columns([2, 1])

    with chart_col:

        with st.container(border=True):

            period = st.segmented_control(
                "Periode Penjualan",
                options=["Harian", "Mingguan", "Bulanan"],
                default="Harian",
                key="sales_period"
            )

            if period is not None:

                sales = get_sales_by_period(period)

                if sales:

                    sales_df = pd.DataFrame(
                        sales,
                        columns=["Tanggal", "Pendapatan"]
                    )

                    if period == "Harian":
                        sales_df["Tanggal"] = pd.to_datetime(
                            sales_df["Tanggal"]
                        ).dt.strftime("%d-%m-%Y")

                    elif period == "Mingguan":
                        sales_df["Tanggal"] = pd.to_datetime(
                            sales_df["Tanggal"]
                        ).dt.strftime("%d-%m-%Y")

                    total_period = sales_df["Pendapatan"].sum()

                    st.metric(
                        "Total Pendapatan",
                        f"Rp{total_period:,}"
                    )

                    st.bar_chart(
                        sales_df,
                        x="Tanggal",
                        y="Pendapatan",
                        height=280,
                        use_container_width=True
                    )

                else:
                    st.info(
                        f"Belum ada data penjualan untuk "
                        f"periode {period.lower()}."
                    )

    with info_col:

        with st.container(border=True):

            st.markdown("#### 💰 Ringkasan Penjualan")

            st.metric(
                "Total Pendapatan",
                f"Rp{stats['total_revenue']:,}"
            )

            st.metric(
                "Total Transaksi",
                stats["total_transactions"]
            )

            st.metric(
                "Rata-rata Transaksi",
                f"Rp{int(stats['total_revenue'] / stats['total_transactions']):,}"
                if stats["total_transactions"] > 0
                else "Rp0"
            )

    st.divider()

    # =========================
    # TRANSAKSI TERBARU
    # =========================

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
