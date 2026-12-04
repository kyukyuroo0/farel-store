
import html
import pandas as pd
import streamlit as st

from database import get_products, save_transaction


# =====================================================
# SESSION STATE
# =====================================================

def initialize_cashier_state():

    defaults = {
        "cart": [],
        "payment_success": False,
        "payment_error": None,
        "last_transaction_code": "-",
        "payment_input": 0,
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


# =====================================================
# FORMAT RUPIAH
# =====================================================

def format_rupiah(value):

    return f"Rp{int(value):,}".replace(",", ".")


# =====================================================
# PAYMENT SUCCESS ANIMATION
# =====================================================

def show_payment_success():

    transaction_code = html.escape(
        str(st.session_state.get("last_transaction_code", "-"))
    )

    success_html = f"""
    <div class="payment-success-card">

        <span class="success-particle p1"></span>
        <span class="success-particle p2"></span>
        <span class="success-particle p3"></span>
        <span class="success-particle p4"></span>
        <span class="success-particle p5"></span>
        <span class="success-particle p6"></span>

        <div class="success-icon-wrap">

            <div class="success-orbit"></div>
            <div class="success-orbit second"></div>

            <div class="success-icon-circle">
                <svg class="success-check" viewBox="0 0 24 24">
                    <path d="M5 12.5L10 17L19 7"></path>
                </svg>
            </div>

        </div>

        <div class="success-title">
            Payment Successful
        </div>

        <div class="success-description">
            Pembayaran berhasil diproses.<br>
            Terima kasih telah berbelanja di FAREL STORE.
        </div>

        <span class="success-status">
            TRANSACTION COMPLETED
        </span>

        <div class="success-transaction">
            TRANSACTION ID<br>
            <code>{transaction_code}</code>
        </div>

    </div>
    """

    # Render HTML directly
    st.html(success_html)

    st.button(
        "Selesai",
        key="close_payment_success",
        use_container_width=True,
        on_click=close_payment_success
    )


def close_payment_success():

    st.session_state.payment_success = False
    st.session_state.payment_error = None


# =====================================================
# PAYMENT PROCESS
# =====================================================

def process_payment():

    # Prevent repeated processing
    if st.session_state.get("payment_success", False):
        return

    cart = st.session_state.get("cart", [])

    if not cart:
        st.session_state.payment_error = (
            "Keranjang belanja masih kosong."
        )
        return

    try:

        # Get latest product data from database
        products = get_products()

        if not products:
            st.session_state.payment_error = (
                "Data produk tidak ditemukan."
            )
            return

        product_df = pd.DataFrame(
            products,
            columns=[
                "ID",
                "Kode",
                "Nama Produk",
                "Harga",
                "Stok"
            ]
        )

        total = 0

        # Validate every product and its stock
        for item in cart:

            quantity = int(item["quantity"])

            if quantity <= 0:
                raise ValueError(
                    f"Jumlah {item['name']} tidak valid."
                )

            current_product = product_df[
                product_df["ID"] == item["id"]
            ]

            if current_product.empty:
                raise ValueError(
                    f"Produk {item['name']} tidak ditemukan."
                )

            stock = int(
                current_product.iloc[0]["Stok"]
            )

            if quantity > stock:
                raise ValueError(
                    f"Stok {item['name']} tidak mencukupi. "
                    f"Stok tersedia: {stock}."
                )

            total += (
                int(item["price"]) * quantity
            )

        # Validate payment
        payment = int(
            st.session_state.get("payment_input", 0)
        )

        if payment < total:
            st.session_state.payment_error = (
                "Uang pembayaran tidak mencukupi."
            )
            return

        change = payment - total

        # Save transaction to database
        transaction_code = save_transaction(
            cart,
            total,
            payment,
            change
        )

        # Update session only after successful saving
        st.session_state.cart = []

        st.session_state.last_transaction_code = (
            transaction_code or "-"
        )

        st.session_state.payment_success = True
        st.session_state.payment_error = None
        st.session_state.payment_input = 0

    except Exception as error:

        st.session_state.payment_error = str(error)


# =====================================================
# LOAD PRODUCTS
# =====================================================

def load_cashier_products():

    products = get_products()

    if not products:
        return None

    return pd.DataFrame(
        products,
        columns=[
            "ID",
            "Kode",
            "Nama Produk",
            "Harga",
            "Stok"
        ]
    )


# =====================================================
# PRODUCT LIST
# =====================================================

def show_product_list(df):

    st.subheader("Daftar Produk")

    with st.container(border=True):

        search = st.text_input(
            "Cari Produk",
            placeholder="Masukkan kode atau nama produk...",
            key="cashier_product_search"
        )

        filtered_df = df[
            df["Kode"].astype(str).str.contains(
                search,
                case=False,
                na=False,
                regex=False
            )
            |
            df["Nama Produk"].astype(str).str.contains(
                search,
                case=False,
                na=False,
                regex=False
            )
        ]

        display_df = filtered_df[
            ["Kode", "Nama Produk", "Harga", "Stok"]
        ].copy()

        display_df["Harga"] = display_df["Harga"].apply(
            format_rupiah
        )

        st.caption(
            f"Menampilkan {len(filtered_df)} dari {len(df)} produk"
        )

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )


# =====================================================
# ADD PRODUCT TO CART
# =====================================================

def show_add_product(df):

    st.subheader("Tambah Produk ke Keranjang")

    product_options = {
        f"{row['Kode']} - {row['Nama Produk']}": row["ID"]
        for _, row in df.iterrows()
        if int(row["Stok"]) > 0
    }

    if not product_options:
        st.warning("Semua produk sedang habis.")
        return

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
                item
                for item in st.session_state.cart
                if item["id"] == product_id
            ),
            None
        )

        current_quantity = (
            int(existing["quantity"])
            if existing else 0
        )

        available_stock = max(
            0,
            int(product["Stok"]) - current_quantity
        )

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Harga Produk",
                format_rupiah(product["Harga"])
            )

        with col2:
            st.metric(
                "Stok Tersedia",
                available_stock
            )

        if available_stock <= 0:
            st.warning("Stok produk tidak mencukupi.")
            return

        quantity = st.number_input(
            "Jumlah Pembelian",
            min_value=1,
            max_value=available_stock,
            value=1,
            step=1,
            key="jumlah_produk_kasir"
        )

        if st.button(
            "Tambah ke Keranjang",
            use_container_width=True,
            key="add_product_to_cart"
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

            st.session_state.payment_error = None

            st.success(
                "Produk berhasil dimasukkan ke keranjang!"
            )

            st.rerun()


# =====================================================
# SHOPPING CART
# =====================================================

def show_shopping_cart(df):

    st.subheader("Keranjang Belanja")

    cart = st.session_state.cart

    if not cart:

        with st.container(border=True):

            st.info("Keranjang masih kosong.")

            st.caption(
                "Pilih produk di atas untuk memulai transaksi."
            )

        return

    st.caption(
        f"{len(cart)} jenis produk dalam keranjang"
    )

    for index, item in enumerate(cart):

        with st.container(border=True):

            col1, col2, col3 = st.columns([3, 2, 1])

            with col1:

                st.write(f"**{item['name']}**")
                st.caption(item["code"])

                st.caption(
                    f"Harga satuan: {format_rupiah(item['price'])}"
                )

            current_product = df[
                df["ID"] == item["id"]
            ]

            stock = (
                int(current_product.iloc[0]["Stok"])
                if not current_product.empty
                else 0
            )

            with col2:

                if stock <= 0:

                    st.warning("Stok habis")

                else:

                    safe_quantity = min(
                        int(item["quantity"]),
                        stock
                    )

                    new_quantity = st.number_input(
                        "Jumlah",
                        min_value=1,
                        max_value=stock,
                        value=safe_quantity,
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
                int(item["price"]) * int(item["quantity"])
            )

            st.caption(
                f"Subtotal: {format_rupiah(subtotal)}"
            )

    total = sum(
        int(item["price"]) * int(item["quantity"])
        for item in cart
    )

    st.divider()

    with st.container(border=True):

        st.caption("TOTAL PEMBAYARAN")

        st.title(format_rupiah(total))

        st.caption(
            "Periksa kembali keranjang sebelum memproses pembayaran."
        )

    show_payment_section(total)


# =====================================================
# PAYMENT SECTION
# =====================================================

def show_payment_section(total):

    st.subheader("Pembayaran")

    with st.container(border=True):

        payment = st.number_input(
            "Uang Pembayaran (Rp)",
            min_value=0,
            value=0,
            step=1000,
            key="payment_input"
        )

        change = int(payment) - int(total)

        if payment >= total:

            st.success(
                f"Kembalian: {format_rupiah(change)}"
            )

            st.button(
                "Proses Pembayaran",
                type="primary",
                use_container_width=True,
                key="process_payment",
                on_click=process_payment
            )

        else:

            shortage = int(total) - int(payment)

            st.warning(
                f"Uang pembayaran kurang {format_rupiah(shortage)}"
            )

    if st.button(
        "Kosongkan Keranjang",
        use_container_width=True,
        key="clear_cart"
    ):

        st.session_state.cart = []
        st.session_state.payment_error = None
        st.rerun()


# =====================================================
# MAIN CASHIER PAGE
# =====================================================

def show_cashier():

    initialize_cashier_state()

    st.title("Menu Kasir")

    st.caption(
        "Kelola transaksi penjualan dan pembayaran pelanggan."
    )

    # Payment success
    if st.session_state.payment_success:

        show_payment_success()

        st.divider()

    # Payment error
    if st.session_state.payment_error:

        st.error(
            st.session_state.payment_error
        )

        st.session_state.payment_error = None

    # Load product data
    df = load_cashier_products()

    if df is None:

        st.warning(
            "Belum ada produk. Silakan tambahkan produk terlebih dahulu."
        )

        return

    # Product section
    show_product_list(df)

    st.divider()

    show_add_product(df)

    st.divider()

    show_shopping_cart(df)
