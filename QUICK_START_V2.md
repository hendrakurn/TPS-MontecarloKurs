# ⚡ Quick Start - Dash App v2

## 🚀 Cara Run (30 detik)

**Linux/Mac:**
```bash
cd /home/hendra/Documents/TPS/finalProjek && ./run_dash.sh
```

**Windows:**
Double-click `run_dash.bat`

**Manual:**
```bash
cd /home/hendra/Documents/TPS/finalProjek
source venv/bin/activate
python dash_app_v2.py
```

Buka browser → **http://localhost:8050** ✨

---

## 📋 Fitur v2 (Improvement dari v1)

### **1. Keranjang Belanja (NEW! 🛒)**
- Tab 3: Ensemble paths untuk **total biaya mingguan**
- Agregasi semua 6 paket dengan quantities
- Lebih meaningful untuk budgeting

### **2. MC Run Terpisah (NEW! 🎲)**
- Button "🎲 Jalankan Monte Carlo" di sidebar
- MC hanya run saat kamu klik, bukan auto-run
- Status: "✓ Monte Carlo selesai (500 runs) pada 14:32:15"

### **3. Ensemble Paths Visualization (NEW! 📊)**
- Banyak thin grey lines = 100+ simulasi berbeda
- 3 percentile lines di atas (P5=hijau, P50=orange, P95=merah)
- Sama seperti gambar yang kamu tunjukkan!
- Format: `[Thin lines] + [Percentile overlay]`

### **4. Statistik Update (FIXED! ✓)**
- Tab 4 sekarang update saat MC dijalankan
- Tabel Paket Makan + Tabel Keranjang Belanja
- Kolom: Harga Awal, Rata-rata Akhir, P5, P95, P(>5%)

---

## 🎮 Workflow Cepat

```
1. Ubah parameter slider (instant preview di Tab 1)
2. Scroll sidebar → klik tombol 🎲 "Jalankan Monte Carlo"
3. Lihat Tab 2 (Paket Makan) + Tab 3 (Keranjang) update
4. Lihat Tab 4 (Statistik) dengan tabel detail
```

**PENTING:** MC hanya run saat klik tombol, bukan auto!

---

## 📊 Tab Layout

| Tab | Konten |
|-----|--------|
| **Tab 1** | Single-run animation (kurs + harga, play/pause) |
| **Tab 2** | Ensemble paths untuk 6 paket makan |
| **Tab 3** | Ensemble paths untuk keranjang belanja |
| **Tab 4** | Statistik detail (tabel) |

---

## 🔴 Common Issues

### "ModuleNotFoundError: No module named 'dash'"
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### "Address already in use :8050"
Edit dash_app_v2.py baris terakhir:
```python
app.run(debug=True, port=8051)
```

### "MC charts tidak update"
**INI NORMAL!** MC hanya update saat klik tombol 🎲. Untuk update:
```
Klik 🎲 "Jalankan Monte Carlo" di sidebar
```

---

## 💡 Tips

1. **Single-run animation:** Instant update saat ubah parameter (tidak perlu klik tombol)
2. **MC ensemble:** Klik tombol 🎲 untuk jalankan simulasi baru
3. **P5/P50/P95:** Interpretasi rentang kemungkinan (P5=best case, P95=worst case)
4. **Keranjang Belanja:** Paling penting untuk household budgeting real-world

---

## ✅ File Structure

```
/home/hendra/Documents/TPS/finalProjek/
├── dash_app_v2.py              ← Main app (RUN INI!)
├── run_dash.sh                 ← Run script (Linux/Mac)
├── run_dash.bat                ← Run script (Windows)
├── RUN_DASH_APP_V2.md          ← Full documentation
├── QUICK_START_V2.md           ← This file
├── simulation/                 ← Existing modules
├── config/                     ← Existing configs
└── venv/                       ← Virtual environment
```

---

**READY? Run now!** 🚀
```bash
cd /home/hendra/Documents/TPS/finalProjek && ./run_dash.sh
```

Visit: **http://localhost:8050**
