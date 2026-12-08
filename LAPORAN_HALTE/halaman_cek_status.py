import streamlit as st
from utils import muat_data

def tampilkan():
    st.title("Lacak Status Tiket Laporan")
    st.write("Cari berdasarkan nomor tiket atau nama halte untuk memantau perkembangan penanganan.")

    df_laporan = muat_data()

    with st.container(border=True):
        col_cari, col_status, col_urgensi = st.columns([2, 1, 1], gap="medium")
        with col_cari:
            kata_kunci = st.text_input("Cari Tiket / Lokasi Halte", placeholder="Ketik LPR-001 atau nama halte...")
        with col_status:
            filter_status = st.selectbox("Filter Status", ["Semua", "Menunggu Verifikasi", "Sedang Diproses", "Selesai"])
        with col_urgensi:
            filter_urgensi = st.selectbox("Filter Urgensi", ["Semua", "Rendah", "Sedang", "Tinggi (Membahayakan Pengguna)"])

    df_tampil = df_laporan.copy()

    if kata_kunci:
        df_tampil = df_tampil[
            df_tampil["ID"].str.contains(kata_kunci, case=False, na=False) |
            df_tampil["Nama Halte"].str.contains(kata_kunci, case=False, na=False)
        ]

    if filter_status != "Semua":
        df_tampil = df_tampil[df_tampil["Status"] == filter_status]

    if filter_urgensi != "Semua":
        df_tampil = df_tampil[df_tampil["Tingkat Urgensi"] == filter_urgensi]

    if df_tampil.empty:
        st.info("Tidak ditemukan laporan yang sesuai dengan kriteria pencarian.")
    else:
        tab_kartu, tab_tabel = st.tabs(["Tampilan Detail Tiket", "Tampilan Tabel Ringkas"])

        with tab_kartu:
            for _, row in df_tampil.iloc[::-1].iterrows():
                with st.container(border=True):
                    st.write(f"{row['ID']} - {row['Nama Halte']}")
                    st.write('Status:', row['Status'])
                    st.caption(f"Dilaporkan oleh {row['Nama Pelapor']} pada {row['Tanggal']} | Urgensi: {row['Tingkat Urgensi']}")
                    st.write(f"Kategori: {row['Kategori Kerusakan']}")
                    st.write(f"Keluhan: {row['Deskripsi']}")
                    st.info(f"Tanggapan Petugas: {row['Catatan Petugas']}")

        with tab_tabel:
            kolom_publik = ["ID", "Tanggal", "Nama Halte", "Kategori Kerusakan", "Tingkat Urgensi", "Status", "Catatan Petugas"]
            st.dataframe(df_tampil[kolom_publik], use_container_width=True, hide_index=True)