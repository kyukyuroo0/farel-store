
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
    st.caption("Kelola produk, pantau persediaan, dan atur stok toko.")

    products = get_products()

    df = pd.DataFrame(
        products,
        columns=["ID", "Kode", "Nama Produk", "Harga", "Stok"]
    )

    # =========================
    # RINGKASAN STOK
    # =========================

    st.subheader("📊 Ringkasan Stok")

    if not df.empty:
        stok_aman = len(df[df["Stok"] > 10])
        stok_menipis = len(
            df[(df["Stok"] >= 1) & (df["Stok"] <= 10)]
        )
        stok_habis = len(df[df["Stok"] == 0])
    else:
        stok_aman = 0
        stok_menipis = 0
        stok_habis = 0

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.caption("🟢 STOK AMAN")
            st.metric("Produk", stok_aman)

    with col2:
        with st.container(border=True):
            st.caption("🟡 STOK MENIPIS")
            st.metric("Produk", stok_menipis)

    with col3:
        with st.container(border=True):
            st.caption("🔴 STOK HABIS")
            st.metric("Produk", stok_habis)

    st.divider()

    # =========================
    # PERINGATAN STOK
    # =========================

    st.subheader("⚠️ Peringatan Persediaan")

    if not df.empty:

        produk_habis = df[df["Stok"] == 0]
        produk_menipis = df[
            (df["Stok"] >= 1) & (df["Stok"] <= 10)
        ]

        if not produk_habis.empty:
            st.error(
                f"{len(produk_habis)} produk sedang kehabisan stok!"
            )

        if not produk_menipis.empty:
            st.warning(
                f"{len(produk_menipis)} produk memiliki stok menipis."
            )

        if not produk_habis.empty or not produk_menipis.empty:

            tabel_peringatan = df[df["Stok"] <= 10].copy()

            tabel_peringatan["Status"] = tabel_peringatan["Stok"].apply(
                lambda x: "Habis" if x == 0 else "Menipis"
            )

            st.dataframe(
                tabel_peringatan[
                    ["Kode", "Nama Produk", "Stok", "Status"]
                ],
                use_container_width=True,
                hide_index=True
            )

        else:
            st.success("Semua stok produk dalam kondisi aman!")

    else:
        st.info("Belum ada produk untuk diperiksa.")

    st.divider()

    # =========================
    # DAFTAR PRODUK
    # =========================

    st.subheader("📋 Daftar Produk")

    if not df.empty:

        col_search, col_info = st.columns([2, 1])

        with col_search:
            search = st.text_input(
                "🔍 Cari Produk",
                placeholder="Masukkan kode atau nama produk..."
            )

        with col_info:
            st.write("")
            st.caption(f"Total {len(df)} produk terdaftar")

        filtered_df = df[
            df["Kode"].str.contains(search, case=False, na=False)
            | df["Nama Produk"].str.contains(
                search, case=False, na=False
            )
        ]

        display_df = filtered_df.drop(columns=["ID"]).copy()

        display_df["Harga"] = display_df["Harga"].apply(
            lambda x: f"Rp{x:,}"
        )

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        if filtered_df.empty:
            st.info("Produk tidak ditemukan.")

    else:
        st.info("Belum ada produk. Silakan tambahkan produk.")

    st.divider()

    # =========================
    # TAMBAH PRODUK
    # =========================

    st.subheader("➕ Tambah Produk")
    st.caption("Masukkan informasi produk baru ke dalam sistem.")

    with st.container(border=True):

        with st.form("form_tambah_produk"):

            col1, col2 = st.columns(2)

            with col1:
                code = st.text_input("Kode Produk")

                price = st.number_input(
                    "Harga Produk (Rp)",
                    min_value=1,
                    step=500
                )

            with col2:
                name = st.text_input("Nama Produk")

                stock = st.number_input(
                    "Stok Produk",
                    min_value=0,
                    step=1
                )

            submit = st.form_submit_button(
                "➕ Tambah Produk",
                use_container_width=True
            )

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

    # =========================
    # EDIT PRODUK
    # =========================

    st.subheader("✏️ Edit Produk")
    st.caption("Ubah informasi produk yang sudah terdaftar.")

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

        with st.container(border=True):

            with st.form("form_edit_produk"):

                col1, col2 = st.columns(2)

                with col1:
                    new_code = st.text_input(
                        "Kode Produk",
                        value=current["Kode"]
                    )

                    new_price = st.number_input(
                        "Harga Produk (Rp)",
                        min_value=1,
                        value=int(current["Harga"]),
                        step=500
                    )

                with col2:
                    new_name = st.text_input(
                        "Nama Produk",
                        value=current["Nama Produk"]
                    )

                    new_stock = st.number_input(
                        "Stok Produk",
                        min_value=0,
                        value=int(current["Stok"]),
                        step=1
                    )

                edit_submit = st.form_submit_button(
                    "💾 Simpan Perubahan",
                    use_container_width=True
                )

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

    else:
        st.info("Belum ada produk yang bisa diedit.")

    st.divider()

    # =========================
    # HAPUS PRODUK
    # =========================

    st.subheader("🗑️ Hapus Produk")
    st.caption("Hapus produk yang tidak lagi dijual.")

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

        with st.container(border=True):

            st.warning(
                "Pastikan produk yang dipilih sudah benar sebelum dihapus."
            )

            if st.button(
                "🗑️ Hapus Produk",
                type="secondary",
                use_container_width=True
            ):

                delete_product(delete_options[selected_delete])

                st.success("Produk berhasil dihapus!")
                st.rerun()

    else:
        st.info("Tidak ada produk yang bisa dihapus.")
