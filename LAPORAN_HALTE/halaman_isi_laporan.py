import streamlit as st
import pandas as pd
from datetime import datetime
from utils import muat_data, simpan_data, buat_id_baru, DAFTAR_HALTE_DEPOK

def tampilkan():
    st.title("Kirim Laporan Kerusakan Halte")
    st.write("Lengkapi formulir di bawah ini untuk melaporkan kerusakan fasilitas halte di wilayah Kota Depok.")

    df_laporan = muat_data()

    with st.container(border=True):
        with st.form("form_laporan_baru", clear_on_submit=True):
            st.subheader("1. Identitas & Lokasi Halte")
            col1, col2 = st.columns(2, gap="medium")
            with col1:
                nama_pelapor = st.text_input("Nama Pelapor *", placeholder="Masukkan nama lengkap Anda")
            with col2:
                halte_pilihan = st.selectbox("Lokasi Halte (Kota Depok) *", DAFTAR_HALTE_DEPOK)

            halte_custom = st.text_input(
                "Nama Halte Spesifik (Isi hanya jika memilih 'Halte Lainnya')",
                placeholder="Contoh: Halte Simpang Sengon Pancoran Mas"
            )

            st.divider()
            st.subheader("2. Rincian Kerusakan")
            col3, col4 = st.columns(2, gap="medium")
            with col3:
                kategori = st.selectbox(
                    "Kategori Kerusakan *",
                    [
                        "Atap / Kanopi Rusak",
                        "Tempat Duduk Rusak / Hilang",
                        "Lampu Penerangan Mati",
                        "Papan Informasi / Rute Rusak",
                        "Lantai / Akses Difabel Rusak",
                        "Kebersihan / Vandalisme",
                        "Lainnya"
                    ]
                )
            with col4:
                urgensi = st.selectbox(
                    "Tingkat Urgensi *",
                    ["Rendah", "Sedang", "Tinggi (Membahayakan Pengguna)"]
                )

            deskripsi = st.text_area(
                "Deskripsi Kondisi Kerusakan *",
                placeholder="Jelaskan bagian yang rusak dan kondisi lapangan secara singkat dan jelas...",
                height=120
            )

            col_spasi, col_btn = st.columns([3, 1])
            with col_btn:
                submit_btn = st.form_submit_button("Kirim Laporan", type="primary", use_container_width=True)

            if submit_btn:
                if halte_pilihan == "Halte Lainnya (Area Kota Depok)":
                    nama_halte_final = halte_custom.strip()
                else:
                    nama_halte_final = halte_pilihan

                if not nama_pelapor.strip() or not nama_halte_final or not deskripsi.strip():
                    st.error("Mohon lengkapi seluruh kolom bertanda bintang (*) sebelum mengirim laporan.")
                else:
                    id_baru = buat_id_baru(df_laporan)
                    waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M")

                    baris_baru = pd.DataFrame([{
                        "ID": id_baru,
                        "Tanggal": waktu_sekarang,
                        "Nama Pelapor": nama_pelapor.strip(),
                        "Nama Halte": nama_halte_final,
                        "Kategori Kerusakan": kategori,
                        "Tingkat Urgensi": urgensi,
                        "Deskripsi": deskripsi.strip(),
                        "Status": "Menunggu Verifikasi",
                        "Catatan Petugas": "Menunggu peninjauan oleh petugas lapangan."
                    }])

                    df_laporan = pd.concat([df_laporan, baris_baru], ignore_index=True)
                    simpan_data(df_laporan)
                    st.session_state["tiket_terakhir"] = id_baru

    if "tiket_terakhir" in st.session_state:
        tiket = st.session_state["tiket_terakhir"]
        st.success(f"Laporan berhasil tercatat! Nomor Tiket Anda: {tiket}")
        st.info("Simpan nomor tiket di atas untuk mengecek progres perbaikan pada menu Lacak Status Tiket.")