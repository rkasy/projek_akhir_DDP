from datetime import date
import pandas as pd
import streamlit as st

from logika import (
    KATEGORI_PEMASUKAN,
    KATEGORI_PENGELUARAN,
    KATEGORI_TRANSAKSI,
    Transaksi,
    cari_dan_filter,
    hitung_ringkasan,
)

# Integrasi aman dengan modul penyimpanan.py & laporan.py milik tim
try:
    import penyimpanan
except ImportError:
    penyimpanan = None

try:
    import laporan
except ImportError:
    laporan = None


st.set_page_config(page_title="KasKu Ormawa", page_icon="💰", layout="wide")


def muat_awal():
    if penyimpanan and hasattr(penyimpanan, "muat_data"):
        return penyimpanan.muat_data()
    return []


def simpan_semua(data):
    if penyimpanan and hasattr(penyimpanan, "simpan_data"):
        penyimpanan.simpan_data(data)


if "transaksi" not in st.session_state:
    st.session_state.transaksi = muat_awal()

st.title("💰 KasKu Ormawa — Manajemen Kas Organisasi")

menu = st.sidebar.selectbox(
    "Menu",
    ["Saldo & Rekap", "Tambah", "Ubah", "Hapus", "Cari & Filter"],
)

data_kas = st.session_state.transaksi

# ==========================================
# 1. SALDO & REKAP
# ==========================================
if menu == "Saldo & Rekap":
    st.subheader("📊 Saldo & Rekapitulasi Kas")
    total_masuk, total_keluar, saldo = hitung_ringkasan(data_kas)

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Pemasukan", f"Rp {total_masuk:,.0f}".replace(",", "."))
    col2.metric("Total Pengeluaran", f"Rp {total_keluar:,.0f}".replace(",", "."))
    col3.metric("Saldo Akhir", f"Rp {saldo:,.0f}".replace(",", "."))

    st.divider()

    if data_kas:
        df = pd.DataFrame(data_kas)
        st.dataframe(df, use_container_width=True, hide_index=True)

        # Rekap per kategori (Masuk vs Keluar)
        col_kiri, col_kanan = st.columns(2)
        with col_kiri:
            st.markdown("**Rincian Sumber Pemasukan**")
            df_masuk = df[df["jenis"] == "Pemasukan"]
            if not df_masuk.empty:
                st.dataframe(
                    df_masuk.groupby("kategori", as_index=False)["nominal"].sum(),
                    use_container_width=True,
                    hide_index=True,
                )
            else:
                st.info("Belum ada data pemasukan.")

        with col_kanan:
            st.markdown("**Rincian Keperluan Pengeluaran**")
            df_keluar = df[df["jenis"] == "Pengeluaran"]
            if not df_keluar.empty:
                st.dataframe(
                    df_keluar.groupby("kategori", as_index=False)["nominal"].sum(),
                    use_container_width=True,
                    hide_index=True,
                )
            else:
                st.info("Belum ada data pengeluaran.")

        # Tombol ekspor CSV bawaan
        csv_data = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇️ Unduh Rekap Kas (CSV)",
            data=csv_data,
            file_name="rekap_kasku_ormawa.csv",
            mime="text/csv",
        )
    else:
        st.info("Belum ada transaksi tercatat. Silakan tambahkan melalui menu **Tambah**.")

# ==========================================
# 2. TAMBAH TRANSAKSI (PEMASUKAN & PENGELUARAN)
# ==========================================
elif menu == "Tambah":
    st.subheader("➕ Tambah Transaksi Baru")

    # Ditaruh di luar st.form agar kategori otomatis berubah saat jenis diganti
    jenis = st.radio(
        "Jenis Transaksi",
        ["Pemasukan", "Pengeluaran"],
        horizontal=True,
    )

    daftar_kategori = KATEGORI_TRANSAKSI[jenis]
    label_ket = (
        "Sumber Dana / Keterangan Pemasukan"
        if jenis == "Pemasukan"
        else "Keperluan / Keterangan Pengeluaran"
    )
    contoh_ket = (
        "Contoh: Iuran kas bulan Desember 25 anggota"
        if jenis == "Pemasukan"
        else "Contoh: Beli konsumsi rapat pleno & cetak banner"
    )

    with st.form("form_tambah", clear_on_submit=True):
        tanggal = st.date_input("Tanggal Transaksi", value=date.today())
        kategori = st.selectbox(
            "Kategori (Sumber Dana)" if jenis == "Pemasukan" else "Kategori (Keperluan)",
            daftar_kategori,
        )
        nominal = st.number_input("Nominal (Rp)", min_value=1000, step=1000, value=10000)
        keterangan = st.text_input(label_ket, placeholder=contoh_ket)

        simpan = st.form_submit_button("Simpan Transaksi")

        if simpan:
            if not keterangan.strip():
                st.warning("Keterangan transaksi wajib diisi.")
            else:
                _, _, saldo_sekarang = hitung_ringkasan(data_kas)
                if jenis == "Pengeluaran" and nominal > saldo_sekarang:
                    st.error(
                        f"Saldo kas tidak mencukupi! Saldo saat ini: Rp {saldo_sekarang:,.0f}".replace(
                            ",", "."
                        )
                    )
                else:
                    id_baru = max([t["id"] for t in data_kas], default=0) + 1
                    trx = Transaksi(
                        id_transaksi=id_baru,
                        tanggal=tanggal,
                        jenis=jenis,
                        kategori=kategori,
                        nominal=nominal,
                        keterangan=keterangan.strip(),
                    )
                    st.session_state.transaksi.append(trx.to_dict())
                    simpan_semua(st.session_state.transaksi)
                    st.success(f"Transaksi {jenis} ({kategori}) berhasil disimpan!")

# ==========================================
# 3. UBAH TRANSAKSI
# ==========================================
elif menu == "Ubah":
    st.subheader("✏️ Ubah Data Transaksi")

    if not data_kas:
        st.info("Belum ada data transaksi untuk diubah.")
    else:
        opsi_id = {
            f"#{t['id']} | {t['tanggal']} | {t['jenis']} - {t['kategori']} (Rp {t['nominal']:,})": idx
            for idx, t in enumerate(data_kas)
        }
        pilihan = st.selectbox("Pilih Transaksi yang Ingin Diubah", list(opsi_id.keys()))
        idx_pilih = opsi_id[pilihan]
        item_lama = data_kas[idx_pilih]

        # Jenis transaksi di luar form agar kategori menyesuaikan secara dinamis
        jenis_baru = st.radio(
            "Jenis Transaksi",
            ["Pemasukan", "Pengeluaran"],
            index=0 if item_lama["jenis"] == "Pemasukan" else 1,
            horizontal=True,
        )
        opsi_kategori_baru = KATEGORI_TRANSAKSI[jenis_baru]
        idx_kat = (
            opsi_kategori_baru.index(item_lama["kategori"])
            if item_lama["kategori"] in opsi_kategori_baru
            else 0
        )

        with st.form("form_ubah"):
            tanggal_baru = st.date_input(
                "Tanggal", value=date.fromisoformat(item_lama["tanggal"])
            )
            kategori_baru = st.selectbox(
                "Kategori", opsi_kategori_baru, index=idx_kat
            )
            nominal_baru = st.number_input(
                "Nominal (Rp)", min_value=1000, step=1000, value=int(item_lama["nominal"])
            )
            keterangan_baru = st.text_input(
                "Keterangan", value=item_lama["keterangan"]
            )

            update = st.form_submit_button("Simpan Perubahan")
            if update:
                st.session_state.transaksi[idx_pilih] = {
                    "id": item_lama["id"],
                    "tanggal": str(tanggal_baru),
                    "jenis": jenis_baru,
                    "kategori": kategori_baru,
                    "nominal": int(nominal_baru),
                    "keterangan": keterangan_baru.strip(),
                }
                simpan_semua(st.session_state.transaksi)
                st.success("Data transaksi berhasil diperbarui!")
                st.rerun()

# ==========================================
# 4. HAPUS TRANSAKSI
# ==========================================
elif menu == "Hapus":
    st.subheader("🗑️ Hapus Transaksi")

    if not data_kas:
        st.info("Belum ada data transaksi untuk dihapus.")
    else:
        opsi_hapus = {
            f"#{t['id']} | {t['tanggal']} | {t['jenis']} - {t['kategori']} - {t['keterangan']} (Rp {t['nominal']:,})": idx
            for idx, t in enumerate(data_kas)
        }
        pilihan_hapus = st.selectbox("Pilih Transaksi yang Akan Dihapus", list(opsi_hapus.keys()))

        if st.button("Hapus Transaksi Ini", type="primary"):
            idx_hapus = opsi_hapus[pilihan_hapus]
            st.session_state.transaksi.pop(idx_hapus)
            simpan_semua(st.session_state.transaksi)
            st.success("Transaksi berhasil dihapus.")
            st.rerun()

# ==========================================
# 5. CARI & FILTER
# ==========================================
elif menu == "Cari & Filter":
    st.subheader("🔍 Cari & Filter Transaksi")

    col1, col2, col3 = st.columns(3)
    with col1:
        kata_kunci = st.text_input("Kata Kunci Keterangan / Tanggal")
    with col2:
        filter_jenis = st.selectbox("Filter Jenis", ["Semua", "Pemasukan", "Pengeluaran"])
    with col3:
        if filter_jenis == "Semua":
            opsi_filter_kat = ["Semua"] + KATEGORI_PEMASUKAN + KATEGORI_PENGELUARAN
        else:
            opsi_filter_kat = ["Semua"] + KATEGORI_TRANSAKSI[filter_jenis]
        filter_kategori = st.selectbox("Filter Kategori", opsi_filter_kat)

    hasil = cari_dan_filter(data_kas, kata_kunci, filter_jenis, filter_kategori)
    st.write(f"Ditemukan **{len(hasil)}** transaksi:")
    if hasil:
        st.dataframe(pd.DataFrame(hasil), use_container_width=True, hide_index=True)
    else:
        st.warning("Tidak ada transaksi yang cocok dengan kriteria pencarian.")