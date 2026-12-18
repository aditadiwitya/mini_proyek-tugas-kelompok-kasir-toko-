#Program kasir 1B 
#1. Muh. Chesta Adabi (26083000026)
#2. Muh. Habil Muzhaffar (26083000023)
#3. Muh. Ruelly Adiwitya L.S (26083000025)

from datetime import datetime

BARANG = [
    {"id": 1, "nama": "Beras (per 1 kg)", "harga": 20000},
    {"id": 2, "nama": "Minyak goreng 1 liter", "harga": 22000},
    {"id": 3, "nama": "Minyak goreng 2 liter", "harga": 44000},
    {"id": 4, "nama": "Kopi Good Day", "harga": 15000},
    {"id": 5, "nama": "Indomie Goreng (1 bungkus)", "harga": 3500},
    {"id": 6, "nama": "Sabun cair 400 ml", "harga": 20000},
    {"id": 7, "nama": "Gula (1 kg)", "harga": 14000},
]


def rupiah(nilai):
    return f"Rp{nilai:,.0f}".replace(",", ".")


def baca_bilangan(prompt, minimum=None):
    while True:
        try:
            angka = int(input(prompt).strip())

            if minimum is not None and angka < minimum:
                print(f"Masukkan bilangan minimal {minimum}.")
                continue

            return angka
        except ValueError:
            print("Masukan harus berupa bilangan bulat.")


def tampilkan_barang(stok):
    print("\n" + "=" * 72)
    print("DAFTAR BARANG TOKO SEMBAKO")
    print("=" * 72)
    print(f"{'No':<4}{'Nama barang':<32}{'Harga':>18}{'Stok':>12}")
    print("-" * 72)

    for barang in BARANG:
        sisa = stok[barang["id"]]
        teks_stok = str(sisa) if sisa else "Habis"

        print(
            f"{barang['id']:<4}{barang['nama']:<32}"
            f"{rupiah(barang['harga']):>18}{teks_stok:>12}"
        )

    print("=" * 72)
    print("Belanja di atas Rp300.000 mendapatkan diskon 5%.")
    print("Belanja di atas Rp500.000 mendapatkan diskon 10%.")

#Tulis fungsi pilih_barang(stok) yang menampilkan barang, menerima pilihan nomor dan jumlah, lalu 
# memasukkan barang ke dictionary keranjang. Tangani input yang salah dan stok yang tidak cukup. 
# Jika pengguna mengetik >, kembalikan keranjang jika sudah berisi barang; jika kosong, 
#minta pengguna memilih barang dulu. Gunakan fungsi tampilkan_barang() dan baca_bilangan(), serta jelaskan singkat cara kerja fungsi.
def pilih_barang(stok):
    keranjang = {}

    while True:
        tampilkan_barang(stok)

        if keranjang:
            pilihan = input(
                "Barang sudah masuk keranjang. Pilih nomor barang (ketik > untuk pembayaran): "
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


#Tulis fungsi tampilkan_rincian(keranjang) yang memanggil hitung_rincian() untuk mendapatkan rincian barang, subtotal, diskon, dan jumlah. 
#Tampilkan setiap barang beserta harga dan subtotalnya dalam format rupiah, lalu cetak ringkasan belanja. 
#Jika tidak mendapat diskon, tampilkan pesan tentang batas belanja untuk diskon. Kembalikan semua data rincian tersebut.  
def tampilkan_rincian(keranjang):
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


def cetak_struk(rincian, subtotal, persen, diskon, jumlah, pembayaran):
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


def transaksi(stok):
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

#tulis fungsi main() untuk menjalankan program kasir. 
#Buat stok awal setiap barang bernilai 50, tampilkan pesan sambutan, l
#alu jalankan transaksi(stok) berulang kali. 
#Setelah setiap transaksi, tanyakan apakah ada pembeli berikutnya 
#dan validasi jawaban agar hanya menerima y atau n. Jika jawabannya n, tampilkan pesan selesai dan hentikan perulangan. 

def main():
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