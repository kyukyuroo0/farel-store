
def generate_receipt(store_name, transaction, items):
    lines = []

    width = 40

    # =========================
    # HEADER TOKO
    # =========================
    lines.append("=" * width)
    lines.append(store_name.upper().center(width))
    lines.append("SISTEM INFORMASI KASIR".center(width))
    lines.append("STRUK PEMBELIAN".center(width))
    lines.append("=" * width)

    # =========================
    # INFORMASI TRANSAKSI
    # =========================
    lines.append(f"Kode Transaksi : {transaction['Kode Transaksi']}")
    lines.append(f"Tanggal        : {transaction['Tanggal']}")

    lines.append("-" * width)
    lines.append("DETAIL PEMBELIAN".center(width))
    lines.append("-" * width)

    # =========================
    # DAFTAR BARANG
    # =========================
    for item in items:
        product_name, price, quantity, subtotal = item

        lines.append(product_name)
        lines.append(f"{price:,} x {quantity}".ljust(20) + f"Rp{subtotal:,}".rjust(20))

    # =========================
    # TOTAL PEMBAYARAN
    # =========================
    lines.append("-" * width)

    lines.append(
        "TOTAL".ljust(20) +
        f"Rp{transaction['Total']:,}".rjust(20)
    )

    lines.append(
        "PEMBAYARAN".ljust(20) +
        f"Rp{transaction['Pembayaran']:,}".rjust(20)
    )

    lines.append(
        "KEMBALIAN".ljust(20) +
        f"Rp{transaction['Kembalian']:,}".rjust(20)
    )

    # =========================
    # FOOTER
    # =========================
    lines.append("=" * width)
    lines.append("TERIMA KASIH".center(width))
    lines.append("TELAH BERBELANJA DI".center(width))
    lines.append(store_name.upper().center(width))
    lines.append("SEMOGA HARI ANDA MENYENANGKAN".center(width))
    lines.append("=" * width)

    return "\n".join(lines)
