# 🚀 Cara Menjalankan Dash App (Simulasi Interaktif)

## Prerequisites
- Python 3.8+
- Project folder: `/home/hendra/Documents/TPS/finalProjek`

## Step 1: Setup Virtual Environment (First Time Only)

```bash
cd /home/hendra/Documents/TPS/finalProjek

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Linux/Mac
# OR
venv\Scripts\activate  # On Windows

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
```

## Step 2: Run Dash App

```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Run dash app
python dash_app.py
```

Expected output:
```
Dash is running on http://127.0.0.1:8050

WARNING in werkzeug: Press CTRL+C to quit
```

## Step 3: Open in Browser

Buka browser (Chrome, Firefox, Safari, atau Edge) dan pergi ke:

```
http://localhost:8050
```

atau

```
http://127.0.0.1:8050
```

## Features 🎨

### Left Sidebar (Parameter Controls)
- **Skenario Kurs:** Pilih skenario (Kondisi Terkini, Stabil, Krisis, dll)
- **Kurs Awal:** Slider 14k-18k Rp/USD
- **Durasi Simulasi:** 30-90 hari
- **Jumlah MC Runs:** 100-1000
- **Volatilitas Logistik:** 0.001-0.010
- **Sensitivitas Paket:** Per-paket sliders (6 paket makan)

**💡 Real-time:** Semua chart dan metrics update INSTANTLY saat kamu geser slider!

### Main Content (3 Tabs)

#### Tab 1: 📈 Simulasi Animasi
**Animated Charts:**
- **Kurs Chart:** Garis kurs bergerak hari per hari (animasi GBM)
- **Price Chart:** 6 garis harga paket makan bergerak bersamaan (ada lag)

**Controls:**
- ▶ **Play:** Mulai animasi (otomatis step-by-step)
- ⏸ **Pause:** Pause animasi
- ↻ **Reset:** Kembali ke hari 0

**Cara Lihat:**
1. Klik "Play" di kurs chart
2. Lihat garis bergerak dari kiri ke kanan (satu hari per frame, 100ms per frame)
3. Amati harga paket juga bergerak BUT lebih lambat (lag effect)
4. Klik "Pause" untuk berhenti dan lihat detail hari tertentu

#### Tab 2: 📊 Distribusi Monte Carlo
**Untuk Visualisasi Ketidakpastian:**
- **Fan Chart:** Rentang prediksi (P10, P25, Median, P75, P90)
- **Histogram:** Distribusi kenaikan harga 6 paket

**Cara Baca:**
- Lebar fan chart = ketidakpastian
- Semakin lebar = semakin uncertain
- Histogram menunjukkan distribusi probabilitas dari 500 simulasi

#### Tab 3: 📖 Info & Hasil
**Tabel Statistik:**
| Kolom | Arti |
|-------|------|
| Paket Makan | Nama paket (6 options) |
| Harga Awal | Harga hari 0 |
| Rata-rata Akhir | Expected final price (rata-rata 500 runs) |
| Perubahan | Persentase kenaikan |
| P10 | Percentile 10 (skenario baik) |
| P90 | Percentile 90 (skenario berat) |
| P(>5%) | Peluang harga naik >5% |

---

## Troubleshooting ❌

### Error: "ModuleNotFoundError: No module named 'dash'"
**Solution:**
```bash
# Make sure venv is activated
source venv/bin/activate

# Re-install requirements
pip install -r requirements.txt
```

### Error: "Address already in use :8050"
**Solution:** Port 8050 sudah dipakai. Ubah port di kode:
```python
# Di dash_app.py, ubah line terakhir dari:
app.run_server(debug=True, port=8050)

# Menjadi:
app.run_server(debug=True, port=8051)  # atau port lain yang available
```

Atau kill process yang pakai port 8050:
```bash
# Linux/Mac
lsof -i :8050
kill -9 <PID>

# Windows
netstat -ano | findstr :8050
taskkill /PID <PID> /F
```

### Error: "yfinance" atau module lain tidak ditemukan
**Solution:**
```bash
source venv/bin/activate
pip install -r requirements.txt --upgrade
```

### App lambat / chart tidak update
**Solution:**
- Coba kurangi MC runs dari 500 ke 250 (slider)
- Browser cache bisa bikin lambat, coba refresh (F5 atau Cmd+R)

---

## Development Mode 🔧

### Debug Mode (Auto Reload)
App sudah jalan di `debug=True`, jadi:
- Setiap perubahan file Python auto-reload
- Error traceback di terminal jelas
- Tidak perlu restart manual (biasanya)

### Disable Debug (Production)
Ubah di `dash_app.py`:
```python
# Dari:
app.run_server(debug=True, port=8050)

# Menjadi:
app.run_server(debug=False, host='0.0.0.0', port=8050)
```

---

## Tips Penggunaan 💡

### 1. Eksplorasi Sensitivitas
```
Geser slider sensitivitas "Mie Ayam Bakso" dari 0.38 → 0.50:
- Lihat histogram bergeser (harga Mie naik lebih tinggi)
- Lihat warna "Mie Ayam" di price chart berubah kurva-nya
- Lihat metric "Paket Paling Terdampak" berubah ke Mie Ayam
```

### 2. Bandingkan Skenario
```
Ubah skenario dari "Kondisi Terkini" → "Krisis":
- Fan chart jadi jauh lebih lebar (ketidakpastian tinggi)
- Histogram bergeser kanan (harga naik lebih banyak)
- Metrics berubah (P90% meningkat drastis)
```

### 3. Animasi Slow-Motion
Modifikasi `dash_app.py` untuk animasi lebih lambat:
```python
# Di create_animated_kurs_chart(), ubah duration dari 100ms ke 200ms:
dict(
    args=[None, {"frame": {"duration": 200, "redraw": True},  # 200 instead of 100
                "fromcurrent": True}],
    label="▶ Play",
    method="animate"
)
```

### 4. Batch Test Multiple Parameters
Catat hasil output:
1. Run dengan skenario X
2. Catat metrics (kenaikan basket, P90%)
3. Ubah skenario Y
4. Bandingkan hasilnya

---

## Performance Notes ⚡

- **MC Runs 500:** ~2-3 detik update
- **MC Runs 1000:** ~4-5 detik update
- **Animasi:** Smooth pada browser modern (Chrome, Firefox, Edge)
- **Local server:** Cepat karena tidak perlu internet

---

## Next: Optimization Ideas 🎯

Kalau ada performa issue, bisa optimize:
1. **Cache hasil simulasi** (sudah ada `dcc.Store`)
2. **Lazy load tabs** (jangan jalankan semua chart sekaligus)
3. **Reduce animation frames** (skip beberapa hari untuk lebih cepat)
4. **Server-side caching** dengan Redis

---

## Questions? 🤔

Kalau ada masalah saat run:
1. Check terminal output (ada error message)
2. Buka browser dev tools (F12) untuk JS error
3. Coba restart server (Ctrl+C, then `python dash_app.py`)

Happy exploring! 🚀
