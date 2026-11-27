from datetime import date


class Transaksi:
    def __init__(self, id_trx, tanggal, jenis, nominal, kategori, keterangan):
        self.id, self.tanggal, self.jenis = id_trx, str(tanggal), jenis
        self.nominal, self.kategori, self.keterangan = int(nominal), kategori, keterangan

    def nilai(self):
        return self.nominal


class Pemasukan(Transaksi):
    def __init__(self, id_trx, tanggal, nominal, kategori, keterangan):
        super().__init__(id_trx, tanggal, "Pemasukan", nominal, kategori, keterangan)


class Pengeluaran(Transaksi):
    def __init__(self, id_trx, tanggal, nominal, kategori, keterangan):
        super().__init__(id_trx, tanggal, "Pengeluaran", nominal, kategori, keterangan)

    def nilai(self):
        return -self.nominal


def muat_data():
    return [
        Pemasukan("TRX-01", date(2026, 11, 1), 500000, "Iuran", "Iuran kas pengurus"),
        Pengeluaran("TRX-02", date(2026, 11, 5), 150000, "Konsumsi", "Rapat panitia"),
    ]


def valid(nominal, kategori, keterangan):
    return nominal > 0 and kategori.strip() != "" and keterangan.strip() != ""


def hitung_saldo(daftar, i=0):
    if i >= len(daftar):
        return 0
    return daftar[i].nilai() + hitung_saldo(daftar, i + 1)