
def generate_receipt(store_name, transaction, items):
    lines = []

    lines.append("=" * 40)
    lines.append(store_name.center(40))
    lines.append("STRUK PEMBELIAN".center(40))
    lines.append("=" * 40)

    lines.append(f"Kode       : {transaction['Kode Transaksi']}")
    lines.append(f"Tanggal    : {transaction['Tanggal']}")

    lines.append("-" * 40)
    lines.append("DETAIL BARANG")
    lines.append("-" * 40)

    for item in items:
        product_name, price, quantity, subtotal = item

        lines.append(product_name)
        lines.append(f"Rp{price:,} x {quantity} = Rp{subtotal:,}")

    lines.append("-" * 40)
    lines.append(f"Total      : Rp{transaction['Total']:,}")
    lines.append(f"Pembayaran : Rp{transaction['Pembayaran']:,}")
    lines.append(f"Kembalian  : Rp{transaction['Kembalian']:,}")

    lines.append("=" * 40)
    lines.append("Terima kasih telah berbelanja!".center(40))
    lines.append(store_name.center(40))
    lines.append("=" * 40)

    return "\n".join(lines)
