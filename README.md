# 💰 KasKu Ormawa

Aplikasi pencatatan keuangan dan kas organisasi mahasiswa (Ormawa) berbasis web yang dibangun menggunakan Python dan Streamlit. Aplikasi ini memudahkan pengurus dalam mencatat pemasukan, pengeluaran, memantau saldo secara *real-time*, serta menyimpan riwayat transaksi secara permanen.

## ✨ Fitur Utama
* **Dashboard Saldo & Rekap:** Menampilkan total pemasukan, total pengeluaran, dan sisa saldo terkini secara otomatis.
* **Tambah Transaksi:** Mencatat pemasukan dan pengeluaran berdasarkan kategori (misalnya Iuran Kas Anggota, Konsumsi, dll.) dengan validasi nominal agar tidak bernilai negatif.
* **Ubah & Hapus Transaksi:** Memperbarui atau menghapus data transaksi yang sudah tersimpan.
* **Cari & Filter:** Memudahkan pencarian riwayat transaksi berdasarkan kata kunci tertentu.
* **Persistensi Data:** Menyimpan seluruh riwayat transaksi secara permanen ke dalam file penyimpanan (`data_transaksi.csv`), sehingga data tetap aman meskipun halaman di-*refresh*.

---

## 📁 Struktur Proyek
```text
├── app.py               # File utama antarmuka aplikasi Streamlit
├── logika.py            # Logika perhitungan saldo dan validasi transaksi
├── penyimpanan.py       # Pengelolaan baca/tulis data ke penyimpanan permanen
├── laporan.py           # Pengolahan tampilan rekap dan filter laporan
├── data_transaksi.csv   # File penyimpanan data transaksi
├── requirements.txt     # Daftar pustaka (library) Python yang dibutuhkan
├── TESTING.md           # Dokumentasi hasil pengujian aplikasi (Black-Box Testing)
└── README.md            # Dokumentasi utama proyek
```

---

## 🚀 Cara Menjalankan di Komputer Lokal

1. **Clone repositori ini:**
   ```bash
   git clone https://github.com/rkasy/projek_akhir_DDP.git
   cd projek_akhir_DDP
   ```

2. **Install pustaka (*library*) yang dibutuhkan:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan aplikasi Streamlit:**
   ```bash
   streamlit run app.py
   ```

---

## 🧪 Pengujian & Dokumentasi

Aplikasi ini telah melalui tahap pengujian fungsional (uji skenario benar dan salah) pada versi yang telah ter-*deploy* di Streamlit Cloud.

* **Ringkasan Hasil:** 8 dari 8 skenario pengujian berhasil dilalui (**Lulus**).
* **Laporan Lengkap & Bukti Screenshot:** Lihat selengkapnya pada dokumen [Laporan Hasil Pengujian (TESTING.md)](TESTING.md).
