from datetime import date
import pandas as pd
import streamlit as st
from logika import Pemasukan, Pengeluaran, hitung_saldo, muat_data, valid

st.title("KasKu Ormawa")
if "data" not in st.session_state:
    st.session_state.data = muat_data()
data = st.session_state.data

menu = st.selectbox("Menu", ["Saldo & Rekap", "Tambah", "Ubah", "Hapus", "Cari & Filter"])

if menu == "Saldo & Rekap":
    masuk = sum(t.nominal for t in data if t.jenis == "Pemasukan")
    keluar = sum(t.nominal for t in data if t.jenis == "Pengeluaran")
    c1, c2, c3 = st.columns(3)
    c1.metric("Masuk", f"Rp {masuk:,}")
    c2.metric("Keluar", f"Rp {keluar:,}")
    c3.metric("Saldo", f"Rp {hitung_saldo(data):,}")
    df = pd.DataFrame([vars(t) for t in data])
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.download_button("Ekspor CSV", df.to_csv(index=False).encode(), "rekap_kas.csv", "text/csv")

elif menu == "Tambah":
    with st.form("tambah", clear_on_submit=True):
        tgl, jns = st.date_input("Tanggal", date.today()), st.selectbox("Jenis", ["Pemasukan", "Pengeluaran"])
        nom = st.number_input("Nominal", min_value=0, step=5000)
        kat, ket = st.selectbox("Kategori", ["Iuran", "Dana Kampus", "Konsumsi", "Operasional"]), st.text_input("Keterangan")
        if st.form_submit_button("Simpan") and valid(nom, kat, ket):
            id_baru = f"TRX-{len(data)+1:02d}"
            obj = Pemasukan(id_baru, tgl, nom, kat, ket) if jns == "Pemasukan" else Pengeluaran(id_baru, tgl, nom, kat, ket)
            data.append(obj)
            st.success("Tersimpan!")

elif menu == "Ubah":
    pilih = st.selectbox("Pilih ID", [t.id for t in data])
    trx = next(t for t in data if t.id == pilih)
    with st.form("ubah"):
        nom = st.number_input("Nominal Baru", value=trx.nominal, step=5000)
        ket = st.text_input("Keterangan Baru", value=trx.keterangan)
        if st.form_submit_button("Update") and valid(nom, trx.kategori, ket):
            trx.nominal, trx.keterangan = int(nom), ket
            st.success("Diperbarui!")

elif menu == "Hapus":
    pilih = st.selectbox("Pilih ID", [t.id for t in data])
    if st.text_input("Ketik Y untuk hapus") == "Y" and st.button("Hapus"):
        st.session_state.data = [t for t in data if t.id != pilih]
        st.success("Terhapus!")

elif menu == "Cari & Filter":
    kata = st.text_input("Cari kata kunci").lower()
    jenis_f = st.selectbox("Filter Jenis", ["Semua", "Pemasukan", "Pengeluaran"])
    kategori_f = st.selectbox("Filter Kategori", ["Semua"] + list({t.kategori for t in data}))
    hasil = [t for t in data if (kata in t.keterangan.lower() or kata in t.kategori.lower())
             and (jenis_f == "Semua" or t.jenis == jenis_f) and (kategori_f == "Semua" or t.kategori == kategori_f)]
    st.metric("Saldo Hasil Filter", f"Rp {hitung_saldo(hasil):,}")
    st.dataframe(pd.DataFrame([vars(t) for t in hasil]), use_container_width=True, hide_index=True)