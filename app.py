
import streamlit as st
import pandas as pd
import altair as alt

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


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Farel Store",
    page_icon="🏪",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================
# SESSION STATE
# =====================================

valid_menus = [
    "Dashboard",
    "Manajemen Produk",
    "Kasir",
    "Riwayat Transaksi"
]

if "main_navigation" not in st.session_state:
    st.session_state.main_navigation = "Dashboard"

if "sales_period" not in st.session_state:
    st.session_state.sales_period = "Harian"

if st.session_state.main_navigation not in valid_menus:
    st.session_state.main_navigation = "Dashboard"


# =====================================
# DATABASE INITIALIZATION
# =====================================

init_db()


# =====================================
# APPLY CUSTOM STYLE
# =====================================

apply_custom_style()


# =====================================
# SIDEBAR
# =====================================

with st.sidebar:

    st.markdown(
        """
        <div class="brand-wrapper">
            <div class="brand-icon">🏪</div>
            <div class="brand-name">FAREL STORE</div>
            <div class="brand-subtitle">STORE MANAGEMENT SYSTEM</div>
            <div class="brand-indicator">
                <span></span> SYSTEM ONLINE
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-section-label">MENU UTAMA</div>',
        unsafe_allow_html=True
    )

    menu = st.radio(
        "Navigasi",
        valid_menus,
        key="main_navigation",
        label_visibility="collapsed",
        format_func=lambda item: {
            "Dashboard": "⌂   Dashboard",
            "Manajemen Produk": "▦   Manajemen Produk",
            "Kasir": "◉   Kasir",
            "Riwayat Transaksi": "≡   Riwayat Transaksi"
        }.get(item, item)
    )

    st.markdown(
        """
        <div class="sidebar-footer">
            <div class="sidebar-footer-line"></div>
            <div class="sidebar-footer-title">FAREL STORE © 2026</div>
            <div class="sidebar-footer-subtitle">
                Powered by Python & Streamlit
            </div>
            <div class="sidebar-version">DARK LIQUID GLASS EDITION</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =====================================
# PAGE ANIMATION KEY
# =====================================

# Setiap menu memiliki identitas halaman berbeda.
# Perubahan menu akan membuat container halaman baru.

page_animation_key = f"page-animation-{menu.lower().replace(' ', '-')}"


# =====================================
# DASHBOARD DATA
# =====================================

stats = get_dashboard_stats()


# =====================================
# PAGE CONTENT
# =====================================

with st.container(key=page_animation_key):

    # =================================
    # DASHBOARD
    # =================================

    if menu == "Dashboard":

        st.markdown(
            '<div class="page-eyebrow">OVERVIEW</div>',
            unsafe_allow_html=True
        )

        st.title("Dashboard")

        st.markdown(
            '<div class="page-description">'
            'Selamat datang kembali. Berikut ringkasan aktivitas FAREL STORE.'
            '</div>',
            unsafe_allow_html=True
        )

        st.divider()

        # BUSINESS SUMMARY

        st.subheader("Ringkasan Bisnis")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            with st.container(border=True):
                st.markdown(
                    '<div class="metric-eyebrow">TOTAL TRANSAKSI</div>',
                    unsafe_allow_html=True
                )
                st.metric(
                    "Transaksi",
                    stats["total_transactions"],
                    label_visibility="collapsed"
                )
                st.caption("Jumlah seluruh transaksi")

        with col2:
            with st.container(border=True):
                st.markdown(
                    '<div class="metric-eyebrow">TOTAL PENDAPATAN</div>',
                    unsafe_allow_html=True
                )
                st.metric(
                    "Pendapatan",
                    f"Rp{stats['total_revenue']:,}",
                    label_visibility="collapsed"
                )
                st.caption("Akumulasi seluruh penjualan")

        with col3:
            with st.container(border=True):
                st.markdown(
                    '<div class="metric-eyebrow">JUMLAH PRODUK</div>',
                    unsafe_allow_html=True
                )
                st.metric(
                    "Produk",
                    stats["total_products"],
                    label_visibility="collapsed"
                )
                st.caption("Jenis produk terdaftar")

        with col4:
            with st.container(border=True):
                st.markdown(
                    '<div class="metric-eyebrow">TOTAL STOK</div>',
                    unsafe_allow_html=True
                )
                st.metric(
                    "Stok",
                    stats["total_stock"],
                    label_visibility="collapsed"
                )
                st.caption("Seluruh stok produk")

        st.divider()

        # SALES ANALYTICS

        st.subheader("Analisis Pendapatan")

        chart_col, info_col = st.columns([2, 1])

        with chart_col:

            with st.container(border=True):

                period = st.radio(
                    "Periode Penjualan",
                    ["Harian", "Mingguan", "Bulanan"],
                    horizontal=True,
                    key="sales_period"
                )

                sales = get_sales_by_period(period)

                if sales:

                    sales_df = pd.DataFrame(
                        sales,
                        columns=["Tanggal", "Pendapatan"]
                    )

                    if period in ["Harian", "Mingguan"]:
                        sales_df["Tanggal"] = pd.to_datetime(
                            sales_df["Tanggal"]
                        ).dt.strftime("%d-%m-%Y")

                    total_period = sales_df["Pendapatan"].sum()

                    st.metric(
                        "Total Pendapatan",
                        f"Rp{total_period:,}"
                    )

                    chart = (
                        alt.Chart(sales_df)
                        .mark_bar(
                            color="#A78BFA",
                            cornerRadiusTopLeft=7,
                            cornerRadiusTopRight=7,
                            opacity=0.9
                        )
                        .encode(
                            x=alt.X(
                                "Tanggal:N",
                                title="Tanggal",
                                axis=alt.Axis(
                                    labelColor="#C9BCE0",
                                    titleColor="#C9BCE0",
                                    labelAngle=0,
                                    grid=False,
                                    domainColor="#514365",
                                    tickColor="#514365"
                                )
                            ),
                            y=alt.Y(
                                "Pendapatan:Q",
                                title="Pendapatan",
                                scale=alt.Scale(zero=True),
                                axis=alt.Axis(
                                    labelColor="#C9BCE0",
                                    titleColor="#C9BCE0",
                                    gridColor="#40334F",
                                    domain=False,
                                    tickColor="#514365"
                                )
                            ),
                            tooltip=[
                                alt.Tooltip(
                                    "Tanggal:N",
                                    title="Tanggal"
                                ),
                                alt.Tooltip(
                                    "Pendapatan:Q",
                                    title="Pendapatan",
                                    format=",.0f"
                                )
                            ]
                        )
                        .properties(
                            height=280,
                            background="transparent"
                        )
                        .configure_view(
                            strokeOpacity=0
                        )
                        .configure_axis(
                            labelFont="Arial",
                            titleFont="Arial",
                            labelFontSize=11,
                            titleFontSize=12
                        )
                    )

                    st.altair_chart(
                        chart,
                        use_container_width=True
                    )

                else:
                    st.info(
                        f"Belum ada data penjualan untuk periode {period.lower()}."
                    )

        # SALES SUMMARY

        with info_col:

            with st.container(border=True):

                st.markdown("#### Ringkasan Penjualan")

                st.metric(
                    "Total Pendapatan",
                    f"Rp{stats['total_revenue']:,}"
                )

                st.metric(
                    "Total Transaksi",
                    stats["total_transactions"]
                )

                average = (
                    int(
                        stats["total_revenue"]
                        / stats["total_transactions"]
                    )
                    if stats["total_transactions"] > 0
                    else 0
                )

                st.metric(
                    "Rata-rata Transaksi",
                    f"Rp{average:,}"
                )

                st.markdown(
                    '<div class="summary-note">'
                    'Ringkasan dihitung berdasarkan data transaksi tersimpan.'
                    '</div>',
                    unsafe_allow_html=True
                )

        st.divider()

        # RECENT TRANSACTIONS

        st.subheader("Transaksi Terbaru")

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
                lambda value: f"Rp{value:,}"
            )

            st.dataframe(
                recent_df,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("Belum ada transaksi.")

    # =================================
    # PRODUCT MANAGEMENT
    # =================================

    elif menu == "Manajemen Produk":

        show_products()

    # =================================
    # CASHIER
    # =================================

    elif menu == "Kasir":

        show_cashier()

    # =================================
    # TRANSACTION HISTORY
    # =================================

    elif menu == "Riwayat Transaksi":

        show_history()
