# 🧪 Laporan Hasil Pengujian — KasKu Ormawa

Pengujian dilakukan pada aplikasi **KasKu Ormawa** yang sudah ter-*deploy* di Streamlit Cloud, dengan menjalankan skenario seperti yang akan dilakukan pengguna.

**Data awal:** Belum ada transaksi yang tersimpan (data kosong), total pemasukan Rp0, total pengeluaran Rp0, dan saldo Rp0.

| ID | Fitur | Skenario | Data uji | Hasil yang diharapkan | Hasil nyata | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **S01** | **Saldo & Rekap** | **Normal:** Membuka halaman utama saat data masih kosong | Tidak ada input (halaman awal) | Saldo tampil sebesar Rp0 dengan rapi | Saldo tampil sebesar Rp0 dengan rapi | **Lulus** |
| **S02** | **Tambah Pemasukan** | **Normal:** Mengisi form pemasukan dengan data wajar, lalu klik Simpan | Jenis: Pemasukan, Kategori: Iuran Kas Anggota, Nominal: `10000` | Data tersimpan tanpa error dan saldo bertambah menjadi Rp10.000 | Data berhasil tersimpan tanpa pesan error dan saldo bertambah menjadi Rp10.000 | **Lulus** |
| **S03** | **Tambah Pengeluaran** | **Normal:** Mengisi form pengeluaran dengan data wajar, lalu klik Simpan | Jenis: Pengeluaran, Kategori: Konsumsi, Nominal: `5000` | Data tersimpan tanpa error dan saldo berkurang menjadi Rp5.000 | Data berhasil tersimpan tanpa pesan error dan saldo berkurang menjadi Rp5.000 | **Lulus** |
| **S04** | **Tambah Pemasukan** | **Salah:** Mengisi nominal dengan angka negatif | Jenis: Pemasukan, Kategori: Iuran Kas Anggota, Nominal: `-50000` | Sistem menolak input tidak valid dan transaksi tidak disimpan | Tombol Simpan nonaktif (tidak bisa dipencet) sehingga data tidak tersimpan dan saldo tetap | **Lulus** |
| **S05** | **Ubah Transaksi** | **Normal:** Mengedit nominal transaksi yang sudah diinput lalu klik Simpan | Ubah nominal pemasukan menjadi `15000` | Data transaksi berubah tanpa pesan error | Data transaksi berhasil diperbarui dan tersimpan tanpa pesan error | **Lulus** |
| **S06** | **Cari & Filter** | **Normal:** Mencari data transaksi menggunakan kata kunci | Kata kunci: `Iuran` | Menampilkan daftar transaksi yang sesuai dengan kata kunci | Pencarian berfungsi normal dan menampilkan data yang dicari tanpa error | **Lulus** |
| **S07** | **Hapus Transaksi** | **Normal:** Menghapus data transaksi yang ada | Klik tombol Hapus pada salah satu transaksi | Data terhapus dari tabel tanpa pesan error | Data berhasil terhapus dari tabel dan file penyimpanan tanpa pesan error | **Lulus** |
| **S08** | **Persistensi Data** | **Normal:** Melakukan *refresh* browser (F5) setelah menambah/menghapus data | Tekan F5 pada browser | Perubahan data transaksi tetap tersimpan permanen | Semua data transaksi dan saldo tetap tersimpan permanen setelah browser di-*refresh* | **Lulus** |

---

## 📸 Bukti Pengujian

![Bukti Pengujian KasKu Ormawa](bukti%20ss%20yang%20suda%20terdeploy.png)  
**Skenario S01:** Tampilan halaman utama aplikasi KasKu Ormawa yang sudah ter-*deploy* pada alamat `.streamlit.app` saat kondisi awal; saldo dan rekap transaksi tampil sebesar Rp0 dengan rapi tanpa pesan error.

**Ringkasan:** 8 dari 8 skenario lulus (setelah dilakukan perbaikan).

---

## 🛠️ Perbaikan Kasus yang Gagal

Kegagalan pada skenario S02 (Tambah Pemasukan), S03 (Tambah Pengeluaran), S05 (Ubah Transaksi), S07 (Hapus Transaksi), dan S08 (Persistensi Data) disebabkan oleh satu akar masalah yang sama pada file `penyimpanan.py` baris ke-28, yaitu error `AttributeError: 'dict' object has no attribute 'id'`. Saat pengguna menambah, mengubah, atau menghapus data, aplikasi berhasil memperbarui tampilan sementara di memori layar (`session_state`), tetapi selalu gagal saat mencoba menulis ulang perubahan tersebut ke file penyimpanan permanen (CSV/JSON), sehingga muncul kotak error merah dan data hilang ketika browser di-*refresh*.

### Cara Memperbaikinya:
1. Mengubah cara akses atribut di file `penyimpanan.py` baris ke-28 agar sesuai dengan struktur tipe data `dictionary` yang dikirim oleh `app.py`, yaitu mengganti pemanggilan `.id` menjadi `transaksi["id"]` atau `transaksi.get("id")`.
2. Memastikan `streamlit` dan `pandas` terdaftar di file `requirements.txt` agar proses *deploy* berjalan lancar.
