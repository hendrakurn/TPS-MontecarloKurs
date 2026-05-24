# Simulasi Kurs Rupiah & Harga Makan Sehari-hari

Simulasi interaktif yang menunjukkan bagaimana pelemahan rupiah terhadap dolar
AS dapat merambat ke harga makan sehari-hari melalui rantai pasok.

## Cara Menjalankan

### 1. Install dependensi
```bash
pip install -r requirements.txt
```

### 2. (Opsional) Kalibrasi parameter kurs dari data terbaru
```bash
python calibration/calibrate.py
```
Salin output `mu` dan `sigma` untuk skenario "Kondisi Terkini" ke
`config/scenarios.py`.

### 3. Jalankan aplikasi
```bash
streamlit run app.py
```

Buka browser di `http://localhost:8501`.

## Validasi Model (tanpa internet)
```bash
python3 validate.py
```
Memastikan inti simulasi bekerja benar sebelum menjalankan Streamlit.

## Struktur Proyek
```
├── app.py                     # Streamlit app utama
├── simulation/
│   ├── exchange_rate.py       # GBM kurs (simulate_exchange_rate)
│   ├── price_model.py         # Cost pass-through + lag (simulate_prices)
│   └── monte_carlo.py         # Runner Monte Carlo (run_monte_carlo)
├── config/
│   ├── scenarios.py           # Parameter μ, σ per skenario
│   └── goods_params.py        # 6 paket makan + parameter
├── calibration/
│   └── calibrate.py           # Kalibrasi μ, σ dari data yfinance
├── utils/
│   └── visualizations.py      # Fungsi grafik Plotly
└── validate.py                # Sanity check offline
```

## Model

- **Kurs**: Geometric Brownian Motion — `kurs_t = kurs_{t-1} × (1 + Normal(μ,σ))`
- **Harga**: Cost pass-through dengan delay — `price_t = price_{t-1} + speed × (target - price_{t-1})`
- **Monte Carlo**: 100–1000 run untuk mendapatkan distribusi kemungkinan

## Deploy ke Streamlit Community Cloud

1. Push kode ke GitHub
2. Buka [share.streamlit.io](https://share.streamlit.io)
3. Hubungkan repo dan set `app.py` sebagai entry point
4. Deploy — gratis untuk repo publik
