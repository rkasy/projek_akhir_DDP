# File Tambahan KasKu Ormawa

Folder ini berisi modul tambahan yang **belum ada** pada repository awal
https://github.com/rkasy/projek_akhir_DDP

## File tambahan

- `penyimpanan.py`: fungsi untuk menyimpan transaksi ke CSV dan membaca CSV.
- `laporan.py`: fungsi untuk menghitung ringkasan transaksi dan rekap per kategori.

## Cara menambahkan ke proyek yang sudah di-clone

1. Ekstrak ZIP ini.
2. Salin `penyimpanan.py` dan `laporan.py`.
3. Tempel kedua file tersebut ke folder utama `projek_akhir_DDP` milikmu,
   sejajar dengan `app.py` dan `logika.py`.
4. Jangan menghapus atau mengganti `app.py` dan `logika.py` yang asli.
5. Simpan perubahan.

Struktur folder setelah ditambahkan:

```text
projek_akhir_DDP/
├── README.md
├── app.py
├── logika.py
├── penyimpanan.py       # file tambahan
└── laporan.py           # file tambahan
```

## Contoh penggunaan

```python
from penyimpanan import simpan_data, baca_data
from laporan import ringkasan_transaksi, rekap_per_kategori

# Misalnya `data` adalah daftar objek transaksi dari logika.py.
simpan_data(data)                 # Simpan transaksi ke data_transaksi.csv
baris_csv = baca_data()           # Baca isi file CSV
ringkasan = ringkasan_transaksi(data)
rekap = rekap_per_kategori(data)

print(ringkasan)
print(rekap)
```

Catatan: kedua modul tambahan ini berdiri sendiri dan belum otomatis dipanggil
oleh aplikasi Streamlit yang ada. Contoh penggunaan di atas menunjukkan cara
menghubungkannya dari kode aplikasi. File CSV akan dibuat ketika `simpan_data`
dipanggil.
