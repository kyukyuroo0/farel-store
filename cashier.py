
import streamlit as st
import pandas as pd

from database import get_products, save_transaction


def show_cashier():
    st.title("🛒 Menu Kasir")

    if st.session_state.get("payment_success", False):
        st.success("PEMBAYARAN BERHASIL! ✅")
        st.write("Terima kasih. Transaksi telah selesai.")
        st.balloons()
        st.session_state.payment_success = False

    st.write("Pilih produk dan masukkan ke keranjang belanja.")

    products = get_products()

    if not products:
        st.warning("Belum ada produk.")
        return

    df = pd.DataFrame(
        products,
        columns=["ID", "Kode", "Nama Produk", "Harga", "Stok"]
    )

    st.subheader("Daftar Produk")

    st.dataframe(
        df[["Kode", "Nama Produk", "Harga", "Stok"]],
        use_container_width=True,
        hide_index=True
    )

    if "cart" not in st.session_state:
        st.session_state.cart = []

    st.divider()
    st.subheader("➕ Tambah Produk ke Keranjang")

    product_options = {
        f"{row['Kode']} - {row['Nama Produk']}": row["ID"]
        for _, row in df.iterrows()
        if row["Stok"] > 0
    }

    if product_options:
        selected = st.selectbox(
            "Pilih produk",
            list(product_options.keys())
        )

        product_id = product_options[selected]
        product = df[df["ID"] == product_id].iloc[0]

        quantity = st.number_input(
            "Jumlah pembelian",
            min_value=1,
            max_value=int(product["Stok"]),
            value=1,
            step=1
        )

        if st.button("Tambah ke Keranjang"):
            existing = next(
                (item for item in st.session_state.cart
                 if item["id"] == product_id),
                None
            )

            current_quantity = existing["quantity"] if existing else 0

            if current_quantity + quantity > int(product["Stok"]):
                st.error("Jumlah pembelian melebihi stok!")

            elif existing:
                existing["quantity"] += int(quantity)
                st.success("Jumlah produk berhasil ditambahkan!")

            else:
                st.session_state.cart.append({
                    "id": product_id,
                    "code": product["Kode"],
                    "name": product["Nama Produk"],
                    "price": int(product["Harga"]),
                    "quantity": int(quantity)
                })

                st.success("Produk berhasil dimasukkan ke keranjang!")

    else:
        st.warning("Semua produk sedang habis.")

    st.divider()
    st.subheader("🛍️ Keranjang Belanja")

    if st.session_state.cart:

        cart_data = []

        for item in st.session_state.cart:
            cart_data.append({
                "Kode": item["code"],
                "Produk": item["name"],
                "Harga": item["price"],
                "Jumlah": item["quantity"],
                "Subtotal": item["price"] * item["quantity"]
            })

        cart_df = pd.DataFrame(cart_data)

        st.dataframe(
            cart_df,
            use_container_width=True,
            hide_index=True
        )

        total = sum(
            item["price"] * item["quantity"]
            for item in st.session_state.cart
        )

        st.subheader(f"Total Belanja: Rp{total:,}")

        st.divider()
        st.subheader("💵 Pembayaran")

        payment = st.number_input(
            "Uang Pembayaran (Rp)",
            min_value=0,
            value=0,
            step=1000
        )

        if payment >= total:
            change = payment - total

            st.success(f"Kembalian: Rp{change:,}")

            if st.button("Proses Pembayaran"):
                try:
                    transaction_code = save_transaction(
                        st.session_state.cart,
                        total,
                        int(payment),
                        int(payment - total)
                    )
                    st.session_state.cart = []
                    st.success("✅ PEMBAYARAN BERHASIL!")
                    st.write("Terima kasih telah berbelanja di SimplePOS.")
                    st.write(f"Kode Transaksi: {transaction_code}")
                    st.balloons()

                except Exception as e:
                    st.error(f"Transaksi gagal: {e}")    

        else:
            shortage = total - payment
            st.warning(f"Uang kurang: Rp{shortage:,}")

        if st.button("Kosongkan Keranjang"):
            st.session_state.cart = []
            st.rerun()

    else:
        st.info("Keranjang masih kosong.")
