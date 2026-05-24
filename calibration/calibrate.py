"""
Skrip kalibrasi μ dan σ kurs USD/IDR dari data historis.

CARA PAKAI (jalankan saat ada koneksi internet):
    python calibration/calibrate.py

Output: nilai mu dan sigma yang bisa di-paste ke config/scenarios.py.

Periode default: 2024-01-01 – 2026-05-22 (kondisi terkini).
Ganti PERIODS untuk kalibrasi skenario historis lainnya.
"""

import numpy as np

PERIODS = {
    "Kondisi Terkini (2024–2026)": ("2024-01-01", "2026-05-22"),
    "Stabil (2017)":               ("2017-01-01", "2017-12-31"),
    "Melemah Bertahap (2022)":     ("2022-01-01", "2022-12-31"),
    "Krisis (2020)":               ("2020-01-01", "2020-12-31"),
    "Volatil Tinggi (2018)":       ("2018-01-01", "2018-12-31"),
}


def kalibrasi(start: str, end: str):
    """Download data USD/IDR dan hitung mu, sigma return harian."""
    try:
        import yfinance as yf
    except ImportError:
        raise SystemExit(
            "yfinance belum terinstall. Jalankan:\n"
            "  pip install yfinance\nLalu coba lagi."
        )

    # IDR=X di Yahoo Finance adalah USD per IDR, tapi kita butuh IDR per USD.
    # Pakai USDIDR=X atau hitung invers dari IDR=X.
    data = yf.download("USDIDR=X", start=start, end=end,
                       auto_adjust=True, progress=False)
    if data.empty:
        # Fallback: pakai IDR=X dan invers
        data = yf.download("IDR=X", start=start, end=end,
                           auto_adjust=True, progress=False)
        data["Close"] = 1.0 / data["Close"]

    if data.empty:
        raise ValueError(f"Tidak ada data untuk periode {start} – {end}.")

    returns = data["Close"].pct_change().dropna()
    mu = float(returns.mean())
    sigma = float(returns.std())
    n = len(returns)
    kurs_awal = float(data["Close"].iloc[0])
    kurs_akhir = float(data["Close"].iloc[-1])
    return mu, sigma, n, kurs_awal, kurs_akhir


def main():
    print("=" * 64)
    print("KALIBRASI PARAMETER KURS USD/IDR")
    print("=" * 64)
    print()

    results = {}
    for nama, (start, end) in PERIODS.items():
        print(f"Mengunduh: {nama} ({start} – {end}) ...")
        try:
            mu, sigma, n, k0, kn = kalibrasi(start, end)
            results[nama] = (mu, sigma)
            print(f"  mu    = {mu:.6f}  ({mu*100:.4f}%/hari)")
            print(f"  sigma = {sigma:.6f}  ({sigma*100:.4f}%/hari)")
            print(f"  n     = {n} hari trading")
            print(f"  kurs  = {k0:,.0f} → {kn:,.0f}  "
                  f"(total {(kn-k0)/k0*100:+.1f}%)")
        except Exception as e:
            print(f"  GAGAL: {e}")
        print()

    print("=" * 64)
    print("PASTE KE config/scenarios.py:")
    print("=" * 64)
    for nama, (mu, sigma) in results.items():
        label = nama.split("(")[0].strip()
        print(f'\n  # {label}')
        print(f'  "mu": {mu:.6f},')
        print(f'  "sigma": {sigma:.6f},')


if __name__ == "__main__":
    main()
