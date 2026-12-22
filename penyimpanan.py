"""
Modul tambahan untuk menyimpan dan membaca transaksi KasKu Ormawa.
Menambahkan penyimpanan permanen menggunakan format CSV.
"""

import csv
from pathlib import Path

# Menentukan lokasi file CSV di dalam folder proyek.
FILE_DATA = Path(__file__).parent / "data_transaksi.csv"


def simpan_data(daftar_transaksi, nama_file=FILE_DATA):
  """Menyimpan daftar objek transaksi ke file CSV."""
  kolom = ["id", "tanggal", "jenis", "nominal", "kategori", "keterangan"]

  with open(nama_file, "w", newline="", encoding="utf-8") as file:
    penulis = csv.DictWriter(file, fieldnames=kolom)
    penulis.writeheader()

    for transaksi in daftar_transaksi:
      penulis.writerow({
          "id": transaksi["id"],
          "tanggal": transaksi["tanggal"],
          "jenis": transaksi["jenis"],
          "kategori": transaksi["kategori"],
          "nominal": transaksi["nominal"],
          "keterangan": transaksi["keterangan"],
      })


def muat_data(nama_file=FILE_DATA):
  """Membaca data transaksi dari CSV dan mengonversi angka agar sesuai dengan app.py."""
  if not Path(nama_file).exists():
    return []

  hasil = []
  with open(nama_file, "r", newline="", encoding="utf-8") as file:
    pembaca = csv.DictReader(file)
    for baris in pembaca:
      baris["id"] = int(baris["id"])
      baris["nominal"] = int(float(baris["nominal"]))
      hasil.append(baris)
  return hasil


# Alias agar tetap kompatibel jika ada file lain yang memanggil baca_data()
baca_data = muat_data
