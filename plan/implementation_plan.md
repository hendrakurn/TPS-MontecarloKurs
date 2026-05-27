# Implementation Plan
# Simulasi Dampak Pelemahan Rupiah terhadap Harga Kebutuhan Sehari-hari

---

## 1. Ringkasan Proyek

Proyek ini membuat aplikasi simulasi interaktif berbasis Python + Streamlit yang menunjukkan bagaimana pelemahan rupiah terhadap dolar AS dapat merambat ke harga kebutuhan sehari-hari melalui rantai pasok.

**Yang disimulasikan:** pergerakan kurs USD/IDR secara acak selama 60 hari virtual, dan dampaknya terhadap harga 7 barang kebutuhan sehari-hari.

**Yang dimaksud Monte Carlo:** simulasi 60 hari itu dijalankan 1000 kali dengan angka acak berbeda di setiap run, sehingga menghasilkan distribusi kemungkinan kenaikan harga — bukan satu angka tunggal.

**Framing penting:** model ini bukan prediksi harga. Model ini adalah alat edukasi yang menunjukkan *mekanisme transmisi* — bagaimana ketidakpastian kurs merambat melalui rantai pasok dan menghasilkan ketidakpastian harga.

---

## 2. Model Yang Digunakan

### 2.1 Model Kurs — Geometric Brownian Motion (GBM)

Kurs bergerak acak setiap hari mengikuti:

```
kurs_t = kurs_{t-1} × (1 + shock_t)
shock_t ~ Normal(μ, σ)
```

- `μ` = tren harian (positif = rupiah melemah, negatif = menguat)
- `σ` = volatilitas harian (besar = kurs tidak stabil)
- Parameter dikalibrasi dari data historis, bukan dikarang

### 2.2 Model Harga Barang — Cost Pass-Through dengan Lag

Setiap hari, setiap barang dihitung dua langkah:

**Langkah 1 — Hitung target harga ideal:**
```
kurs_change   = (kurs_t - kurs_awal) / kurs_awal

target_harga  = harga_awal × (1
                  + sensitivitas × kurs_change
                  + shock_logistik
                  + shock_lokal)
```

**Langkah 2 — Harga aktual bergerak lambat menuju target (ada delay):**
```
harga_t = harga_{t-1} + adjustment_speed × (target_harga - harga_{t-1})
```

Penjelasan komponen:

| Komponen | Sumber Acak? | Per Barang? | Merepresentasikan |
|---|---|---|---|
| `sensitivitas × kurs_change` | Tidak | Ya | Kandungan impor di rantai pasok |
| `shock_logistik` | Ya, Normal(0, σ_logistik) | Tidak (sama semua) | Gangguan BBM, distribusi, logistik |
| `shock_lokal` | Ya, Normal(0, σ_lokal_i) | Ya | Stok, panen, keputusan distributor lokal |
| `adjustment_speed` | Tidak | Ya | Kecepatan penyesuaian harga (delay stok) |

### 2.3 Model Monte Carlo

```
for run in range(1000):
    kurs[0] = kurs_awal
    harga_i[0] = harga_awal_i  (untuk setiap barang i)

    for hari in range(1, 61):
        shock_kurs      = Normal(μ, σ)
        kurs[hari]      = kurs[hari-1] × (1 + shock_kurs)
        kurs_change     = (kurs[hari] - kurs_awal) / kurs_awal

        shock_logistik  = Normal(0, σ_logistik)

        for setiap barang i:
            shock_lokal = Normal(0, σ_lokal_i)
            target      = harga_awal_i × (1
                            + sensitivitas_i × kurs_change
                            + shock_logistik
                            + shock_lokal)
            harga_i[hari] = harga_i[hari-1]
                            + speed_i × (target - harga_i[hari-1])

    simpan: kurs_akhir, kenaikan_harga_tiap_barang, kenaikan_keranjang
```

Output dari 1000 run: tabel 1000 baris berisi hasil akhir setiap skenario.

---

## 3. Kalibrasi Parameter dari Data

### 3.1 Parameter Kurs (μ dan σ) — dari Data Historis

Diambil dari data USD/IDR harian via `yfinance`. Setiap skenario dikalibrasi dari periode berbeda yang punya karakter ekonomi jelas:

| Skenario | Periode Data | Kondisi Nyata | Cara Kalibrasi |
|---|---|---|---|
| Stabil | Jan 2017 – Des 2017 | Relatif tenang, BI menjaga kurs | `μ = mean(return harian)`, `σ = std(return harian)` |
| Melemah Bertahap | Jan 2022 – Des 2022 | Fed rate hike, rupiah melemah konsisten | idem |
| Krisis | Mar 2020 – Des 2020 | COVID crash + pemulihan bertahap | idem |
| Volatil Tinggi | Jan 2018 – Des 2018 | Perang dagang AS-China | idem |

Kode kalibrasi:
```python
import yfinance as yf
import numpy as np

def kalibrasi(start, end):
    data = yf.download("IDR=X", start=start, end=end, auto_adjust=True)
    returns = data["Close"].pct_change().dropna()
    return float(returns.mean()), float(returns.std())
```

### 3.2 Parameter Sensitivitas — dari Asumsi Kandungan Impor

Berdasarkan estimasi porsi komponen impor di rantai pasok masing-masing barang. Didukung referensi laporan BPS atau studi pass-through exchange rate Indonesia.

| Barang | Harga Awal | Sensitivitas | Alasan |
|---|---|---|---|
| Beras | Rp 15.000/kg | 0.15 | Produksi lokal, impor lewat pupuk + BBM distribusi |
| Minyak goreng | Rp 18.000/liter | 0.35 | CPO lokal tapi distribusi + kemasan ada komponen impor |
| Gula | Rp 17.000/kg | 0.30 | Sebagian pasokan masih bergantung impor |
| Pupuk | Rp 12.000/kg | 0.55 | Bahan baku gas + komponen impor cukup besar |
| Pakan ternak | Rp 10.000/kg | 0.50 | Komponen bahan baku terkait pasar global |
| Obat umum | Rp 25.000/unit | 0.70 | Bahan baku API ~70% impor |
| Elektronik kecil | Rp 30.000/unit | 0.80 | Hampir seluruh komponen impor |

*Catatan: angka harga awal bisa diperbarui dari data BPS/PIHPS saat implementasi.*

### 3.3 Parameter Shock dan Speed — Asumsi Terjelaskan

| Parameter | Nilai | Justifikasi |
|---|---|---|
| `σ_logistik` | 0.002–0.005 | Fraksi dari σ_kurs; biaya logistik lebih stabil dari kurs |
| `σ_lokal_i` | 0.001–0.004 | Lebih kecil dari logistik; faktor lokal lebih teredam |
| `adjustment_speed` beras | 0.08–0.12 | Stok penyangga panjang, penyesuaian lambat |
| `adjustment_speed` obat | 0.30–0.40 | Stok cepat habis, penyesuaian lebih cepat |
| `adjustment_speed` elektronik | 0.35–0.45 | Barang impor langsung, penyesuaian cepat |

---

## 4. Output Aplikasi

### 4.1 Output Per Skenario (dari 1000 run)

Untuk setiap barang:
- Rata-rata kenaikan harga di hari ke-60
- Median, P10 (skenario baik), P90 (skenario buruk)
- Peluang kenaikan melampaui ambang tertentu (misal >5%, >10%)

Untuk keranjang belanja:
- Rata-rata kenaikan total belanja
- Peluang belanja naik >5% dan >10%

### 4.2 Visualisasi

| Grafik | Isi | Manfaat |
|---|---|---|
| Time-series kurs | 1 jalur kurs per run (animasi atau fan chart 1000 jalur) | Menunjukkan mekanisme pergerakan acak |
| Time-series harga | Jalur harga 7 barang dalam satu run | Menunjukkan delay dan perbedaan kecepatan respons |
| Histogram | Distribusi kenaikan harga dari 1000 run | Menunjukkan ketidakpastian dan rentang kemungkinan |
| Bar chart | Perbandingan rata-rata kenaikan per barang | Menunjukkan barang paling sensitif |
| Fan chart | Semua 1000 jalur kurs sekaligus (opacity rendah) | Visualisasi ketidakpastian jalur |
| Ringkasan teks | Kalimat probabilistik sederhana | Output yang bisa dipahami masyarakat umum |

### 4.3 Contoh Kalimat Output

```
Dalam simulasi skenario Melemah Bertahap (kalibrasi 2022):
- Keranjang belanja rata-rata naik 6.8% setelah 60 hari.
- Barang paling terdampak: obat umum (+9.8%) dan elektronik (+12.3%).
- Peluang total belanja naik lebih dari 5%: 74%.
- Beras relatif terlindungi: rata-rata hanya naik 3.2%.
```

---

## 5. Struktur Aplikasi Streamlit

```
finalProjek/
├── app.py                     # main Streamlit app
├── simulation/
│   ├── __init__.py
│   ├── exchange_rate.py       # GBM kurs: fungsi simulate_exchange_rate()
│   ├── price_model.py         # transmisi harga: fungsi simulate_prices()
│   └── monte_carlo.py         # runner: fungsi run_monte_carlo()
├── config/
│   ├── scenarios.py           # μ, σ hasil kalibrasi per skenario
│   └── goods_params.py        # parameter 7 barang (harga, sensitivitas, speed, dll)
├── calibration/
│   └── calibrate.py           # skrip kalibrasi μ, σ dari yfinance (jalankan sekali)
└── utils/
    └── visualizations.py      # fungsi grafik Plotly
```

### Halaman App

**Sidebar (parameter kontrol):**
- Dropdown pilih skenario (Stabil / Melemah / Krisis / Volatil)
- Slider kurs awal
- Slider durasi simulasi (30–90 hari)
- Slider jumlah run Monte Carlo (100–1000)
- Opsional: slider sensitivitas per barang untuk eksplorasi

**Main panel:**
- Tab 1: Simulasi satu jalur (time-series kurs + harga animasi)
- Tab 2: Hasil Monte Carlo (histogram distribusi, fan chart)
- Tab 3: Perbandingan skenario (bar chart semua skenario sekaligus)
- Tab 4: Ringkasan insight (kalimat sederhana + tabel probabilitas)

---

## 6. Urutan Build

### Tahap 1 — Kalibrasi (1–2 jam)
- [ ] Buat `calibration/calibrate.py`
- [ ] Download data USD/IDR dari yfinance untuk 4 periode
- [ ] Hitung μ, σ per periode
- [ ] Simpan hasil ke `config/scenarios.py`

### Tahap 2 — Core Simulation (2–3 jam)
- [ ] Buat `simulation/exchange_rate.py` → fungsi `simulate_exchange_rate(mu, sigma, days, kurs_awal)`
- [ ] Buat `simulation/price_model.py` → fungsi `simulate_prices(kurs_series, goods_params)`
- [ ] Test dengan grafik sederhana: pastikan delay terlihat, sensitivitas tinggi = naik lebih cepat
- [ ] Buat `simulation/monte_carlo.py` → fungsi `run_monte_carlo(params, n_runs=1000)`

### Tahap 3 — Validasi Model (1 jam)
- [ ] Cek: skenario stabil menghasilkan kenaikan lebih kecil dari skenario krisis
- [ ] Cek: obat selalu lebih terdampak dari beras
- [ ] Cek: distribusi 1000 run membentuk kurva yang masuk akal (bukan semua sama)
- [ ] Cek: delay terlihat jelas di grafik time-series

### Tahap 4 — Streamlit App (3–4 jam)
- [ ] Buat `app.py` dengan sidebar parameter
- [ ] Tab 1: grafik time-series single run
- [ ] Tab 2: histogram + fan chart dari Monte Carlo
- [ ] Tab 3: perbandingan antar skenario
- [ ] Tab 4: ringkasan teks probabilistik

### Tahap 5 — Analisis Sensitivitas (1 jam)
- [ ] Jalankan 4 skenario, catat hasilnya
- [ ] Dokumentasikan: barang paling sensitif, skenario paling berbahaya
- [ ] Buat tabel perbandingan untuk artikel

### Tahap 6 — Polish dan Deploy (1–2 jam)
- [ ] Tambahkan label dan penjelasan di setiap grafik
- [ ] Pastikan semua angka punya satuan dan konteks yang jelas
- [ ] Deploy ke Streamlit Community Cloud

---

## 7. Asumsi Yang Harus Disebutkan di Artikel

1. Kurs dimodelkan sebagai GBM — mengasumsikan perubahan harian mengikuti distribusi Normal.
2. Parameter μ dan σ dikalibrasi dari data historis periode tertentu; perilaku masa depan diasumsikan serupa.
3. Sensitivitas tiap barang adalah asumsi berdasarkan estimasi kandungan impor, bukan estimasi ekonometrik formal.
4. Model tidak memasukkan kebijakan subsidi, intervensi BI, musim panen, atau perubahan permintaan besar-besaran.
5. Harga aktual tidak harus naik hanya karena kurs naik — delay, stok, dan faktor lokal dapat meredam atau menunda dampaknya.
6. Model ini bersifat edukatif, bukan alat prediksi harga resmi.

---

## 8. Stack Teknologi

```
Python 3.x
├── streamlit       → app interaktif
├── numpy           → simulasi acak + Monte Carlo
├── pandas          → tabel data
├── plotly          → grafik interaktif
├── yfinance        → data kurs historis (kalibrasi)
└── scipy           → regresi (opsional, untuk estimasi sensitivitas)
```

Install:
```bash
pip install streamlit numpy pandas plotly yfinance scipy
```
