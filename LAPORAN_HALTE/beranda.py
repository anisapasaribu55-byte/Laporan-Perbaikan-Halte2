import streamlit as st
from utils import muat_data

def tampilkan():
    st.title("LaporHalte Depok")
    st.caption("Portal Pengaduan Infrastruktur")
    st.write("Sistem Informasi Pelaporan dan Pemantauan Perbaikan Fasilitas Halte Transportasi Umum Kota Depok")

    df = muat_data()

    total = len(df)
    menunggu = len(df[df["Status"] == "Menunggu Verifikasi"])
    diproses = len(df[df["Status"] == "Sedang Diproses"])
    selesai = len(df[df["Status"] == "Selesai"])

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Laporan", total)
    c2.metric("Menunggu Verifikasi", menunggu)
    c3.metric("Sedang Diproses", diproses)
    c4.metric("Selesai Diperbaiki", selesai)

    col_kiri, col_kanan = st.columns([1.15, 1], gap="large")

    with col_kiri:
        with st.container(border=True):
            st.subheader("Alur Pelaporan Warga")
            st.write("1. Buat Laporan: Buka menu Kirim Laporan Baru di sebelah kiri.")
            st.write("2. Lengkapi Detail: Pilih lokasi halte, kategori kerusakan, dan urgensinya.")
            st.write("3. Simpan Nomor Tiket: Sistem akan buat kode tiket otomatis, contoh: LPR-001.")
            st.write("4. Pantau Progres: Pakai kode tiket itu di menu Lacak Status Tiket.")

    with col_kanan:
        with st.container(border=True):
            st.subheader("Laporan Terbaru Masuk")
            if df.empty:
                st.info("Belum ada laporan yang masuk saat ini.")
            else:
                terbaru = df.tail(3).iloc[::-1]
                for _, row in terbaru.iterrows():
                    st.write(f"{row['Nama Halte']}")
                    st.write('Status:', row['Status'])
                    st.caption(f"{row['ID']} - {row['Kategori Kerusakan']} - {row['Tanggal']}")
                    st.divider()