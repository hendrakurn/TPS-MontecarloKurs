# 🚀 Dash App v2 - Panduan Lengkap

**Version:** v2 (Improved dengan Keranjang Belanja + MC Run Terpisah + Ensemble Paths)

## 🎯 Fitur Utama

### **Tab 1: 📈 Simulasi Single-Run (Animasi)**
- Menampilkan 1 jalur simulasi dengan animasi hari per hari
- **Kurs Chart:** Pergerakan kurs menggunakan GBM
- **Price Chart:** Harga 6 paket makan bergerak dengan lag effect
- **Controls:** Play/Pause/Reset buttons

**Cara Lihat:**
```
1. Klik tombol "▶ Play" di kurs chart
2. Lihat garis bergerak hari per hari
3. Amati bagaimana harga paket juga bergerak (lebih lambat = lag effect)
4. Klik "Pause" untuk berhenti dan lihat detail
```

---

### **Tab 2: 📊 Monte Carlo - Paket Makan**
- **Ensemble Paths:** 100 jalur berbeda ditampilkan sebagai thin grey lines
- **Percentile Lines:** 3 garis tebal di atas
  - 🔴 **P95 (Merah)** = Skenario Berat (kemungkinan harga naik banyak)
  - 🟠 **P50 (Orange)** = Median (kemungkinan rata-rata)
  - 🟢 **P5 (Hijau)** = Skenario Baik (kemungkinan harga stabil)

**Interpretasi:**
- Lebar antara P5-P95 = ketidakpastian/volatilitas
- Semakin lebar = semakin uncertain
- Setiap thin line = 1 kemungkinan (dari 100+ simulasi)

**Paket yang ditampilkan:** 6 paket (Nasi Ayam, Mie Ayam, Kopi Susu, dll)

---

### **Tab 3: 🛒 Monte Carlo - Keranjang Belanja**
- **Keranjang Belanja Mingguan** = agregasi semua 6 paket
- Format sama dengan Tab 2 (ensemble paths + percentiles)
- **Quantities:** Berapa kali per minggu tiap paket dimakan
  - Nasi Ayam: 5x seminggu
  - Mie Ayam: 3x seminggu
  - Kopi Susu: 7x seminggu (paling sering)
  - dll

**Interpretasi:**
- Menunjukkan total biaya belanja mingguan
- Baseline (garis putus) = biaya awal
- Membantu keputusan household budgeting

---

### **Tab 4: 📖 Statistik & Info**
#### **Tabel 1: Statistik per Paket Makan**
| Kolom | Arti |
|-------|------|
| Paket Makan | Nama paket (6 options) |
| Harga Awal | Baseline price hari 0 |
| Rata-rata Akhir | Expected final price (mean dari MC runs) |
| Perubahan | Persentase kenaikan rata-rata |
| P5 | Percentile 5 (best case) |
| P95 | Percentile 95 (worst case) |
| P(>5%) | Peluang harga naik >5% |

#### **Tabel 2: Statistik Keranjang Belanja**
- Total biaya baseline
- Rata-rata akhir
- Perubahan persentase
- Rentang P5-P95
- Peluang naik >5%

---

## 🎮 Cara Menggunakan

### **Step 1: Ubah Parameter**

Sidebar kiri punya 4 slider utama:

1. **Skenario Kurs:**
   - Kondisi Terkini (default)
   - Stabil (2017 character)
   - Melemah Bertahap (2022 character)
   - Krisis (2020 character)
   - Volatil Tinggi (2018 character)

2. **Kurs Awal:** 14k-18k Rp/USD

3. **Durasi:** 30-90 hari

4. **Volatilitas Logistik:** 0.001-0.010 (faktor gangguan supply chain)

**Bonus:** Scroll down sidebar untuk adjust sensitivitas per paket (optional)

### **Step 2: Lihat Single-Run Animation**

Perubahan parameter langsung trigger update:
- Tab 1 otomatis menampilkan single-run baru
- Chart kurs + harga update instantly
- Animasi siap untuk diplay

**Tidak perlu klik tombol apapun untuk single-run!**

### **Step 3: Jalankan Monte Carlo**

```
Sidebar → Klik tombol 🎲 "Jalankan Monte Carlo"
    ↓
Aplikasi run simulasi (bisa 100-1000 runs, tergantung slider)
    ↓
Tab 2 & 3 update dengan ensemble paths
    ↓
Tab 4 update dengan statistik
```

**Status:** Setelah selesai, ada teks "✓ Monte Carlo selesai (500 runs) pada 14:32:15"

### **Step 4: Eksplorasi & Bandingkan**

**Opsi A: Ubah sensitivitas paket**
```
Sidebar → Scroll ke "Sensitivitas Paket"
Ubah slider "Mie Ayam Bakso" dari 0.38 → 0.50
    ↓
Tab 1 instant update (harga Mie bergerak berbeda)
Klik "🎲 Jalankan Monte Carlo" lagi
    ↓
Tab 2 & 3 update (ensemble paths berubah untuk Mie)
Tab 4 statistik berubah
```

**Opsi B: Ubah skenario**
```
Dropdown "Skenario Kurs" → pilih "Krisis"
    ↓
Tab 1 instant update (kurs bergerak more volatile)
Klik "🎲 Jalankan Monte Carlo"
    ↓
Tab 2 & 3 fan chart lebih lebar (lebih uncertain)
Tab 4 statistik P5/P95 lebih jauh
```

**Opsi C: Ubah durasi**
```
Slider "Durasi" → 30 ke 90 hari
    ↓
Tab 1 chart x-axis lebih panjang
Klik "🎲 Jalankan Monte Carlo"
    ↓
Tab 2 & 3 lebih banyak hari, deviation lebih besar
```

---

## 🚀 Cara Menjalankan

### **Terminal (Linux/Mac):**
```bash
cd /home/hendra/Documents/TPS/finalProjek
./run_dash.sh
```

### **Manual (jika script tidak bekerja):**
```bash
cd /home/hendra/Documents/TPS/finalProjek
deactivate 2>/dev/null || true
source venv/bin/activate
python dash_app_v2.py
```

### **Windows:**
Double-click `run_dash.bat` atau terminal:
```cmd
cd C:\path\to\finalProjek
run_dash.bat
```

### **Expected Output:**
```
✓ Virtual environment activated
✓ Python: /home/hendra/Documents/TPS/finalProjek/venv/bin/python
✓ Pip: /home/hendra/Documents/TPS/finalProjek/venv/bin/pip

🚀 Starting Dash App v2 (Improved)...
✨ Features:
  - Single-run animation (kurs + harga)
  - Ensemble paths Monte Carlo (paket makan)
  - Ensemble paths keranjang belanja
  - Statistik real-time

📱 Visit: http://localhost:8050
⏹️  Press Ctrl+C to stop

 * Running on http://127.0.0.1:8050
 * Debug mode: on
```

### **Buka Browser:**
```
http://localhost:8050
```

---

## 🎨 Layout Overview

```
┌────────────────────────────────────────────────────────────┐
│  🍽️ Simulasi Kurs Rupiah & Harga Makan                    │
│  "Eksplorasi bagaimana pelemahan rupiah..."               │
└────────────────────────────────────────────────────────────┘

┌──────────────────┬──────────────────────────────────────────┐
│  SIDEBAR (Left)  │  MAIN CONTENT (Right)                    │
│                  │                                          │
│ ⚙️ Parameter:    │ 📊 Summary Metrics                       │
│  • Scenario      │  ├─ Kenaikan Keranjang +X.X%             │
│  • Kurs Awal     │  ├─ Peluang >5%: X%                      │
│  • Durasi        │  ├─ Paket Paling Terdampak              │
│  • N Runs        │  └─ Skenario: [name]                     │
│  • Logistics σ   │                                          │
│  • Sensitivitas  │ 📋 4 Tabs:                               │
│    (per paket)   │  1. 📈 Single-Run (Animasi)              │
│                  │  2. 📊 MC Paket Makan (Ensemble)         │
│  🎲 Run MC Btn   │  3. 🛒 MC Keranjang (Ensemble)           │
│                  │  4. 📖 Statistik & Info                  │
└──────────────────┴──────────────────────────────────────────┘
```

---

## 💡 Tips & Tricks

### **Tip 1: Pahami Ensemble Paths**
- Setiap thin line = 1 simulasi Monte Carlo
- Jika 100 lines, berarti 100 simulasi berbeda
- Lebar penyebaran = ketidakpastian model

### **Tip 2: P5 vs P50 vs P95**
```
P5  (Hijau):  Optimistic scenario (5% kemungkinan lebih baik)
P50 (Orange): Median (middle ground)
P95 (Merah):  Pessimistic scenario (5% kemungkinan lebih buruk)
```

### **Tip 3: Keranjang Belanja**
- Total biaya mingguan lebih meaningful daripada paket individual
- Quantities per minggu different untuk tiap paket
- Tab 3 paling penting untuk household budgeting

### **Tip 4: Sensitivitas Paket**
```
Mie Ayam (0.38):    High sensitivity (banyak bahan impor: terigu)
Kopi Susu (0.38):   High sensitivity (susu kental + kopi impor)
Sarapan Nasi Uduk (0.20): Low sensitivity (mayoritas lokal)
```

Ubah slider sensitivitas untuk explore "what-if": "Bagaimana jika bahan impor lebih stabil?"

### **Tip 5: Performance**
- Slider 500 runs: update ~1-2 detik
- Slider 1000 runs: update ~3-5 detik
- Animasi: smooth di browser modern

---

## ❌ Troubleshooting

### **Error: ModuleNotFoundError: No module named 'dash'**
```bash
source venv/bin/activate
pip install dash dash-bootstrap-components
```

### **Port 8050 sudah terpakai**
Edit `dash_app_v2.py` baris terakhir:
```python
app.run(debug=True, port=8051)  # Ubah ke port lain
```

### **Browser tidak bisa akses**
Coba: `http://127.0.0.1:8050` (bukan localhost)

### **MC tidak update saat parameter berubah**
Ini **intentional design** - MC hanya run saat tombol diklik.
Jadi kamu bisa:
1. Ubah parameter (instant preview di Tab 1)
2. Puas dengan parameter? Klik tombol "🎲 Jalankan Monte Carlo"

---

## 📊 Interpretasi Output

### **Single-Run (Tab 1)**
```
Kurs: 16,400 → 17,200 (hari 60)
Perubahan: +4.9%

Paket Makan:
├─ Nasi Ayam: 15,000 → 16,200 (+8.0%)
├─ Mie Ayam: 15,000 → 17,100 (+14.0%) ← Paling naik
├─ Kopi Susu: 8,000 → 9,100 (+13.8%)
├─ Nasi Uduk: 8,000 → 8,200 (+2.5%) ← Paling stabil
└─ Sarapan: 8,000 → 8,300 (+4.1%)
```

**Interpretasi:** Kurs naik ~5%, tapi harga makan naik 2-14% (tergantung sensitivitas)

### **Monte Carlo Distribution (Tab 2 & 3)**
```
Ensemble 100 paths + P5/P50/P95:

Mie Ayam:
  P5 (hijau): +8% (best case)
  P50 (orange): +14% (median)
  P95 (merah): +20% (worst case)

Keranjang Belanja:
  P5: +4% (best case mingguan)
  P50: +9% (median)
  P95: +15% (worst case mingguan)
```

**Interpretasi:** Ada 5% chance harga naik cuma 4%, tapi 5% chance naik 15%

---

## 🔄 Workflow yang Recommended

1. **Eksplorasi Sensitivitas:**
   ```
   Ubah satu slider sensitivitas
   → Lihat Tab 1 update (instant preview)
   → Klik MC button
   → Lihat Tab 2 statistik paket berubah
   ```

2. **Bandingkan Skenario:**
   ```
   Skenario A: "Kondisi Terkini"
   → Run MC, catat P5/P50/P95
   
   Skenario B: "Krisis"
   → Run MC lagi, bandingkan interval
   
   Skenario C: "Stabil"
   → Run MC, banding lagi
   ```

3. **Scenario Planning:**
   ```
   Setting: Harga BBM stabil, impor lancar
   → Turunkan logistics_sigma ke 0.003
   → Kurangi sensitivitas paket
   → Run MC & lihat hasil
   ```

---

## 📚 Referensi

- **GBM (Geometric Brownian Motion):** Model untuk kurs
- **Cost Pass-Through:** Model untuk harga paket
- **Monte Carlo:** Simulasi ketidakpastian dengan banyak runs
- **Ensemble Paths:** Visualisasi semua kemungkinan

---

## ✅ Ready!

Aplikasi sudah siap digunakan! Semua fitur yang kamu minta sudah ada:

✅ Keranjang belanja (Tab 3)  
✅ MC run terpisah (tombol 🎲)  
✅ Ensemble paths (grey lines + percentiles)  
✅ Statistik update setiap MC run  
✅ Single-run animation (Tab 1)  

**Selamat mengeksplorasi! 🚀**
