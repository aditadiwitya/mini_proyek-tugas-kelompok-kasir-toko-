def cetak_struk(rincian, subtotal, persen, diskon, jumlah, pembayaran):
    """Mencetak struk setelah pembayaran berhasil."""
    total = subtotal - diskon

    print("\n" + "=" * 60)
    print("              TOKO SEMBAKO - STRUK")
    print("=" * 60)
    print("Tanggal/jam:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))

    for barang in rincian:
        print(
            f"{barang['nama']} x {barang['jumlah']} "
            f"= {rupiah(barang['subtotal'])}"
        )

    print("-" * 60)
    print(f"Jumlah barang : {jumlah}")
    print(f"Subtotal      : {rupiah(subtotal)}")
    print(f"Diskon {persen}%     : -{rupiah(diskon)}")
    print(f"Total bayar   : {rupiah(total)}")
    print(f"Pembayaran    : {pembayaran['metode']}")
    print(f"Uang diterima : {rupiah(pembayaran['uang'])}")

    if pembayaran["metode"] == "Tunai":
        print(f"Kembalian     : {rupiah(pembayaran['kembalian'])}")

    print("=" * 60)
    print("Terima kasih sudah berbelanja!")

#Tulis fungsi main() untuk menjalankan program kasir. 
#Buat stok awal setiap barang bernilai 50, tampilkan pesan sambutan, l
#alu jalankan transaksi(stok) berulang kali. 
#Setelah setiap transaksi, tanyakan apakah ada pembeli berikutnya 
#dan validasi jawaban agar hanya menerima y atau n. Jika jawabannya n, tampilkan pesan selesai dan hentikan perulangan. 


def main():
    """Menjalankan program dan melayani pembeli berikutnya."""
    # Stok hanya tersimpan selama program berjalan.
    stok = {barang["id"]: 50 for barang in BARANG}

    print("Selamat datang di Program Kasir Toko Sembako")

    while True:
        transaksi(stok)

        lagi = input("\nAda pembeli berikutnya? (y/n): ").strip().lower()

        while lagi not in ("y", "n"):
            lagi = input(
                "Masukkan y untuk ya atau n untuk tidak: "
            ).strip().lower()

        if lagi == "n":
            print("Program kasir selesai.")
            break


if __name__ == "__main__":
    main()