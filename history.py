
import streamlit as st
import pandas as pd

from database import get_transactions, get_transaction_items
from receipt import generate_receipt


def show_history():
    st.title("📋 Riwayat Transaksi")
    st.write("Daftar seluruh transaksi yang pernah dilakukan.")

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

    st.subheader("Daftar Transaksi")

    st.dataframe(
        df.drop(columns=["ID"]),
        use_container_width=True,
        hide_index=True
    )

    st.divider()
    st.subheader("🔎 Detail Transaksi")

    options = {
        f"{row['Kode Transaksi']} - {row['Tanggal']}": row["ID"]
        for _, row in df.iterrows()
    }

    selected = st.selectbox(
        "Pilih transaksi",
        list(options.keys())
    )

    transaction_id = options[selected]

    transaction = df[
        df["ID"] == transaction_id
    ].iloc[0]

    st.write(f"**Kode:** {transaction['Kode Transaksi']}")
    st.write(f"**Tanggal:** {transaction['Tanggal']}")

    items = get_transaction_items(transaction_id)

    item_df = pd.DataFrame(
        items,
        columns=["Produk", "Harga", "Jumlah", "Subtotal"]
    )

    st.subheader("Detail Barang")

    st.dataframe(
        item_df,
        use_container_width=True,
        hide_index=True
    )
    
    
    st.divider()

    st.write(f"**Total Belanja: Rp{transaction['Total']:,}**")
    st.write(f"**Pembayaran: Rp{transaction['Pembayaran']:,}**")
    st.success(
        f"Kembalian: Rp{transaction['Kembalian']:,}"
    )

    # Membuat struk transaksi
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
        label="📄 Download Struk TXT",
        data=receipt_text,
        file_name=f"Struk_{transaction['Kode Transaksi']}.txt",
        mime="text/plain"
    )
