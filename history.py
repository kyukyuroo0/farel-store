
import streamlit as st
import pandas as pd

from database import get_transactions, get_transaction_items
from receipt import generate_receipt


def show_history():

    st.title("📋 Riwayat Transaksi")
    st.caption("Pantau seluruh transaksi dan lihat kembali struk pembelian.")

    # =========================
    # MENGAMBIL DATA TRANSAKSI
    # =========================

    transactions = get_transactions()

    if not transactions:
        st.info("Belum ada transaksi.")
        return

    df = pd.DataFrame(
        transactions,
        columns=[
            "ID",
            "Kode Transaksi",
            "Tanggal",
            "Total",
            "Pembayaran",
            "Kembalian"
        ]
    )

    # =========================
    # RINGKASAN TRANSAKSI
    # =========================

    st.subheader("📊 Ringkasan Transaksi")

    total_transaksi = len(df)
    total_pendapatan = df["Total"].sum()
    total_pembayaran = df["Pembayaran"].sum()

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.caption("🛒 TOTAL TRANSAKSI")
            st.metric("Transaksi", total_transaksi)

    with col2:
        with st.container(border=True):
            st.caption("💰 TOTAL PENDAPATAN")
            st.metric(
                "Pendapatan",
                f"Rp{total_pendapatan:,}"
            )

    with col3:
        with st.container(border=True):
            st.caption("💵 TOTAL PEMBAYARAN")
            st.metric(
                "Pembayaran",
                f"Rp{total_pembayaran:,}"
            )

    st.divider()

    # =========================
    # DAFTAR TRANSAKSI
    # =========================

    st.subheader("📑 Daftar Transaksi")

    search = st.text_input(
        "🔍 Cari Transaksi",
        placeholder="Masukkan kode transaksi..."
    )

    filtered_df = df[
        df["Kode Transaksi"].astype(str).str.contains(
            search,
            case=False,
            na=False
        )
    ]

    display_df = filtered_df.drop(columns=["ID"]).copy()

    for column in ["Total", "Pembayaran", "Kembalian"]:
        display_df[column] = display_df[column].apply(
            lambda x: f"Rp{x:,}"
        )

    st.caption(
        f"Menampilkan {len(filtered_df)} dari {len(df)} transaksi"
    )

    if not filtered_df.empty:

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("Transaksi tidak ditemukan.")

    st.divider()

    # =========================
    # DETAIL TRANSAKSI
    # =========================

    st.subheader("🔎 Detail Transaksi")

    options = {
        f"{row['Kode Transaksi']} - {row['Tanggal']}": row["ID"]
        for _, row in df.iterrows()
    }

    selected = st.selectbox(
        "Pilih transaksi yang ingin dilihat",
        list(options.keys()),
        key="detail_transaksi"
    )

    transaction_id = options[selected]

    transaction = df[
        df["ID"] == transaction_id
    ].iloc[0]

    with st.container(border=True):

        st.caption("KODE TRANSAKSI")

        st.subheader(
            f"🧾 {transaction['Kode Transaksi']}"
        )

        st.caption(
            f"📅 Tanggal: {transaction['Tanggal']}"
        )

    # =========================
    # DETAIL BARANG
    # =========================

    st.subheader("📦 Detail Barang")

    items = get_transaction_items(transaction_id)

    item_df = pd.DataFrame(
        items,
        columns=[
            "Produk",
            "Harga",
            "Jumlah",
            "Subtotal"
        ]
    )

    display_items = item_df.copy()

    display_items["Harga"] = display_items["Harga"].apply(
        lambda x: f"Rp{x:,}"
    )

    display_items["Subtotal"] = display_items["Subtotal"].apply(
        lambda x: f"Rp{x:,}"
    )

    st.dataframe(
        display_items,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # =========================
    # RINGKASAN PEMBAYARAN
    # =========================

    st.subheader("💳 Ringkasan Pembayaran")

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):

            st.caption("TOTAL BELANJA")

            st.title(
                f"Rp{transaction['Total']:,}"
            )

    with col2:

        with st.container(border=True):

            st.caption("PEMBAYARAN")

            st.title(
                f"Rp{transaction['Pembayaran']:,}"
            )

    with st.container(border=True):

        st.caption("💰 KEMBALIAN")

        st.title(
            f"Rp{transaction['Kembalian']:,}"
        )

    st.divider()

    # =========================
    # DOWNLOAD STRUK
    # =========================

    st.subheader("📄 Cetak Struk Transaksi")

    st.write(
        "Unduh struk pembelian dalam format TXT "
        "untuk disimpan atau dicetak."
    )

    receipt_text = generate_receipt(
        "FAREL STORE",
        {
            "Kode Transaksi": transaction["Kode Transaksi"],
            "Tanggal": transaction["Tanggal"],
            "Total": transaction["Total"],
            "Pembayaran": transaction["Pembayaran"],
            "Kembalian": transaction["Kembalian"]
        },
        items
    )

    st.download_button(
        label="📥 Download Struk TXT",
        data=receipt_text,
        file_name=f"Struk_{transaction['Kode Transaksi']}.txt",
        mime="text/plain",
        use_container_width=True
    )
