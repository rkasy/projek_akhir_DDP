from datetime import date

# Kategori disesuaikan berdasarkan arah arus kas Ormawa
KATEGORI_PEMASUKAN = [
    "Iuran Kas Anggota",
    "Dana Kemahasiswaan / Kampus",
    "Sponsorship / Donasi",
    "Danus (Dana Usaha)",
    "Sisa Anggaran Kegiatan",
    "Pemasukan Lainnya",
]

KATEGORI_PENGELUARAN = [
    "Konsumsi Rapat & Kegiatan",
    "Perlengkapan & Logistik Acara",
    "Percetakan & ATK",
    "Publikasi & Dekorasi",
    "Transportasi & Akomodasi",
    "Honorarium / Sewa Tempat",
    "Pengeluaran Lainnya",
]

KATEGORI_TRANSAKSI = {
    "Pemasukan": KATEGORI_PEMASUKAN,
    "Pengeluaran": KATEGORI_PENGELUARAN,
}


class Transaksi:
    def __init__(self, id_transaksi, tanggal, jenis, kategori, nominal, keterangan):
        self.id_transaksi = id_transaksi
        self.tanggal = str(tanggal)
        self.jenis = jenis  # "Pemasukan" atau "Pengeluaran"
        self.kategori = kategori
        self.nominal = int(nominal)
        self.keterangan = keterangan

    def to_dict(self):
        return {
            "id": self.id_transaksi,
            "tanggal": self.tanggal,
            "jenis": self.jenis,
            "kategori": self.kategori,
            "nominal": self.nominal,
            "keterangan": self.keterangan,
        }


def hitung_saldo_rekursif(daftar_transaksi, indeks=0):
    """Menghitung saldo akhir secara rekursif (Pemasukan menambah, Pengeluaran mengurangi)."""
    if indeks >= len(daftar_transaksi):
        return 0
    item = daftar_transaksi[indeks]
    nilai = item["nominal"] if item["jenis"] == "Pemasukan" else -item["nominal"]
    return nilai + hitung_saldo_rekursif(daftar_transaksi, indeks + 1)


def hitung_ringkasan(daftar_transaksi):
    total_masuk = sum(
        t["nominal"] for t in daftar_transaksi if t["jenis"] == "Pemasukan"
    )
    total_keluar = sum(
        t["nominal"] for t in daftar_transaksi if t["jenis"] == "Pengeluaran"
    )
    saldo = hitung_saldo_rekursif(daftar_transaksi)
    return total_masuk, total_keluar, saldo


def cari_dan_filter(daftar_transaksi, kata_kunci="", jenis="Semua", kategori="Semua"):
    hasil = []
    kata_kunci = kata_kunci.strip().lower()
    for t in daftar_transaksi:
        cocok_jenis = (jenis == "Semua") or (t["jenis"] == jenis)
        cocok_kategori = (kategori == "Semua") or (t["kategori"] == kategori)
        cocok_teks = (
            not kata_kunci
            or kata_kunci in t["keterangan"].lower()
            or kata_kunci in t["kategori"].lower()
            or kata_kunci in t["tanggal"].lower()
        )
        if cocok_jenis and cocok_kategori and cocok_teks:
            hasil.append(t)
    return hasil