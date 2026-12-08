import streamlit as st
from datetime import datetime
from utils import muat_data, simpan_data, AKUN_PETUGAS

def tampilkan():
    if "is_admin" not in st.session_state:
        st.session_state.is_admin = False
    if "nama_admin" not in st.session_state:
        st.session_state.nama_admin = ""

    st.title("Panel Petugas Pengelola Halte")
    st.write("Akses internal untuk verifikasi laporan warga, pembaruan status, dan rekapitulasi data.")

    if not st.session_state.is_admin:
        _, col_tengah, _ = st.columns([1, 1.4, 1])
        with col_tengah:
            with st.container(border=True):
                st.subheader("Otentikasi Petugas")
                st.caption("Masukkan Username dan Password masing-masing petugas.")
                with st.form("form_login_admin"):
                    user_input = st.text_input("Username Petugas", placeholder="Masukkan username petugas...")
                    pin_input = st.text_input("Password", type="password", placeholder="Masukkan kata sandi...")
                    masuk_btn = st.form_submit_button("Masuk ke Panel", type="primary", use_container_width=True)
                    if masuk_btn:
                        username_bersih = user_input.strip().lower()
                        if username_bersih in AKUN_PETUGAS and AKUN_PETUGAS[username_bersih] == pin_input:
                            st.session_state.is_admin = True
                            st.session_state.nama_admin = username_bersih
                            st.rerun()
                        else:
                            st.error("Username atau Password tidak sesuai.")
    else:
        col_info, col_logout = st.columns([4, 1])
        with col_info:
            st.success(f"Sesi Aktif: {st.session_state.nama_admin} (Petugas Pengelola Halte Kota Depok)")
        with col_logout:
            if st.button("Keluar Sesi", use_container_width=True):
                st.session_state.is_admin = False
                st.session_state.nama_admin = ""
                st.rerun()

        df_laporan = muat_data()

        if df_laporan.empty:
            st.info("Belum ada data laporan yang masuk.")
            return

        tab_kelola, tab_rekap = st.tabs(["Verifikasi & Tindak Lanjut", "Rekapitulasi & Ekspor Data"])

        with tab_kelola:
            with st.container(border=True):
                st.subheader("Perbarui Status Laporan")
                col_pilih, col_detail = st.columns([1, 1.8], gap="large")

                with col_pilih:
                    daftar_id = df_laporan["ID"].tolist()
                    id_terpilih = st.selectbox("Pilih Nomor Tiket", daftar_id)

                data_terpilih = df_laporan[df_laporan["ID"] == id_terpilih].iloc[0]

                with col_detail:
                    st.write(f"Halte: {data_terpilih['Nama Halte']}")
                    st.write('Status:', data_terpilih['Status'])
                    st.write(f"Pelapor: {data_terpilih['Nama Pelapor']} ({data_terpilih['Tanggal']})")
                    st.write(f"Kategori: {data_terpilih['Kategori Kerusakan']} - Urgensi: {data_terpilih['Tingkat Urgensi']}")
                    st.write(f"Keluhan: {data_terpilih['Deskripsi']}")

                opsi_status = ["Menunggu Verifikasi", "Sedang Diproses", "Selesai"]
                idx_saat_ini = opsi_status.index(data_terpilih["Status"]) if data_terpilih["Status"] in opsi_status else 0

                col_s, col_c = st.columns([1, 2], gap="medium")
                with col_s:
                    status_baru = st.selectbox("Status Penanganan", opsi_status, index=idx_saat_ini)
                with col_c:
                    catatan_baru = st.text_input(
                        "Catatan Tindak Lanjut Petugas",
                        value=str(data_terpilih["Catatan Petugas"])
                    )

                col_spasi, col_simpan, col_hapus = st.columns([2, 1, 1])
                with col_simpan:
                    if st.button("Simpan Perubahan", type="primary", use_container_width=True):
                        df_laporan.loc[df_laporan["ID"] == id_terpilih, "Status"] = status_baru
                        df_laporan.loc[df_laporan["ID"] == id_terpilih, "Catatan Petugas"] = catatan_baru.strip() or "-"
                        simpan_data(df_laporan)
                        st.toast(f"Tiket {id_terpilih} berhasil diperbarui.")
                        st.rerun()
                with col_hapus:
                    if st.button("Hapus Tiket", use_container_width=True):
                        df_laporan = df_laporan[df_laporan["ID"] != id_terpilih]
                        simpan_data(df_laporan)
                        st.toast(f"Tiket {id_terpilih} telah dihapus.")
                        st.rerun()

            st.subheader("Daftar Seluruh Laporan")
            st.dataframe(df_laporan, use_container_width=True, hide_index=True)

        with tab_rekap:
            col_grafik, col_tabel = st.columns([1.4, 1], gap="large")
            with col_grafik:
                with st.container(border=True):
                    st.subheader("Distribusi Kategori Kerusakan")
                    rekap_kat = df_laporan["Kategori Kerusakan"].value_counts()
                    st.bar_chart(rekap_kat)

            with col_tabel:
                with st.container(border=True):
                    st.subheader("Ringkasan per Kategori")
                    rekap_df = rekap_kat.reset_index()
                    rekap_df.columns = ["Kategori", "Jumlah"]
                    st.dataframe(rekap_df, use_container_width=True, hide_index=True)

                    st.divider()
                    csv_data = df_laporan.to_csv(index=False).encode("utf-8")
                    st.download_button(
                        label="Unduh Rekap Laporan (CSV)",
                        data=csv_data,
                        file_name=f"rekap_halte_depok_{datetime.now().strftime('%Y%m%d')}.csv",
                        mime="text/csv",
                        type="primary",
                        use_container_width=True
                    )