import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_CSV = os.path.join(BASE_DIR, "laporan_halte.csv")

AKUN_PETUGAS = {
    "petugas1": "admin123",
    "petugas2": "depok2026",
    "petugas3": "halte123",
    "petugas4": "dishub123"
}

KOLOM_DATA = [
    "ID",
    "Tanggal",
    "Nama Pelapor",
    "Nama Halte",
    "Kategori Kerusakan",
    "Tingkat Urgensi",
    "Deskripsi",
    "Status",
    "Catatan Petugas"
]

DAFTAR_HALTE_DEPOK = [
    "Halte Terminal Depok (Margonda)",
    "Halte Balai Kota Depok",
    "Halte ITC Depok",
    "Halte Ramanda",
    "Halte Pesona Khayangan",
    "Halte Juanda (Margonda)",
    "Halte Stasiun Pondok Cina",
    "Halte Margo City / Detos",
    "Halte Universitas Indonesia (UI)",
    "Halte Universitas Gunadarma (Kelapa Dua)",
    "Halte Kelapa Dua (Akses UI)",
    "Halte RTM / Tugu Cimanggis",
    "Halte Simpang Depok (Bogor Raya)",
    "Halte Jatijajar",
    "Halte Sawangan / Bojongsari",
    "Halte Cinere Mall",
    "Halte Stasiun Depok Baru",
    "Halte Stasiun Depok Lama",
    "Halte Lainnya (Area Kota Depok)"
]

def muat_data():
    if not os.path.exists(FILE_CSV) or os.stat(FILE_CSV).st_size == 0:
        df_awal = pd.DataFrame(columns=KOLOM_DATA)
        df_awal.to_csv(FILE_CSV, index=False)
        return df_awal
    try:
        df = pd.read_csv(FILE_CSV)
        for col in KOLOM_DATA:
            if col not in df.columns:
                df[col] = "Belum ada catatan petugas." if col == "Catatan Petugas" else "-"
        df["Catatan Petugas"] = df["Catatan Petugas"].fillna("Belum ada catatan petugas.")
        return df[KOLOM_DATA]
    except Exception:
        return pd.DataFrame(columns=KOLOM_DATA)

def simpan_data(df):
    df.to_csv(FILE_CSV, index=False)

def buat_id_baru(df):
    if df.empty:
        return "LPR-001"
    angka_id = []
    for item in df["ID"]:
        try:
            angka_id.append(int(str(item).split("-")[1]))
        except Exception:
            pass
    nomor_baru = (max(angka_id) + 1) if angka_id else (len(df) + 1)
    return f"LPR-{nomor_baru:03d}"