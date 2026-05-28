import pandas as pd
import os
import re

long = pd.read_csv('data/datamentah/harga_pangan_long.csv')
ring = pd.read_csv('data/datamentah/harga_pangan_ringkasan.csv')

def slugify(name):
    name = name.lower().strip()
    name = re.sub(r'[\s]+', '_', name)
    name = re.sub(r'[^a-z0-9_]', '', name)
    return name

# === 1. Per kategori ===
dir_kat = 'data/by_kategori'
os.makedirs(dir_kat, exist_ok=True)

for kategori in long['kategori'].unique():
    df = long[long['kategori'] == kategori].copy()
    # pivot: baris = tanggal, kolom = komoditas
    df_wide = df.pivot(index='tanggal', columns='komoditas', values='harga').reset_index()
    df_wide.columns.name = None
    filename = f"{dir_kat}/{slugify(kategori)}.csv"
    df_wide.to_csv(filename, index=False)
    print(f"  ✓ {filename}  ({df_wide.shape[0]} baris, {df_wide.shape[1]} kolom)")

# === 2. Per komoditas ===
dir_kom = 'data/by_komoditas'
os.makedirs(dir_kom, exist_ok=True)

for komoditas in long['komoditas'].unique():
    df = long[long['komoditas'] == komoditas][['tanggal', 'harga']].copy()
    df = df.sort_values('tanggal').reset_index(drop=True)
    filename = f"{dir_kom}/{slugify(komoditas)}.csv"
    df.to_csv(filename, index=False)
    print(f"  ✓ {filename}  ({len(df)} baris)")

print("\nSelesai!")
