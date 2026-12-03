
import streamlit as st
import pandas as pd

from database import get_products, save_transaction


def show_cashier():

    st.title("🛒 Menu Kasir")
    st.caption("Kelola transaksi penjualan dan pembayaran pelanggan.")

    # =========================
    # NOTIFIKASI PEMBAYARAN
    # =========================

    if st.session_state.get("payment_success", False):

        st.success("PEMBAYARAN BERHASIL! ✅")

        st.write("Terima kasih. Transaksi telah selesai.")

        st.code(
            st.session_state.get("last_transaction_code", "-")
        )

        st.balloons()
        st.session_state.payment_success = False

    # =========================
    # PERSIAPAN DATA
    # =========================

    products = get_products()

    if not products:
        st.warning("Belum ada produk. Silakan tambahkan produk terlebih dahulu.")
        return

    df = pd.DataFrame(
        products,
        columns=["ID", "Kode", "Nama Produk", "Harga", "Stok"]
    )

    if "cart" not in st.session_state:
        st.session_state.cart = []

    # =========================
    # DAFTAR PRODUK
    # =========================

    st.subheader("📦 Daftar Produk")

    with st.container(border=True):

        search = st.text_input(
            "🔍 Cari Produk",
            placeholder="Masukkan kode atau nama produk..."
        )

        filtered_df = df[
            df["Kode"].astype(str).str.contains(
                search, case=False, na=False
            ) |
            df["Nama Produk"].astype(str).str.contains(
                search, case=False, na=False
            )
        ]

        display_df = filtered_df[
            ["Kode", "Nama Produk", "Harga", "Stok"]
        ].copy()

        display_df["Harga"] = display_df["Harga"].apply(
            lambda x: f"Rp{x:,}"
        )

        st.caption(
            f"Menampilkan {len(filtered_df)} dari {len(df)} produk"
        )

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

    st.divider()

    # =========================
    # TAMBAH PRODUK
    # =========================

    st.subheader("➕ Tambah Produk ke Keranjang")

    product_options = {
        f"{row['Kode']} - {row['Nama Produk']}": row["ID"]
        for _, row in df.iterrows()
        if row["Stok"] > 0
    }

    if product_options:

        with st.container(border=True):

            selected = st.selectbox(
                "Pilih Produk",
                list(product_options.keys()),
                key="pilih_produk_kasir"
            )

            product_id = product_options[selected]

            product = df[
                df["ID"] == product_id
            ].iloc[0]

            existing = next(
                (
                    item for item in st.session_state.cart
                    if item["id"] == product_id
                ),
                None
            )

            current_quantity = (
                existing["quantity"] if existing else 0
            )

            available_stock = (
                int(product["Stok"]) - current_quantity
            )

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Harga Produk",
                    f"Rp{int(product['Harga']):,}"
                )

            with col2:
                st.metric(
                    "Stok Tersedia",
                    available_stock
                )

            if available_stock > 0:

                quantity = st.number_input(
                    "Jumlah Pembelian",
                    min_value=1,
                    max_value=available_stock,
                    value=1,
                    step=1,
                    key="jumlah_produk_kasir"
                )

                if st.button(
                    "➕ Tambah ke Keranjang",
                    use_container_width=True
                ):

                    if existing:
                        existing["quantity"] += int(quantity)

                    else:
                        st.session_state.cart.append({
                            "id": product_id,
                            "code": product["Kode"],
                            "name": product["Nama Produk"],
                            "price": int(product["Harga"]),
                            "quantity": int(quantity)
                        })

                    st.success("Produk berhasil dimasukkan ke keranjang!")
                    st.rerun()

            else:
                st.warning(
                    "Stok produk tidak mencukupi untuk penambahan."
                )

    else:
        st.warning("Semua produk sedang habis.")

    st.divider()

    # =========================
    # KERANJANG BELANJA
    # =========================

    st.subheader("🛍️ Keranjang Belanja")

    if st.session_state.cart:

        st.caption(
            f"{len(st.session_state.cart)} jenis produk dalam keranjang"
        )

        for index, item in enumerate(st.session_state.cart):

            with st.container(border=True):

                col1, col2, col3 = st.columns([3, 2, 1])

                with col1:

                    st.write(f"**{item['name']}**")

                    st.caption(item["code"])

                    st.caption(
                        f"Harga satuan: Rp{item['price']:,}"
                    )

                with col2:

                    current_product = df[
                        df["ID"] == item["id"]
                    ]

                    if current_product.empty:
                        max_stock = item["quantity"]

                    else:
                        max_stock = max(
                            item["quantity"],
                            int(current_product.iloc[0]["Stok"])
                        )

                    new_quantity = st.number_input(
                        "Jumlah",
                        min_value=1,
                        max_value=max_stock,
                        value=int(item["quantity"]),
                        step=1,
                        key=f"cart_qty_{item['id']}"
                    )

                    if new_quantity != item["quantity"]:
                        item["quantity"] = int(new_quantity)
                        st.rerun()

                with col3:

                    st.write("")

                    if st.button(
                        "🗑️",
                        key=f"hapus_cart_{item['id']}",
                        help="Hapus produk dari keranjang"
                    ):

                        st.session_state.cart.pop(index)
                        st.rerun()

                subtotal = (
                    item["price"] * item["quantity"]
                )

                st.caption(
                    f"Subtotal: Rp{subtotal:,}"
                )

        # =========================
        # TOTAL BELANJA
        # =========================

        total = sum(
            item["price"] * item["quantity"]
            for item in st.session_state.cart
        )

        st.divider()

        with st.container(border=True):

            st.caption("TOTAL PEMBAYARAN")

            st.title(f"Rp{total:,}")

            st.caption(
                "Periksa kembali keranjang sebelum memproses pembayaran."
            )

        # =========================
        # PEMBAYARAN
        # =========================

        st.subheader("💵 Pembayaran")

        with st.container(border=True):

            payment = st.number_input(
                "Uang Pembayaran (Rp)",
                min_value=0,
                value=0,
                step=1000,
                key="payment_input"
            )

            change = payment - total

            if payment >= total:

                st.success(
                    f"💰 Kembalian: Rp{change:,}"
                )

                if st.button(
                    "✅ Proses Pembayaran",
                    type="primary",
                    use_container_width=True
                ):

                    try:

                        transaction_code = save_transaction(
                            st.session_state.cart,
                            total,
                            int(payment),
                            int(change)
                        )

                        st.session_state.cart = []

                        st.session_state.payment_success = True

                        st.session_state.last_transaction_code = (
                            transaction_code
                        )

                        st.rerun()

                    except Exception as e:

                        st.error(
                            f"Transaksi gagal: {e}"
                        )

            else:

                shortage = total - payment

                st.warning(
                    f"Uang pembayaran kurang Rp{shortage:,}"
                )

        if st.button(
            "🗑️ Kosongkan Keranjang",
            use_container_width=True
        ):

            st.session_state.cart = []
            st.rerun()

    else:

        with st.container(border=True):
            st.info("🛒 Keranjang masih kosong.")
            st.caption(
                "Pilih produk di atas untuk memulai transaksi."
            )
