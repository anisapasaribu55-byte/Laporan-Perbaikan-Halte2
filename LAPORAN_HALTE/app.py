import streamlit as st
import beranda
import halaman_isi_laporan
import halaman_cek_status
import halaman_petugas

st.set_page_config(
    page_title="LaporHalte Depok",
    page_icon="🛠️",
    layout="wide"
)

menu_halaman = {
    "Beranda": beranda.tampilkan,
    "Kirim Laporan Baru": halaman_isi_laporan.tampilkan,
    "Lacak Status Tiket": halaman_cek_status.tampilkan,
    "Panel Petugas": halaman_petugas.tampilkan,
}

st.sidebar.title("LaporHalte Depok")
st.sidebar.caption("Portal Pengaduan Infrastruktur")
menu = st.sidebar.radio("Menu Navigasi", list(menu_halaman.keys()))
menu_halaman[menu]()
