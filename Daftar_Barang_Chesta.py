"""Program kasir sederhana untuk toko sembako di terminal."""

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
    """Mengubah angka menjadi format rupiah."""
    return f"Rp{nilai:,.0f}".replace(",", ".")


def baca_bilangan(prompt, minimum=None):
    """Meminta angka bulat dan mengulang jika masukan tidak sesuai."""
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
    """Menampilkan daftar barang, harga, dan stok."""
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