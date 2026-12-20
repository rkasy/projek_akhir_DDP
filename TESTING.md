# Laporan Pengujian Aplikasi (Testing) — KasKu Ormawa

Dokumen ini berisi hasil pengujian fungsional menggunakan metode **Black-Box Testing** terhadap aplikasi manajemen kas organisasi **KasKu Ormawa**.

## 1. Catatan Pengujian Lingkungan (Environment)
* **Temuan Awal:** Library `pandas` dan `streamlit` belum terinstal otomatis jika hanya mengandalkan `requirements.txt` awal, sehingga memunculkan `ModuleNotFoundError: No module named 'pandas'`.
* **Solusi:** Instalasi manual menggunakan perintah `pip install pandas streamlit`.

---

## 2. Tabel Hasil Pengujian (Benar / Salah)

| ID | Menu / Fitur | Skenario Uji | Hasil yang Diharapkan | Hasil Aktual | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **TC-01** | **Saldo & Rekap** | Membuka halaman utama saat belum ada transaksi | Menampilkan Total Pemasukan, Pengeluaran, dan Saldo Akhir `Rp 0` | Tampil `Rp 0` dengan notifikasi informasi yang jelas | **Benar (Pass)** |
| **TC-02** | **Tambah** (Pemasukan) | Input kategori *Iuran Kas Anggota*, nominal `10000`, lalu simpan | Data tersimpan permanen & saldo bertambah tanpa error | Data masuk ke sesi sementara, namun muncul *crash* `AttributeError` di `penyimpanan.py` | **Salah (Fail)** |
| **TC-03** | **Ubah** | Mengubah nominal/data transaksi yang sudah ada lalu simpan | Data terbarui di tabel rekap & tersimpan permanen tanpa error | Data terbarui di sesi sementara, namun muncul *crash* `AttributeError` yang sama saat menyimpan | **Salah (Fail)** |
| **TC-04** | **Cari & Filter** | Mencari dan menyaring data transaksi pada sesi aktif | Menampilkan data transaksi yang sesuai dengan kriteria filter | Pencarian dan filter berjalan lancar menampilkan data sesuai input | **Benar (Pass)** |
| **TC-05** | **Hapus** | Menghapus data transaksi yang ada di daftar | Data terhapus dari rekap dan saldo akhir menyesuaikan kembali | Data berhasil dihapus dari tampilan rekap sesi aktif | **Benar (Pass)** |
| **TC-06** | **Persistensi Data** | Melakukan *Refresh* (`F5`) pada *browser* setelah menambah data | Data transaksi tetap tersimpan dan tidak hilang | Data hilang (kembali ke `Rp 0`) akibat kegagalan fungsi simpan permanen (`TC-02`) | **Salah (Fail)** |

---

## 3. Analisis Teknis *Bug* (Temuan Utama)
* **Pesan Error:** `AttributeError: 'dict' object has no attribute 'id'`
* **Lokasi Kode:** File `penyimpanan.py` baris ke-28 (`"id": transaksi.id,`) yang dipanggil oleh `app.py` baris ke-165 (`simpan_semua(st.session_state.transaksi)`).
* **Penyebab:** Data transaksi di dalam `st.session_state.transaksi` bertipe kamus (`dict`), bukan objek `class Transaksi` (yang di `logika.py` atributnya bernama `id_transaksi`). Akibatnya, pemanggilan menggunakan notasi titik (`transaksi.id`) menyebabkan program gagal menulis data ke penyimpanan permanen meskipun tampilan UI (`session_state`) berhasil diperbarui.
* **Rekomendasi Perbaikan:** Ubah akses atribut pada `penyimpanan.py` baris ke-28 agar membaca format `dict` (misalnya `transaksi["id_transaksi"]` atau `transaksi.get("id")`) sesuai struktur data yang dikirim oleh `app.py`.
