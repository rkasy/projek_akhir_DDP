"""
Modul tambahan untuk membuat rekap KasKu Ormawa.
Fungsi di dalam file ini dapat dipanggil dari app.py atau modul lain.
"""


def ringkasan_transaksi(daftar_transaksi):
    """Menghitung total pemasukan, pengeluaran, dan saldo."""
    # Menjumlahkan nominal transaksi yang berjenis pemasukan.
    total_masuk = sum(
        t.nominal for t in daftar_transaksi if t.jenis == "Pemasukan"
    )

    # Menjumlahkan nominal transaksi yang berjenis pengeluaran.
    total_keluar = sum(
        t.nominal for t in daftar_transaksi if t.jenis == "Pengeluaran"
    )

    # Saldo diperoleh dari total pemasukan dikurangi total pengeluaran.
    saldo = total_masuk - total_keluar

    # Mengembalikan hasil dalam dictionary agar mudah digunakan.
    return {
        "total_pemasukan": total_masuk,
        "total_pengeluaran": total_keluar,
        "saldo": saldo,
    }


def rekap_per_kategori(daftar_transaksi):
    """Mengelompokkan total nominal transaksi berdasarkan kategori."""
    # Menyiapkan dictionary kosong untuk menampung hasil rekap.
    hasil = {}

    # Memeriksa setiap transaksi dan menambahkan nominal ke kategorinya.
    for transaksi in daftar_transaksi:
        kategori = transaksi.kategori

        # Membuat kategori baru jika belum pernah ditemukan.
        if kategori not in hasil:
            hasil[kategori] = {"Pemasukan": 0, "Pengeluaran": 0}

        # Menambahkan nominal ke jenis transaksi yang sesuai.
        hasil[kategori][transaksi.jenis] += transaksi.nominal

    # Mengembalikan rekap semua kategori.
    return hasil
