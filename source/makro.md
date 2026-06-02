# Simulasi Makro Dampak Pelemahan Rupiah terhadap Belanja Bulanan Rumah Tangga

Notebook ini membangun model makro untuk menunjukkan bagaimana fluktuasi USD/IDR dapat berdampak pada total belanja bulanan rumah tangga.

**Struktur utama:**

1. Kalibrasi kurs USD/IDR dari data historis → hitung MU dan SIGMA.
2. Simulasi GBM kurs sebagai sumber ketidakpastian makro.
3. Estimasi parameter data-driven untuk kebutuhan pokok dari folder data.
4. Tambahkan barang sensitif dolar dengan baseline dan asumsi terjelaskan.
5. Monte Carlo keranjang bulanan untuk melihat distribusi total belanja.

> Notebook mikro paket makan dipisahkan di `notebook/simulationMikro.ipynb`.

---

## Bagian 1 — Kalibrasi MU dan SIGMA dari Data Historis Rupiah

```python
# Install jika belum ada (jalankan sekali)
# !pip install yfinance pandas numpy matplotlib
import yfinance as yf
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

print("Library siap.")
```
Library siap.

---

### 1.1 — Download Data Kurs USD/IDR (2024–2026)

```python
START = "2024-10-20"
END   = "2026-05-22"

print(f"Mengunduh data USD/IDR ({START} – {END}) ...")
df = yf.download(
    "USDIDR=X",
    start=START,
    end=END,
    auto_adjust=True,
    progress=False
)

kurs = df["Close"].dropna().squeeze()

print(f"Jumlah hari perdagangan : {len(kurs)}")
print(f"Kurs awal  : Rp {kurs.iloc[0]:,.0f} ({kurs.index[0].strftime('%d %b %Y')})")
print(f"Kurs akhir : Rp {kurs.iloc[-1]:,.0f} ({kurs.index[-1].strftime('%d %b %Y')})")
print(f"Kurs min   : Rp {kurs.min():,.0f}")
print(f"Kurs max   : Rp {kurs.max():,.0f}")

kurs.tail()
```
Mengunduh data USD/IDR (2024-10-20 – 2026-05-22) ...
Jumlah hari perdagangan : 410
Kurs awal  : Rp 15,467 (21 Oct 2024)
Kurs akhir : Rp 17,692 (22 May 2026)
Kurs min   : Rp 15,069
Kurs max   : Rp 17,777
2026-05-18    17586.000000
2026-05-19    17701.000000
2026-05-20    17777.000000
2026-05-21    17658.400391
2026-05-22    17692.000000
Name: USDIDR=X, dtype: float64

---

### 1.2 — Visualisasi Pergerakan Kurs per Periode

```python
fig, ax = plt.subplots(figsize=(12, 4))
ax.plot(kurs.index, kurs.values, color="#E63946", linewidth=1.5)
ax.fill_between(
    kurs.index,
    kurs.values,
    kurs.min(),
    alpha=0.08,
    color="#E63946"
)
ax.set_title("Kurs USD/IDR — Oktober 2024 s/d Mei 2026", fontsize=13, fontweight="bold")
ax.set_ylabel("Rupiah per USD")
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
plt.setp(ax.xaxis.get_majorticklabels(), rotation=30, ha="right")
ax.grid(alpha=0.3)
plt.tight_layout()
plt.show()
```

---

### Deteksi Outlier & Cleaning

```python
# =========================
# DETEKSI OUTLIER
# =========================
returns = kurs.pct_change()
zscore  = (returns - returns.mean()) / returns.std()

# Threshold outlier
threshold    = 3
mask_outlier = zscore.abs() > threshold

# =========================
# CLEANING + INTERPOLASI
# =========================
kurs_clean = kurs.copy()

# Outlier dijadikan NaN
kurs_clean[mask_outlier] = np.nan

# Interpolasi
kurs_clean = kurs_clean.interpolate()

# =========================
# VISUALISASI
# =========================
fig, axes = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

# GRAFIK 1 — DATA ASLI
axes[0].plot(kurs.index, kurs.values, color="#E63946", linewidth=1.5)
axes[0].fill_between(
    kurs.index,
    kurs.values.flatten(),
    kurs.min().item(),
    alpha=0.08,
    color="#E63946"
)
axes[0].set_title("Sebelum Cleaning (Masih Ada Outlier)", fontsize=12, fontweight="bold")
axes[0].set_ylabel("Rupiah per USD")
axes[0].grid(alpha=0.3)

# GRAFIK 2 — SETELAH CLEANING
axes[1].plot(kurs_clean.index, kurs_clean.values, color="#1D3557", linewidth=1.5)
axes[1].fill_between(
    kurs_clean.index,
    kurs_clean.values.flatten(),
    kurs_clean.min(),
    alpha=0.08,
    color="#1D3557"
)
axes[1].set_title("Sesudah Outlier Removal + Interpolasi", fontsize=12, fontweight="bold")
axes[1].set_ylabel("Rupiah per USD")
axes[1].grid(alpha=0.3)

# FORMAT TANGGAL
axes[1].xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
axes[1].xaxis.set_major_locator(mdates.MonthLocator(interval=2))
plt.setp(axes[1].xaxis.get_majorticklabels(), rotation=30, ha="right")

plt.tight_layout()
plt.show()
```

---

### 1.3 — Hitung Return Harian → μ dan σ

**Return harian** = perubahan persentase kurs dari hari ke hari:

$$r_t = \frac{K_t - K_{t-1}}{K_{t-1}}$$

Dari distribusi return ini kita ambil:

- **μ (mu)** = rata-rata return harian → arah tren (positif = melemah, negatif = menguat)
- **σ (sigma)** = standar deviasi return harian → volatilitas / ketidakpastian

```python
returns = kurs_clean.pct_change().dropna()
mu      = float(returns.mean())
sigma   = float(returns.std())

print("=" * 45)
print("HASIL KALIBRASI — USD/IDR 2024–2026")
print("=" * 45)
print(f"  μ (mu)   = {mu:.6f} ({mu*100:+.4f}%/hari)")
print(f"  σ (sigma) = {sigma:.6f} ({sigma*100:.4f}%/hari)")
print(f"  N data    = {len(returns)} hari perdagangan")
print()
print("Interpretasi:")
print(f"  Rupiah rata-rata {'melemah' if mu > 0 else 'menguat'} {abs(mu*100):.4f}% per hari")
print(f"  Drift kumulatif 60 hari ≈ {mu*60*100:+.2f}%")
print(f"  Volatilitas harian ≈ {sigma*100:.3f}%")
```
=============================================
HASIL KALIBRASI — USD/IDR 2024–2026
μ (mu)    = 0.000337 (+0.0337%/hari)
σ (sigma) = 0.004087 (0.4087%/hari)
N data    = 409 hari perdagangan
Interpretasi:
Rupiah rata-rata melemah 0.0337% per hari
Drift kumulatif 60 hari ≈ +2.02%
Volatilitas harian ≈ 0.409%

---

### 1.4 — Distribusi Return Harian per Periode

Visualisasi histogram return harian — seharusnya mendekati distribusi normal (asumsi GBM).

```python
from scipy.stats import norm

r_pct = returns * 100

fig, ax = plt.subplots(figsize=(8, 4))
ax.hist(r_pct, bins=50, density=True, color="#E63946", alpha=0.6,
        edgecolor="white", label="Data aktual")

x = np.linspace(r_pct.min(), r_pct.max(), 300)
ax.plot(x, norm.pdf(x, mu*100, sigma*100), color="black",
        linewidth=2, label=f"Normal(μ={mu*100:+.4f}%, σ={sigma*100:.4f}%)")

ax.axvline(mu*100, color="red", linestyle="--", linewidth=1.5, label=f"μ = {mu*100:+.4f}%")
ax.axvline(0, color="gray", linestyle=":", linewidth=1, label="Nol")
ax.set_title("Distribusi Return Harian USD/IDR (2024–2026)", fontsize=12)
ax.set_xlabel("Return harian (%)")
ax.set_ylabel("Densitas")
ax.legend()
ax.grid(alpha=0.3)
plt.tight_layout()
plt.show()
```

---

### 1.5 — Ringkasan Parameter untuk Simulasi

Parameter μ dan σ ini yang akan digunakan sebagai input di simulasi Monte Carlo.

```python
MU         = mu
SIGMA      = sigma
KURS_AWAL  = float(kurs_clean.iloc[-1])

print(f"MU        = {MU:.6f}")
print(f"SIGMA     = {SIGMA:.6f}")
print(f"KURS_AWAL = Rp {KURS_AWAL:,.0f} (kurs terakhir, {kurs.index[-1].strftime('%d %b %Y')})")
print()
print("Siap lanjut ke Bagian 2 — Simulasi GBM!")
```
MU        = 0.000337
SIGMA     = 0.004087
KURS_AWAL = Rp 17,692 (kurs terakhir, 22 May 2026)
Siap lanjut ke Bagian 2 — Simulasi GBM!

---

## Bagian 2 — Simulasi GBM untuk Kurs

Bagian ini menggunakan `MU`, `SIGMA`, dan `KURS_AWAL` dari kalibrasi kurs sebelumnya. Kurs disimulasikan sebagai proses stokastik harian agar bisa dipakai untuk menghitung tekanan biaya pada item keranjang belanja.

```python
def simulate_gbm_path(kurs_0, mu, sigma, days=200, seed=None):
    """Simulasi satu jalur kurs harian dengan model GBM diskret sederhana."""
    rng    = np.random.default_rng(seed)
    shocks = rng.normal(mu, sigma, size=days)
    path   = np.empty(days + 1, dtype=float)
    path[0] = kurs_0
    for t in range(1, days + 1):
        path[t] = path[t - 1] * (1 + shocks[t - 1])
    return path


DAYS             = 200
sample_kurs_path = simulate_gbm_path(KURS_AWAL, MU, SIGMA, days=DAYS, seed=42)

fig, ax = plt.subplots(figsize=(11, 4))
ax.plot(sample_kurs_path, color="#D62828", linewidth=1.8)
ax.axhline(KURS_AWAL, color="black", linestyle="--", alpha=0.5,
           label=f"Kurs awal Rp {KURS_AWAL:,.0f}")
ax.set_title("Contoh Satu Jalur Simulasi Kurs USD/IDR", fontsize=12, fontweight="bold")
ax.set_xlabel("Hari simulasi")
ax.set_ylabel("Rp/USD")
ax.grid(alpha=0.3)
ax.legend()
plt.tight_layout()
plt.show()

print(f"Kurs awal      : Rp {sample_kurs_path[0]:,.0f}")
print(f"Kurs hari {DAYS}: Rp {sample_kurs_path[-1]:,.0f}")
print(f"Perubahan      : {(sample_kurs_path[-1] - sample_kurs_path[0]) / sample_kurs_path[0] * 100:+.2f}%")
```

---

## Bagian 3 — Load Data Kebutuhan Pokok dari Folder `data`

Keranjang makro memakai dua jenis item:

1. **Data-driven**: kebutuhan pokok yang punya historical series di `data/by_komoditas` atau `data/by_kategori`.
2. **Assumption-backed**: barang sensitif dolar yang baseline dan parameternya ditetapkan eksplisit karena tidak punya time series resmi yang konsisten.

Bagian ini memuat data kebutuhan pokok dan menyiapkannya sebagai time series harga harian.

```python
from pathlib import Path


def find_project_root():
    """Cari root project agar path data tetap benar saat notebook dijalankan dari folder berbeda."""
    candidates = [
        Path.cwd(),
        Path.cwd().parent,
        Path.cwd().parent.parent,
        Path("/home/hendra/Documents/TPS/finalProjek"),
    ]
    for candidate in candidates:
        if (candidate / "data" / "by_komoditas").exists():
            return candidate.resolve()
    raise FileNotFoundError(
        "Folder data/by_komoditas tidak ditemukan. Jalankan notebook dari root finalProjek "
        "atau sesuaikan PROJECT_ROOT secara manual."
    )


PROJECT_ROOT = find_project_root()
DATA_ROOT    = PROJECT_ROOT / "data"

print(f"PROJECT_ROOT = {PROJECT_ROOT}")
print(f"DATA_ROOT    = {DATA_ROOT}")


STAPLE_SOURCES = {
    "beras": {
        "label": "Beras medium",
        "path": DATA_ROOT / "by_komoditas" / "beras_kualitas_medium_i.csv",
        "value_col": "harga",
        "category": "Kebutuhan pokok",
        "quantity_per_month": 20.0,
        "unit": "kg",
    },
    "ayam": {
        "label": "Daging ayam ras",
        "path": DATA_ROOT / "by_komoditas" / "daging_ayam_ras_segar.csv",
        "value_col": "harga",
        "category": "Kebutuhan pokok",
        "quantity_per_month": 4.0,
        "unit": "kg",
    },
    "telur": {
        "label": "Telur ayam ras",
        "path": DATA_ROOT / "by_komoditas" / "telur_ayam_ras_segar.csv",
        "value_col": "harga",
        "category": "Kebutuhan pokok",
        "quantity_per_month": 4.0,
        "unit": "kg",
    },
    "minyak": {
        "label": "Minyak goreng kemasan",
        "path": DATA_ROOT / "by_komoditas" / "minyak_goreng_kemasan_bermerk_1.csv",
        "value_col": "harga",
        "category": "Kebutuhan pokok",
        "quantity_per_month": 4.0,
        "unit": "liter",
    },
    "gula": {
        "label": "Gula pasir lokal",
        "path": DATA_ROOT / "by_komoditas" / "gula_pasir_lokal.csv",
        "value_col": "harga",
        "category": "Kebutuhan pokok",
        "quantity_per_month": 2.0,
        "unit": "kg",
    },
    "cabai": {
        "label": "Cabai merah",
        "path": DATA_ROOT / "by_kategori" / "cabai_merah.csv",
        "value_col": "Cabai Merah",
        "category": "Kebutuhan pokok",
        "quantity_per_month": 1.0,
        "unit": "kg",
    },
}


def load_price_series(csv_path, value_col="harga"):
    """Load CSV harga yang sudah berbentuk tanggal-harga atau tanggal-kolom komoditas."""
    df_price = pd.read_csv(csv_path)
    if "tanggal" not in df_price.columns:
        raise ValueError(f"Kolom 'tanggal' tidak ditemukan di {csv_path}")
    if value_col not in df_price.columns:
        raise ValueError(
            f"Kolom '{value_col}' tidak ditemukan di {csv_path}. "
            f"Kolom tersedia: {df_price.columns.tolist()}"
        )
    series = pd.Series(
        pd.to_numeric(df_price[value_col], errors="coerce").values,
        index=pd.to_datetime(df_price["tanggal"]),
        name=value_col,
    ).sort_index()
    return series.dropna()


price_series = {}
for key, meta in STAPLE_SOURCES.items():
    s = load_price_series(meta["path"], meta["value_col"])
    price_series[key] = s
    print(
        f"{key:<8} | {len(s):>3} data | "
        f"{s.index.min().date()} s/d {s.index.max().date()} | "
        f"latest Rp {s.iloc[-1]:,.0f}/{meta['unit']}"
    )
```

---

## Bagian 4 — Estimasi Parameter Data-Driven

Parameter data-driven dihitung dari hubungan historis antara return harga komoditas dan return kurs.

**Model yang dipakai:**

$$r_{i,t}^{harga} = a_i + \beta_{i,0}\, r_t^{kurs} + \beta_{i,1}\, r_{t-1}^{kurs} + \beta_{i,2}\, r_{t-2}^{kurs} + \beta_{i,3}\, r_{t-3}^{kurs}$$

**Interpretasi:**

- `sensitivity` diambil dari akumulasi koefisien lag yang positif dan dibatasi agar stabil untuk simulasi.
- `delay` diambil dari lag dominan koefisien.
- `sigma_lokal` diambil dari standar deviasi residual model harga.
- `sigma_logistik` diaproksimasi dari komponen residual bersama lintas kebutuhan pokok.

```python
def estimate_ols_3lag(price_s, kurs_s, n_lags=3):
    """Estimasi sensitivitas dan delay harga terhadap return kurs dengan OLS lag."""
    df_reg = pd.DataFrame({"price": price_s, "kurs": kurs_s}).dropna().sort_index()
    df_reg["r_price"] = df_reg["price"].pct_change()
    df_reg["r_kurs"]  = df_reg["kurs"].pct_change()
    for lag in range(n_lags + 1):
        df_reg[f"r_kurs_lag{lag}"] = df_reg["r_kurs"].shift(lag)

    model_df = df_reg.dropna()
    y     = model_df["r_price"].to_numpy(dtype=float)
    X_lag = model_df[[f"r_kurs_lag{lag}" for lag in range(n_lags + 1)]].to_numpy(dtype=float)
    X     = np.column_stack([np.ones(len(model_df)), X_lag])

    coef, *_ = np.linalg.lstsq(X, y, rcond=None)
    intercept = float(coef[0])
    betas     = coef[1:]
    fitted    = X @ coef
    residual  = y - fitted

    beta_sum_raw        = float(np.sum(betas))
    beta_positive_sum   = float(np.sum(np.maximum(betas, 0)))
    sensitivity         = float(np.clip(beta_positive_sum, 0.02, 0.85))

    abs_betas       = np.abs(betas)
    delay_score     = (
        float(np.sum(abs_betas * np.arange(n_lags + 1)) / abs_betas.sum())
        if abs_betas.sum() > 0 else 1.5
    )
    dominant_lag        = int(np.argmax(abs_betas)) if len(abs_betas) else 0
    adjustment_speed    = float(np.clip(0.55 / (1 + delay_score), 0.12, 0.65))
    sigma_lokal         = float(np.clip(np.std(residual, ddof=1), 0.001, 0.05))

    return {
        "n_obs":            int(len(model_df)),
        "intercept":        intercept,
        "betas":            betas,
        "beta_sum_raw":     beta_sum_raw,
        "sensitivity":      sensitivity,
        "dominant_lag":     dominant_lag,
        "delay_score":      delay_score,
        "adjustment_speed": adjustment_speed,
        "sigma_lokal":      sigma_lokal,
        "residual":         pd.Series(residual, index=model_df.index, name="residual"),
    }


# Selaraskan kurs bersih ke frekuensi tanggal harga pangan.
kurs_daily       = kurs_clean.copy()
kurs_daily.index = pd.to_datetime(kurs_daily.index).normalize()
kurs_daily       = kurs_daily.groupby(kurs_daily.index).last().sort_index()

staple_estimates        = {}
residuals_for_logistics = []

for key, meta in STAPLE_SOURCES.items():
    est = estimate_ols_3lag(price_series[key], kurs_daily, n_lags=3)
    staple_estimates[key] = est
    residuals_for_logistics.append(est["residual"].rename(key))

residual_df      = pd.concat(residuals_for_logistics, axis=1).dropna()
shared_residual  = residual_df.mean(axis=1)
SIGMA_LOGISTIK   = float(np.clip(shared_residual.std(ddof=1), 0.001, 0.015))

rows = []
for key, meta in STAPLE_SOURCES.items():
    est = staple_estimates[key]
    rows.append({
        "item":             key,
        "label":            meta["label"],
        "n_obs":            est["n_obs"],
        "base_price":       price_series[key].iloc[-1],
        "beta_sum_raw":     est["beta_sum_raw"],
        "sensitivity":      est["sensitivity"],
        "dominant_lag":     est["dominant_lag"],
        "delay_score":      est["delay_score"],
        "adjustment_speed": est["adjustment_speed"],
        "sigma_lokal":      est["sigma_lokal"],
    })

df_estimates = pd.DataFrame(rows)

print(f"SIGMA_LOGISTIK (shared residual) = {SIGMA_LOGISTIK:.5f}")

df_estimates_display = df_estimates.copy()
df_estimates_display["base_price"] = df_estimates_display["base_price"].map(lambda x: f"Rp {x:,.0f}")
for col in ["beta_sum_raw", "sensitivity", "delay_score", "adjustment_speed", "sigma_lokal"]:
    df_estimates_display[col] = df_estimates[col].map(
        lambda x: f"{x:.4f}" if col not in ["delay_score", "adjustment_speed"] else f"{x:.3f}"
    )

display(df_estimates_display)
```

---

## Bagian 5 — Definisi Keranjang Barang Sensitif Dolar + Kebutuhan Pokok

Keranjang bulanan terdiri dari dua kelompok:

1. **Kebutuhan pokok data-driven** dari data historis lokal.
2. **Barang sensitif dolar assumption-backed** dengan baseline harga dan parameter eksplisit.

Barang assumption-backed sengaja dipisahkan dari item data-driven agar interpretasi metodologinya jelas.

```python
ASSUMPTION_ITEMS = {
    "obat_umum": {
        "label":              "Obat umum",
        "category":           "Kesehatan & sensitif dolar",
        "base_price":         25_000.0,
        "quantity_per_month": 2.0,
        "unit":               "unit",
        "sensitivity":        0.70,
        "adjustment_speed":   0.35,
        "sigma_lokal":        0.006,
        "parameter_source":   "assumption-backed",
    },
    "susu_formula": {
        "label":              "Susu formula / produk olahan impor",
        "category":           "Produk olahan impor",
        "base_price":         95_000.0,
        "quantity_per_month": 1.0,
        "unit":               "kaleng 400g",
        "sensitivity":        0.75,
        "adjustment_speed":   0.30,
        "sigma_lokal":        0.005,
        "parameter_source":   "assumption-backed",
    },
    "charger_kabel": {
        "label":              "Charger / kabel data",
        "category":           "Elektronik kecil",
        "base_price":         35_000.0,
        "quantity_per_month": 0.25,
        "unit":               "unit",
        "sensitivity":        0.85,
        "adjustment_speed":   0.45,
        "sigma_lokal":        0.008,
        "parameter_source":   "assumption-backed",
    },
    "sparepart_motor": {
        "label":              "Sparepart motor ringan (busi)",
        "category":           "Transport sensitif dolar",
        "base_price":         25_000.0,
        "quantity_per_month": 0.25,
        "unit":               "unit",
        "sensitivity":        0.65,
        "adjustment_speed":   0.35,
        "sigma_lokal":        0.006,
        "parameter_source":   "assumption-backed",
    },
    "deterjen": {
        "label":              "Deterjen bermerek",
        "category":           "Kebersihan bermerek",
        "base_price":         18_000.0,
        "quantity_per_month": 2.0,
        "unit":               "bungkus",
        "sensitivity":        0.35,
        "adjustment_speed":   0.25,
        "sigma_lokal":        0.004,
        "parameter_source":   "assumption-backed",
    },
    "lampu_led": {
        "label":              "Lampu LED 9W",
        "category":           "Elektronik kecil",
        "base_price":         13_700.0,
        "quantity_per_month": 0.25,
        "unit":               "unit",
        "sensitivity":        0.80,
        "adjustment_speed":   0.40,
        "sigma_lokal":        0.007,
        "parameter_source":   "assumption-backed",
    },
}


basket_params = {}
for key, meta in STAPLE_SOURCES.items():
    est = staple_estimates[key]
    basket_params[key] = {
        "label":              meta["label"],
        "category":           meta["category"],
        "base_price":         float(price_series[key].iloc[-1]),
        "quantity_per_month": float(meta["quantity_per_month"]),
        "unit":               meta["unit"],
        "sensitivity":        float(est["sensitivity"]),
        "adjustment_speed":   float(est["adjustment_speed"]),
        "sigma_lokal":        float(est["sigma_lokal"]),
        "parameter_source":   "data-driven",
    }

basket_params.update(ASSUMPTION_ITEMS)


def basket_params_to_df(params):
    return pd.DataFrame([
        {
            "item":               key,
            "label":              v["label"],
            "category":           v["category"],
            "base_price":         v["base_price"],
            "quantity_per_month": v["quantity_per_month"],
            "monthly_base_cost":  v["base_price"] * v["quantity_per_month"],
            "sensitivity":        v["sensitivity"],
            "adjustment_speed":   v["adjustment_speed"],
            "sigma_lokal":        v["sigma_lokal"],
            "parameter_source":   v["parameter_source"],
        }
        for key, v in params.items()
    ])


df_basket        = basket_params_to_df(basket_params)
BASE_BASKET_COST = float(df_basket["monthly_base_cost"].sum())

print(f"Jumlah item keranjang        : {len(df_basket)}")
print(f"Total baseline belanja/bulan : Rp {BASE_BASKET_COST:,.0f}")

df_basket_display = df_basket.sort_values(["parameter_source", "category", "item"]).copy()
df_basket_display["base_price"]         = df_basket_display["base_price"].map(lambda x: f"Rp {x:,.0f}")
df_basket_display["quantity_per_month"] = df_basket_display["quantity_per_month"].map(lambda x: f"{x:.2f}")
df_basket_display["monthly_base_cost"]  = df_basket_display["monthly_base_cost"].map(lambda x: f"Rp {x:,.0f}")
for col in ["sensitivity", "adjustment_speed", "sigma_lokal"]:
    df_basket_display[col] = df_basket[col].map(lambda x: f"{x:.3f}")

display(df_basket_display)

category_base = (
    df_basket.groupby("category", as_index=False)["monthly_base_cost"]
    .sum()
    .sort_values("monthly_base_cost", ascending=False)
)

fig, ax = plt.subplots(figsize=(11, 5))
ax.barh(category_base["category"], category_base["monthly_base_cost"], color="#457B9D")
ax.invert_yaxis()
ax.set_title("Baseline Belanja Bulanan per Kategori", fontsize=12, fontweight="bold")
ax.set_xlabel("Rp/bulan")
ax.grid(axis="x", alpha=0.3)
for i, row in category_base.iterrows():
    ax.text(
        row["monthly_base_cost"] * 1.01,
        list(category_base["category"]).index(row["category"]),
        f"Rp {row['monthly_base_cost']:,.0f}",
        va="center", fontsize=9
    )
plt.tight_layout()
plt.show()
```

---

## Bagian 6 — Simulasi Harga Item dan Total Belanja Bulanan

Fungsi berikut memakai model cost pass-through yang sama dengan notebook mikro. Bedanya, output utama bukan harga paket makan, tetapi total belanja bulanan.

```python
def simulate_basket_prices(kurs_path, params, sigma_logistik=SIGMA_LOGISTIK, seed=None):
    """Simulasi harga semua item keranjang untuk satu jalur kurs."""
    rng       = np.random.default_rng(seed)
    keys      = list(params.keys())
    n_items   = len(keys)
    days      = len(kurs_path) - 1

    prices      = np.zeros((n_items, days + 1), dtype=float)
    base_prices = np.array([params[k]["base_price"]         for k in keys], dtype=float)
    sensitivities = np.array([params[k]["sensitivity"]      for k in keys], dtype=float)
    speeds      = np.array([params[k]["adjustment_speed"]   for k in keys], dtype=float)
    sigma_lokal = np.array([params[k]["sigma_lokal"]        for k in keys], dtype=float)

    prices[:, 0] = base_prices

    for t in range(1, days + 1):
        kurs_change     = (kurs_path[t] - kurs_path[0]) / kurs_path[0]
        shock_logistik  = rng.normal(0, sigma_logistik)
        shock_lokal     = rng.normal(0, sigma_lokal, size=n_items)
        target          = base_prices * (1 + sensitivities * kurs_change + shock_logistik + shock_lokal)
        target          = np.maximum(target, base_prices * 0.50)  # guard agar harga tidak negatif/tidak realistis
        prices[:, t]    = prices[:, t - 1] + speeds * (target - prices[:, t - 1])

    return keys, prices


def calculate_basket_cost(price_matrix, params, keys):
    quantities = np.array([params[k]["quantity_per_month"] for k in keys], dtype=float)
    return price_matrix.T @ quantities


keys_sample, prices_sample = simulate_basket_prices(sample_kurs_path, basket_params, seed=123)
basket_cost_sample         = calculate_basket_cost(prices_sample, basket_params, keys_sample)

fig, axes = plt.subplots(2, 1, figsize=(12, 8), sharex=True)

axes[0].plot(sample_kurs_path, color="#D62828", linewidth=1.7)
axes[0].set_title("Contoh Jalur Kurs", fontweight="bold")
axes[0].set_ylabel("Rp/USD")
axes[0].grid(alpha=0.3)

axes[1].plot(basket_cost_sample, color="#1D3557", linewidth=2)
axes[1].axhline(BASE_BASKET_COST, color="black", linestyle="--", alpha=0.5,
                label=f"Baseline Rp {BASE_BASKET_COST:,.0f}")
axes[1].set_title("Contoh Jalur Total Belanja Bulanan", fontweight="bold")
axes[1].set_xlabel("Hari simulasi")
axes[1].set_ylabel("Rp/bulan")
axes[1].grid(alpha=0.3)
axes[1].legend()

plt.tight_layout()
plt.show()

print(f"Baseline belanja bulanan : Rp {BASE_BASKET_COST:,.0f}")
print(f"Akhir contoh simulasi    : Rp {basket_cost_sample[-1]:,.0f}")
print(
    f"Perubahan                : Rp {basket_cost_sample[-1] - BASE_BASKET_COST:,.0f} "
    f"({(basket_cost_sample[-1] - BASE_BASKET_COST) / BASE_BASKET_COST * 100:+.2f}%)"
)
```

---

## Bagian 7 — Monte Carlo Keranjang Bulanan

Monte Carlo dijalankan untuk melihat distribusi kemungkinan total belanja bulanan, bukan satu angka prediksi tunggal.

```python
def run_monte_carlo_basket(kurs_0, mu, sigma, params, days=200, n_runs=10_000, seed=2026):
    rng       = np.random.default_rng(seed)
    keys      = list(params.keys())
    quantities = np.array([params[k]["quantity_per_month"] for k in keys], dtype=float)
    base_prices = np.array([params[k]["base_price"] for k in keys], dtype=float)
    base_cost   = float(np.sum(base_prices * quantities))

    final_costs       = np.zeros(n_runs, dtype=float)
    final_item_prices = np.zeros((n_runs, len(keys)), dtype=float)
    final_kurs        = np.zeros(n_runs, dtype=float)

    for run in range(n_runs):
        if (run + 1) % 2000 == 0:
            print(f"Progress: {run + 1:,}/{n_runs:,} runs selesai")

        path = simulate_gbm_path(kurs_0, mu, sigma, days=days,
                                 seed=int(rng.integers(0, 2**32 - 1)))
        item_keys, prices = simulate_basket_prices(path, params,
                                                   seed=int(rng.integers(0, 2**32 - 1)))
        final_prices            = prices[:, -1]
        final_item_prices[run]  = final_prices
        final_costs[run]        = float(np.sum(final_prices * quantities))
        final_kurs[run]         = path[-1]

    return {
        "keys":              keys,
        "base_cost":         base_cost,
        "base_prices":       base_prices,
        "quantities":        quantities,
        "final_costs":       final_costs,
        "final_item_prices": final_item_prices,
        "final_kurs":        final_kurs,
    }


print("Menjalankan Monte Carlo keranjang bulanan 10,000 runs...")
mc_basket = run_monte_carlo_basket(KURS_AWAL, MU, SIGMA, basket_params, days=DAYS, n_runs=10_000)
print("\nMonte Carlo keranjang bulanan selesai.")

final_costs  = mc_basket["final_costs"]
base_cost    = mc_basket["base_cost"]
increase_rp  = final_costs - base_cost
increase_pct = increase_rp / base_cost * 100

percentile_specs = [
    ("Min",          np.min(final_costs),              None),
    ("P5",           np.percentile(final_costs,  5),   5),
    ("P25",          np.percentile(final_costs, 25),   25),
    ("P50 (median)", np.percentile(final_costs, 50),   50),
    ("P75",          np.percentile(final_costs, 75),   75),
    ("P95",          np.percentile(final_costs, 95),   95),
    ("Mean",         np.mean(final_costs),              None),
    ("Max",          np.max(final_costs),               None),
]

print("STATISTIK HASIL MONTE CARLO (Total Belanja Bulanan — Hari Akhir)")
print("=" * 78)
print(f"N runs             : {len(final_costs):,}")
print(f"Base belanja/bulan : Rp {base_cost:,.0f}")
print()
print(f"{'Percentile':<15} {'Belanja':>16} {'Δ Rp':>16} {'Δ %':>10}")
print("-" * 78)
for label, value, _prob in percentile_specs:
    delta_rp  = value - base_cost
    delta_pct = delta_rp / base_cost * 100
    print(f"{label:<15} Rp {value:>13,.0f} Rp {delta_rp:>13,.0f} {delta_pct:>9.2f}%")

print()
print("Interpretasi Risiko Belanja Bulanan:")
print("-" * 50)
for threshold in [5, 10, 15, 20]:
    prob = np.mean(increase_pct > threshold) * 100
    print(f"Probabilitas belanja naik > {threshold:>2}% : {prob:6.2f}%")

print(f"Probabilitas belanja turun > 5%      : {np.mean(increase_pct < -5) * 100:6.2f}%")

p5, p95 = np.percentile(final_costs, [5, 95])
print()
print("Dalam 90% kasus (P5-P95), total belanja bulanan berkisar:")
print(f"  Rp {p5:,.0f} s/d Rp {p95:,.0f}")
print(f"  atau {(p5 - base_cost) / base_cost * 100:+.1f}% s/d {(p95 - base_cost) / base_cost * 100:+.1f}% dari baseline")
```

---

## Bagian 8 — Visualisasi Hasil dan Kontribusi Kategori

```python
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

axes[0].hist(final_costs, bins=60, color="#457B9D", alpha=0.75, edgecolor="white")
axes[0].axvline(base_cost, color="green", linestyle="--", linewidth=2,
                label=f"Baseline Rp {base_cost:,.0f}")
axes[0].axvline(np.percentile(final_costs, 50), color="black", linestyle="-",
                linewidth=1.5, label="Median")
axes[0].axvline(np.percentile(final_costs, 95), color="red", linestyle=":",
                linewidth=2, label="P95")
axes[0].set_title("Distribusi Total Belanja Bulanan", fontweight="bold")
axes[0].set_xlabel("Rp/bulan")
axes[0].set_ylabel("Frekuensi")
axes[0].legend()
axes[0].grid(alpha=0.25)

axes[1].hist(increase_pct, bins=60, color="#E76F51", alpha=0.75, edgecolor="white")
axes[1].axvline(0,  color="black",  linestyle="--", linewidth=1.5)
axes[1].axvline(5,  color="orange", linestyle=":",  linewidth=2, label=">5%")
axes[1].axvline(10, color="red",    linestyle=":",  linewidth=2, label=">10%")
axes[1].set_title("Distribusi Kenaikan Belanja (%)", fontweight="bold")
axes[1].set_xlabel("Kenaikan dari baseline (%)")
axes[1].set_ylabel("Frekuensi")
axes[1].legend()
axes[1].grid(alpha=0.25)

plt.tight_layout()
plt.show()


keys             = mc_basket["keys"]
final_item_mean  = mc_basket["final_item_prices"].mean(axis=0)
base_prices      = mc_basket["base_prices"]
quantities       = mc_basket["quantities"]

item_contrib = []
for idx, key in enumerate(keys):
    param    = basket_params[key]
    delta_rp = (final_item_mean[idx] - base_prices[idx]) * quantities[idx]
    item_contrib.append({
        "item":               key,
        "label":              param["label"],
        "category":           param["category"],
        "parameter_source":   param["parameter_source"],
        "base_monthly":       base_prices[idx] * quantities[idx],
        "mean_final_monthly": final_item_mean[idx] * quantities[idx],
        "mean_delta_rp":      delta_rp,
        "mean_delta_pct_item": (final_item_mean[idx] - base_prices[idx]) / base_prices[idx] * 100,
    })

df_contrib = pd.DataFrame(item_contrib)

category_contrib = df_contrib.groupby("category", as_index=False).agg(
    base_monthly       = ("base_monthly",       "sum"),
    mean_final_monthly = ("mean_final_monthly", "sum"),
    mean_delta_rp      = ("mean_delta_rp",      "sum"),
).sort_values("mean_delta_rp", ascending=False)

category_contrib["mean_delta_pct_category"] = (
    category_contrib["mean_delta_rp"] / category_contrib["base_monthly"] * 100
)

fig, axes = plt.subplots(1, 2, figsize=(15, 5))

plot_cat = category_contrib.sort_values("mean_delta_rp")
axes[0].barh(plot_cat["category"], plot_cat["mean_delta_rp"], color="#2A9D8F")
axes[0].set_title("Kontribusi Rata-rata Kenaikan per Kategori", fontweight="bold")
axes[0].set_xlabel("Rp/bulan")
axes[0].axvline(0, color="black", linewidth=1)
axes[0].grid(axis="x", alpha=0.3)

plot_items = df_contrib.sort_values("mean_delta_rp", ascending=False).head(10).sort_values("mean_delta_rp")
axes[1].barh(plot_items["label"], plot_items["mean_delta_rp"], color="#F4A261")
axes[1].set_title("Top 10 Item Penyumbang Kenaikan Rata-rata", fontweight="bold")
axes[1].set_xlabel("Rp/bulan")
axes[1].axvline(0, color="black", linewidth=1)
axes[1].grid(axis="x", alpha=0.3)

plt.tight_layout()
plt.show()

print("Kontribusi kategori:")
category_contrib_display = category_contrib.copy()
for col in ["base_monthly", "mean_final_monthly", "mean_delta_rp"]:
    category_contrib_display[col] = category_contrib_display[col].map(lambda x: f"Rp {x:,.0f}")
category_contrib_display["mean_delta_pct_category"] = (
    category_contrib["mean_delta_pct_category"].map(lambda x: f"{x:+.2f}%")
)
display(category_contrib_display)


# Perbandingan keranjang: kebutuhan pokok saja vs keranjang penuh sensitif dolar.
staple_keys    = [k for k, v in basket_params.items() if v["parameter_source"] == "data-driven"]
sensitive_keys = list(basket_params.keys())


def subset_params(params, selected_keys):
    return {k: params[k] for k in selected_keys}


print("Menjalankan pembanding: kebutuhan pokok saja (3,000 runs untuk ringkas)...")
mc_staples_only = run_monte_carlo_basket(
    KURS_AWAL, MU, SIGMA,
    subset_params(basket_params, staple_keys),
    days=DAYS,
    n_runs=3_000,
    seed=777,
)

comparison_rows = []
for name, result in [
    ("Kebutuhan pokok saja",                    mc_staples_only),
    ("Kebutuhan pokok + barang sensitif dolar", mc_basket),
]:
    costs = result["final_costs"]
    base  = result["base_cost"]
    pct   = (costs - base) / base * 100
    comparison_rows.append({
        "keranjang":        name,
        "base_cost":        base,
        "mean_final_cost":  costs.mean(),
        "mean_increase_pct": pct.mean(),
        "p95_increase_pct":  np.percentile(pct, 95),
        "prob_gt_5pct":      np.mean(pct >  5) * 100,
        "prob_gt_10pct":     np.mean(pct > 10) * 100,
    })

df_compare = pd.DataFrame(comparison_rows)

df_compare_display = df_compare.copy()
for col in ["base_cost", "mean_final_cost"]:
    df_compare_display[col] = df_compare_display[col].map(lambda x: f"Rp {x:,.0f}")
for col in ["mean_increase_pct", "p95_increase_pct"]:
    df_compare_display[col] = df_compare[col].map(lambda x: f"{x:+.2f}%")
for col in ["prob_gt_5pct", "prob_gt_10pct"]:
    df_compare_display[col] = df_compare[col].map(lambda x: f"{x:.2f}%")

display(df_compare_display)
```

---

## Bagian 9 — Interpretasi Akhir

Paket makan lokal pada notebook mikro menunjukkan dampak kurs yang relatif terbatas karena komponennya banyak berasal dari pasar domestik. Pada notebook makro ini, keranjang diperluas dengan **obat, susu formula/produk olahan impor, charger/kabel data, sparepart motor, deterjen bermerek, dan lampu LED**.

Dengan struktur ini, simulasi menunjukkan bahwa **dampak kurs tidak merata**:

- Kebutuhan pokok lokal cenderung lebih tahan.
- Barang dengan kandungan impor lebih tinggi cenderung lebih sensitif.
- Efek banyak item dapat terkumpul menjadi perubahan total belanja bulanan yang lebih terasa bagi rumah tangga.

> **Catatan:** Model ini tetap bersifat edukatif, bukan prediksi harga resmi.