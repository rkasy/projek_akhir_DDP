# KasKu Ormawa — Manajemen Kas Organisasi

Aplikasi berbasis web menggunakan **Python** dan **Streamlit** untuk membantu organisasi mahasiswa (Ormawa) mencatat, merekap, mencari, dan mengelola arus kas pemasukan maupun pengeluaran secara terstruktur.

## Fitur Utama
* **Saldo & Rekap:** Menampilkan ringkasan Total Pemasukan, Total Pengeluaran, dan Saldo Akhir secara *real-time*.
* **Tambah Transaksi:** Pencatatan pemasukan dan pengeluaran berdasarkan kategori khusus arus kas Ormawa.
* **Ubah Data:** Memperbarui rincian atau nominal transaksi yang telah tercatat.
* **Hapus Data:** Menghapus transaksi yang tidak valid atau salah input.
* **Cari & Filter:** Memudahkan pencarian riwayat transaksi tertentu.

## Struktur Proyek
* `app.py` — Antarmuka utama web menggunakan Streamlit.
* `logika.py` — Definisi kategori arus kas dan struktur kelas transaksi.
* `penyimpanan.py` — Modul pengelolaan penyimpanan data transaksi.
* `laporan.py` — Modul pengolahan rekapitulasi dan laporan kas.
* `TESTING.md` — Dokumentasi hasil pengujian (*Black-Box Testing*) dan laporan *bug*.

## Cara Menjalankan Aplikasi
1. **Clone repositori ini:**
   ```bash
   git clone https://github.com/rkasy/projek_akhir_DDP.git
   cd projek_akhir_DDP
   ```
2. **Install library yang dibutuhkan:**
   ```bash
   pip install streamlit pandas
   ```
   *(Atau jalankan `pip install -r requirements.txt` jika daftar pustaka sudah diperbarui).*
3. **Jalankan aplikasi:**
   ```bash
   streamlit run app.py
   ```
4. Jika muncul permintaan *Email* di terminal pada saat pertama kali dijalankan, cukup tekan **Enter** untuk melewatinya. Aplikasi akan otomatis terbuka di browser pada alamat `http://localhost:8501`.

## Pengujian & Dokumentasi
Hasil pengujian fungsional (*Uji Benar/Salah*) serta analisis temuan *bug* dapat dilihat secara lengkap pada file [TESTING.md](./TESTING.md).


