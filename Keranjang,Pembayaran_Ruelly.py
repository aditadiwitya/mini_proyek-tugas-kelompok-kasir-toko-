#Tulis fungsi pilih_barang(stok) yang menampilkan barang, menerima pilihan nomor dan jumlah, lalu 
# memasukkan barang ke dictionary keranjang. Tangani input yang salah dan stok yang tidak cukup. 
# Jika pengguna mengetik >, kembalikan keranjang jika sudah berisi barang; jika kosong, 
#minta pengguna memilih barang dulu. Gunakan fungsi tampilkan_barang() dan baca_bilangan(), serta jelaskan singkat cara kerja fungsi.

def pilih_barang(stok):
    """Memilih barang dan memastikan jumlahnya tidak melebihi stok."""
    keranjang = {}

    while True:
        tampilkan_barang(stok)

        if keranjang:
            pilihan = input(
                "Barang sudah masuk keranjang. "
                "Pilih nomor barang (ketik > untuk pembayaran): "
            ).strip()
        else:
            pilihan = input("Pilih nomor barang: ").strip()

        if pilihan == ">":
            if keranjang:
                return keranjang

            print("Pilih barang terlebih dahulu.")
            continue

        try:
            nomor = int(pilihan)
        except ValueError:
            print("Masukkan nomor barang yang benar.")
            continue

        barang = next(
            (item for item in BARANG if item["id"] == nomor),
            None,
        )

        if barang is None:
            print("Nomor barang tidak tersedia.")
            continue

        tersedia = stok[nomor] - keranjang.get(nomor, 0)

        if tersedia <= 0:
            print("Barang tersebut habis.")
            continue

        jumlah = baca_bilangan(
            f"Jumlah {barang['nama']} (tersedia {tersedia}): ",
            minimum=1,
        )

        if jumlah > tersedia:
            print(f"Stok tidak mencukupi. Stok tersedia: {tersedia}.")
            continue

        keranjang[nomor] = keranjang.get(nomor, 0) + jumlah
        print(f"{barang['nama']} ditambahkan ke keranjang.")


def hitung_rincian(keranjang):
    """Menghitung subtotal barang dan diskon."""
    rincian = []
    subtotal = 0
    jumlah_barang = 0

    for barang in BARANG:
        jumlah = keranjang.get(barang["id"], 0)

        if jumlah:
            nilai = jumlah * barang["harga"]
            rincian.append({
                **barang,
                "jumlah": jumlah,
                "subtotal": nilai,
            })
            subtotal += nilai
            jumlah_barang += jumlah

    if subtotal > 500000:
        persen = 10
    elif subtotal > 300000:
        persen = 5
    else:
        persen = 0

    diskon = subtotal * persen // 100

    return rincian, subtotal, persen, diskon, jumlah_barang


def tampilkan_rincian(keranjang):
    """Menampilkan rincian belanja dan total pembayaran."""
    rincian, subtotal, persen, diskon, jumlah = hitung_rincian(keranjang)

    print("\nRINCIAN BELANJA")
    print("-" * 72)

    for barang in rincian:
        print(
            f"{barang['nama']} x {barang['jumlah']} "
            f"@ {rupiah(barang['harga'])} = {rupiah(barang['subtotal'])}"
        )

    print("-" * 72)
    print(f"Jumlah barang : {jumlah}")
    print(f"Subtotal      : {rupiah(subtotal)}")
    print(f"Diskon {persen}%     : -{rupiah(diskon)}")
    print(f"Total bayar   : {rupiah(subtotal - diskon)}")

    if persen == 0:
        print("Belanja di atas Rp300.000 untuk mendapatkan diskon.")

    return rincian, subtotal, persen, diskon, jumlah


def proses_pembayaran(total):
    """Memproses pembayaran tunai, QRIS, debit, atau pembatalan."""
    while True:
        print("\nPILIHAN PEMBAYARAN")
        print("1. Tunai")
        print("2. QRIS")
        print("3. Debit")
        print("0. Batal")

        pilihan = baca_bilangan("Pilih metode pembayaran: ", minimum=0)

        if pilihan == 0:
            return None

        if pilihan == 1:
            uang = baca_bilangan(
                f"Uang diterima (minimal {rupiah(total)}): Rp",
                minimum=0,
            )

            if uang < total:
                print("Uang yang diterima kurang.")
                continue

            return {
                "metode": "Tunai",
                "uang": uang,
                "kembalian": uang - total,
            }

        if pilihan in (2, 3):
            metode = "QRIS" if pilihan == 2 else "Debit"
            konfirmasi = input(
                f"Konfirmasi pembayaran {metode} berhasil? (y/n): "
            ).strip().lower()

            if konfirmasi == "y":
                return {
                    "metode": metode,
                    "uang": total,
                    "kembalian": 0,
                }

            if konfirmasi == "n":
                print("Pembayaran belum berhasil.")
            else:
                print("Masukkan y atau n.")

            continue

        print("Pilihan pembayaran tidak tersedia.")


def transaksi(stok):
    """Menjalankan satu transaksi."""
    keranjang = pilih_barang(stok)
    rincian, subtotal, persen, diskon, jumlah = tampilkan_rincian(keranjang)

    if not rincian:
        print("Transaksi kosong.")
        return

    pembayaran = proses_pembayaran(subtotal - diskon)

    if pembayaran is None:
        print("Transaksi dibatalkan. Stok tidak berubah.")
        return

    # Stok berkurang hanya setelah pembayaran berhasil.
    for kode, jumlah_beli in keranjang.items():
        stok[kode] -= jumlah_beli

    cetak_struk(
        rincian,
        subtotal,
        persen,
        diskon,
        jumlah,
        pembayaran,
    )
