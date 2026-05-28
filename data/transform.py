"""
Transform script: Tabel Harga Berdasarkan Daerah -> tidy/long format
Input : data/Tabel Harga Berdasarkan Daerah - Sheet.csv
Output: data/harga_pangan_long.csv
        data/harga_pangan_ringkasan.csv
"""

import re
import pandas as pd
from pathlib import Path
from datetime import datetime

# ── Paths ──────────────────────────────────────────────────────────────────────
BASE_DIR = Path("/home/hendra/Documents/TPS/finalProjek/data/datamentah")
INPUT_FILE = BASE_DIR / "Tabel Harga Berdasarkan Daerah - Sheet.csv"
OUTPUT_LONG = BASE_DIR / "harga_pangan_long.csv"
OUTPUT_RINGKASAN = BASE_DIR / "harga_pangan_ringkasan.csv"

# ── Helper: deteksi angka Romawi ───────────────────────────────────────────────
ROMAN_PATTERN = re.compile(r"^(I{1,3}|IV|V|VI{0,3}|IX|X)$", re.IGNORECASE)

def is_roman(s: str) -> bool:
    return bool(ROMAN_PATTERN.match(s.strip()))

def is_arabic(s: str) -> bool:
    return s.strip().isdigit()

# ── Baca CSV ───────────────────────────────────────────────────────────────────
df_raw = pd.read_csv(INPUT_FILE, header=0, dtype=str)

# Kolom pertama = No, kedua = Komoditas (Rp), sisanya = tanggal
date_cols_raw = df_raw.columns[2:].tolist()   # string "DD/ MM/ YYYY"

# ── Parse kolom tanggal → "YYYY-MM-DD" ─────────────────────────────────────────
def parse_date(raw: str) -> str:
    # Buang spasi berlebih lalu parse
    cleaned = raw.replace(" ", "")           # "21/10/2024"
    dt = datetime.strptime(cleaned, "%d/%m/%Y")
    return dt.strftime("%Y-%m-%d")

date_cols_parsed = [parse_date(c) for c in date_cols_raw]

# ── Bangun peta baris: (kategori, komoditas) ───────────────────────────────────
rows_info = []          # list of (row_idx_in_df, kategori, komoditas)
current_kategori = None

for idx, row in df_raw.iterrows():
    no  = str(row["No"]).strip()
    kom = str(row["Komoditas (Rp)"]).strip()

    if is_roman(no):
        # Baris kategori utama → update current_kategori, sertakan dalam output
        current_kategori = kom
        rows_info.append((idx, current_kategori, kom))
    elif is_arabic(no):
        # Sub-komoditas
        rows_info.append((idx, current_kategori, kom))
    # Kalau ada baris lain (header dll) diabaikan — tidak akan terjadi karena header=0

# ── Ambil nilai harga untuk setiap baris ──────────────────────────────────────
def parse_harga(val: str):
    """'15,300' → 15300.0  ;  '-' atau '' → None"""
    v = str(val).strip()
    if v in ("", "-", "nan"):
        return None
    # Hapus titik ribuan (jika ada) lalu koma desimal Indonesia
    v = v.replace(".", "").replace(",", "")
    try:
        return float(v)
    except ValueError:
        return None

# ── Build long format ──────────────────────────────────────────────────────────
records = []
for idx, kategori, komoditas in rows_info:
    row = df_raw.iloc[idx]
    for date_raw, date_str in zip(date_cols_raw, date_cols_parsed):
        harga = parse_harga(row[date_raw])
        records.append({
            "tanggal"  : date_str,
            "kategori" : kategori,
            "komoditas": komoditas,
            "harga"    : harga,
        })

df_long = pd.DataFrame(records, columns=["tanggal", "kategori", "komoditas", "harga"])

# Urutkan
df_long.sort_values(["tanggal", "kategori", "komoditas"], inplace=True)
df_long.reset_index(drop=True, inplace=True)

# ── Simpan long format ─────────────────────────────────────────────────────────
df_long.to_csv(OUTPUT_LONG, index=False)
print(f"[OK] Disimpan: {OUTPUT_LONG}")
print(f"     Shape   : {df_long.shape}")
print(f"     Head    :\n{df_long.head(10).to_string(index=False)}\n")

# ── Buat ringkasan: hanya kategori utama (kategori == komoditas) ───────────────
df_ringkasan = (
    df_long[df_long["kategori"] == df_long["komoditas"]]
    .copy()[["tanggal", "kategori", "harga"]]
    .sort_values(["tanggal", "kategori"])
    .reset_index(drop=True)
)

df_ringkasan.to_csv(OUTPUT_RINGKASAN, index=False)
print(f"[OK] Disimpan: {OUTPUT_RINGKASAN}")
print(f"     Shape   : {df_ringkasan.shape}")
print(f"     Head    :\n{df_ringkasan.head(10).to_string(index=False)}\n")

# ── Verifikasi tambahan ────────────────────────────────────────────────────────
print("=== Verifikasi Rentang Tanggal ===")
print(f"  Tanggal pertama : {df_long['tanggal'].min()}")
print(f"  Tanggal terakhir: {df_long['tanggal'].max()}")
print(f"  Jumlah tanggal unik: {df_long['tanggal'].nunique()}")

print("\n=== Kategori Unik ===")
print(df_long[["kategori", "komoditas"]].drop_duplicates().to_string(index=False))

print("\n=== Contoh nilai harga ===")
print(df_long[df_long["harga"].notna()].sample(5, random_state=42)[["tanggal","kategori","komoditas","harga"]].to_string(index=False))
