"""
Modul tambahan untuk menyimpan dan membaca transaksi KasKu Ormawa.
File ini TIDAK ada pada repository awal; modul ini menambahkan
penyimpanan permanen menggunakan format CSV.
"""

import csv
from pathlib import Path

# Menentukan lokasi file CSV di dalam folder proyek.
FILE_DATA = Path(__file__).parent / "data_transaksi.csv"


def simpan_data(daftar_transaksi, nama_file=FILE_DATA):
    """Menyimpan daftar objek transaksi ke file CSV."""
    # Menentukan kolom yang akan disimpan.
    kolom = ["id", "tanggal", "jenis", "nominal", "kategori", "keterangan"]

    # Membuka file dalam mode tulis; newline='' mencegah baris kosong tambahan.
    with open(nama_file, "w", newline="", encoding="utf-8") as file:
        # DictWriter mengubah setiap transaksi menjadi satu baris CSV.
        penulis = csv.DictWriter(file, fieldnames=kolom)
        penulis.writeheader()

        # Mengambil atribut dari setiap objek transaksi.
        for transaksi in daftar_transaksi:
            penulis.writerow({
                "id": transaksi["id"],
                "tanggal": transaksi["tanggal"],
                "jenis": transaksi["jenis"],
                "kategori": transaksi["kategori"],
                "nominal": transaksi["nominal"],
                "keterangan": transaksi["keterangan"],
            })


def baca_data(nama_file=FILE_DATA):
    """Membaca data transaksi dari CSV dan mengembalikan daftar kamus."""
    # Jika file belum tersedia, kembalikan daftar kosong.
    if not Path(nama_file).exists():
        return []

    # Membaca seluruh baris CSV sebagai daftar dictionary.
    with open(nama_file, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))
