
import streamlit as st
import pandas as pd
import sqlite3

from database import (
    get_products,
    add_product,
    update_product,
    delete_product
)


def show_products():

    st.title("📦 Manajemen Produk")
    st.write("Kelola daftar produk toko kamu.")

    # Mengambil data produk
    products = get_products()

    # Mengubah data menjadi DataFrame
    df = pd.DataFrame(
        products,
        columns=["ID", "Kode", "Nama Produk", "Harga", "Stok"]
    )

    # Menampilkan tabel produk
    st.subheader("Daftar Produk")

    if not df.empty:
        st.dataframe(
            df.drop(columns=["ID"]),
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    # Form tambah produk
    st.subheader("➕ Tambah Produk")

    with st.form("form_tambah_produk"):

        code = st.text_input("Kode Produk")
        name = st.text_input("Nama Produk")
        price = st.number_input(
            "Harga Produk (Rp)",
            min_value=1,
            step=500
        )
        stock = st.number_input(
            "Stok Produk",
            min_value=0,
            step=1
        )

        submit = st.form_submit_button("Tambah Produk")

        if submit:
            if not code.strip() or not name.strip():
                st.error("Kode dan nama produk wajib diisi.")
            else:
                try:
                    add_product(
                        code.strip().upper(),
                        name.strip(),
                        int(price),
                        int(stock)
                    )

                    st.success("Produk berhasil ditambahkan!")
                    st.rerun()

                except sqlite3.IntegrityError:
                    st.error("Kode produk sudah digunakan.")

    st.divider()

    # Form edit produk
    st.subheader("✏️ Edit Produk")

    if not df.empty:

        product_options = {
            f"{row['Kode']} - {row['Nama Produk']}": row["ID"]
            for _, row in df.iterrows()
        }

        selected = st.selectbox(
            "Pilih produk yang ingin diedit",
            list(product_options.keys()),
            key="edit_produk"
        )

        product_id = product_options[selected]

        current = df[df["ID"] == product_id].iloc[0]

        with st.form("form_edit_produk"):

            new_code = st.text_input(
                "Kode Produk",
                value=current["Kode"]
            )

            new_name = st.text_input(
                "Nama Produk",
                value=current["Nama Produk"]
            )

            new_price = st.number_input(
                "Harga Produk",
                min_value=1,
                value=int(current["Harga"]),
                step=500
            )

            new_stock = st.number_input(
                "Stok Produk",
                min_value=0,
                value=int(current["Stok"]),
                step=1
            )

            edit_submit = st.form_submit_button("Simpan Perubahan")

            if edit_submit:
                if not new_code.strip() or not new_name.strip():
                    st.error("Kode dan nama produk wajib diisi.")
                else:
                    try:
                        update_product(
                            product_id,
                            new_code.strip().upper(),
                            new_name.strip(),
                            int(new_price),
                            int(new_stock)
                        )

                        st.success("Produk berhasil diperbarui!")
                        st.rerun()

                    except sqlite3.IntegrityError:
                        st.error("Kode produk sudah digunakan.")

    st.divider()

    # Form hapus produk
    st.subheader("🗑️ Hapus Produk")

    if not df.empty:

        delete_options = {
            f"{row['Kode']} - {row['Nama Produk']}": row["ID"]
            for _, row in df.iterrows()
        }

        selected_delete = st.selectbox(
            "Pilih produk yang ingin dihapus",
            list(delete_options.keys()),
            key="hapus_produk"
        )

        if st.button("Hapus Produk", type="secondary"):
            delete_product(delete_options[selected_delete])

            st.success("Produk berhasil dihapus!")
            st.rerun()
