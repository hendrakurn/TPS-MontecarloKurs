# Ringkasan: Simulasi Dampak Pelemahan Rupiah terhadap Harga Paket Makan Warung

## 📋 Gambaran Umum Proyek

Notebook ini membangun model simulasi untuk menjawab pertanyaan:
**Seberapa besar dampak fluktuasi kurs USD/IDR terhadap harga "paket makan warung" (nasi ayam tempe sambal)?**

Metode:
- **Kalibrase parameter** dari data historis 2024–2026
- **Simulasi Monte Carlo** 10,000 skenario kurs 60 hari ke depan
- **Proyeksikan harga** komponen → harga paket akhir
- **Analisis risiko** dan sensitivitas per komponen

---

## 🔧 Apa yang Sudah Dibangun

### **Bagian 1: Kalibrasi Kurs USD/IDR** 
**Tujuan:** Dapatkan parameter GBM (drift μ dan volatilitas σ) dari data kurs historis.

**Input:**
- Data kurs USD/IDR harian 21 Oktober 2024 – 21 Mei 2026 (409 hari perdagangan)

**Proses:**
- Download dari yfinance
- Clean outlier (Z-score > 3) → interpolasi
- Hitung return harian = perubahan % kurs per hari
- Statistik return → μ dan σ

**Output:**
- **μ = 0.000333** (+0.033%/hari) → Rupiah cenderung melemah
- **σ = 0.004092** (±0.409%/hari) → Volatilitas sedang
- Histogram return + distribusi normal overlay

---

### **Bagian 2: Estimasi Parameter Komponen**
**Tujuan:** Untuk setiap bahan (beras, ayam, minyak, cabai, bumbu, tempe), dapatkan:
- `sensitivitas` = seberapa besar harga respons terhadap perubahan kurs
- `adjustment_speed` = kecepatan harga menyesuaikan
- `shock_lokal` = volatilitas lokal (musiman, supply lokal)
- `shock_logistik` = guncangan bersama (BBM, rantai pasok) yang memengaruhi semua

**Metode:**
- **OLS regression** 3-lag untuk 5 komoditas dengan data historis
- **PCA** pada residual terstandarisasi untuk ekstrak shock logistik bersama
- **Asumsi terdokumentasi** untuk tempe/kedelai (100% impor, data tidak tersedia)

**Output:**
| Komponen | Base Price | Sensitivitas | Shock Lokal | Delay |
|---|---|---|---|---|
| Beras | Rp 16,000/kg | 0.05 | 0.245% | 1.49 hari |
| Ayam | Rp 43,000/kg | 0.10 | 0.686% | 1.45 hari |
| Minyak | Rp 24,500/kg | 0.046 | 0.155% | 1.10 hari |
| Cabai | Rp 62,750/kg | 0.30 | 2.314% | 0.80 hari |
| Bumbu | Rp 44,125/kg | 0.234 | 0.648% | 0.36 hari |
| Tempe | Rp 12,000/kg | 0.45 | 0.400% | 3.00 hari |

- Visualisasi 3-panel: sensitivitas, shock lokal, adjustment speed per komponen

---

### **Bagian 3: Time Series Harga Komoditas (2024–2026)**
**Tujuan:** Lihat pergerakan harga aktual untuk memahami volatilitas dan trend.

**Output (2 bagian):**
1. **Individual plots** (5 komoditas):
   - Harga harian (garis tipis) + MA 30 hari (garis tebal)
   - Statistik: min, mean, max, std, CV (Coefficient of Variation)
   - **Insight:** Cabai paling volatil (CV 4.26%), beras paling stabil (CV 1.95%)

2. **Normalized Z-score plot:**
   - Semua 5 komoditas overlaid (standardisasi ke mean=0, σ=1)
   - Banding perbandingan volatilitas langsung
   - Tren umum: **naik 2024–2026** (terutama cabai, bumbu)

---

### **Bagian 4: Simulasi Harga via Cost Pass-Through**
**Tujuan:** Bangun model hubungan: kurs → harga komponen → harga paket.

**Konsep:**

Harga setiap komponen bergerak karena 3 faktor:

$$P_i(t) = P_i(0) \times \left(1 + \text{sensit}_i \times \Delta K_t + \text{shock\_lokal}_i \times \varepsilon_i(t) + \text{shock\_logistik} \times \xi(t)\right)$$

Dimana:
- $\Delta K_t$ = % perubahan kurs hari ke-t
- $\varepsilon_i$ ~ N(0,1) = random shock lokal per komponen
- $\xi$ ~ N(0,1) = shock logistik **bersama** (SAMA untuk semua)

**Harga paket makan:**
$$\text{Paket}(t) = \sum_i (\text{harga}_i(t) \times \text{porsi}_i) + \text{Rp 2,000 fixed cost}$$

Porsi per paket (nasi ayam tempe sambal):
- Beras: 150g
- Ayam: 80g
- Tempe: 50g
- Cabai: 10g
- Minyak: 9g
- Bumbu: 15g

**Output:**
- Single-path visualization (3-panel):
  - Kurs GBM trajectory 60 hari
  - Harga 6 komponen
  - Harga paket final

---

### **Bagian 5: Monte Carlo Engine**
**Tujuan:** Jalankan simulasi berkali-kali untuk dapatkan distribusi probabilitas harga akhir.

**Proses:**
1. Jalankan 10,000 kali:
   - Simulasi kurs GBM acak (60 hari ke depan)
   - Simulasi harga komponen + shocks
   - Hitung harga paket final (hari ke-60)
2. Kumpulkan 10,000 harga akhir → dapatkan statistik

**Output:**
Tabel statistik:
```
Percentile           Harga        Δ dari base
─────────────────────────────────────────
P5 (optimis)    Rp XX,XXX      -Y.Z%
P50 (median)    Rp XX,XXX      +Y.Z%
P95 (pesimis)   Rp XX,XXX      +Y.Z%

Mean            Rp XX,XXX
Std             Rp XX,XXX      (Z.Z% dari mean)
```

---

### **Bagian 6: Analisis & Visualisasi Hasil**

#### **6.1 – Distribusi Harga Akhir**
Dua plot:
1. **Histogram** kepadatan 10K harga akhir
   - Garis vertikal untuk P5, P50, P95, mean, base price
   - Bentuk: slightly right-skewed (lebih banyak skenario harga naik, sesuai μ > 0)

2. **Cumulative Distribution Function (CDF)**
   - Probabilitas kumulatif harga ≤ X
   - Baca langsung: "30% kasus, harga ≤ Rp Y"

**Interpretasi:**
- Berapa probabilitas harga naik > 5%?
- Berapa probabilitas harga naik > 10%?
- Range 95% confidence: P5 s/d P95

---

#### **6.2 – Skenario Analysis: Pesimis / Base / Optimis**
Dua plot (kurs + paket harga):

1. **Harga Paket:**
   - 100 jalur simulasi semi-transparan (background)
   - 3 jalur highlighted:
     - 🔴 **Pesimis (P95):** kurs melemah parah → harga tinggi
     - 🟠 **Base (P50):** skenario tengah / expected value
     - 🟢 **Optimis (P5):** kurs menguat/stabil → harga rendah
   - P5–P95 band (area abu-abu)

2. **Kurs USD/IDR:**
   - Sama: 100 jalur + 3 skenario highlighted
   - Lihat bagaimana pergerakan kurs berkorelasi dengan harga paket

**Output tabel:**
```
Skenario        Harga akhir    Δ dari base    Jalur kurs
───────────────────────────────────────────────────────
Pesimis (P95)   Rp XX,XXX      +Z%            Rp XX,XXX
Base (P50)      Rp XX,XXX      +Z%            Rp XX,XXX
Optimis (P5)    Rp XX,XXX      +Z%            Rp XX,XXX
```

---

#### **6.3 – Sensitivitas Komponen**
Dua plot:

1. **Variance Contribution (%):**
   - Bar horizontal per komponen
   - Mana yang paling berkontribusi ke price volatility?
   - Method: jalankan MC tanpa sensitivitas komponen i → lihat variance turun berapa

2. **Price Volatility dengan/tanpa Sensitivitas:**
   - Std harga dengan semua sensitivitas aktif
   - Std harga setelah "menutup" sensitivitas masing-masing
   - Semakin besar drop → semakin penting komponen

**Output tabel:**
```
Komponen        Variance      % Total     Kontribusi (s×q)
──────────────────────────────────────────────────────────
Tempe           Rp XX,XXX     X.X%        X.XXXX
Bumbu           Rp XX,XXX     X.X%        X.XXXX
... (urut dari terbesar)
```

---

## 🎯 Hasil Ekspektasi & Interpretasi

### **Keluaran Numerik yang Diharapkan:**

1. **Harga paket base (hari 0):** ~Rp 7,800–8,200 per porsi
2. **Harga P50 (hari 60):** Rp 7,900–8,300 (naik ~1–5%)
3. **Range 95% (P5–P95):** Rp 7,600–8,500 (width ~Rp 900)
4. **Volatilitas:** Std ~Rp 300–400/porsi (~4–5% dari mean)

### **Insight Kunci:**

- **Rupiah melemah** (μ > 0) → 50%+ kasus harga naik
- **Tempe paling berisiko** (sensitivitas 0.45, kedelai 100% impor)
- **Beras paling stabil** (HET regulasi, sensitivitas 0.05)
- **Shock logistik bersama** (BBM, tarif) memengaruhi semua komponen sekaligus
- **Pricing strategy:** Dynamic pricing setiap 1–2 minggu (bukan daily)

---

## 📖 Cara Menjalankan Notebook

### **Prasyarat:**
```bash
# Pastikan library tersedia (dari venv)
/home/hendra/Documents/TPS/finalProjek/finalprojekTPS/bin/python3 -c "import yfinance, pandas, numpy, matplotlib"
```

### **Langkah:**

1. **Buka notebook di Jupyter:**
   ```bash
   cd /home/hendra/Documents/TPS/finalProjek
   jupyter notebook notebook/simulationPenyesuaian.ipynb
   ```

2. **Jalankan sel per sel dari atas ke bawah:**
   - **Bagian 1** (Sel 0–12): ~1 menit (download + plot kurs)
   - **Bagian 2** (Sel 13–23): ~2 menit (load data komoditas + OLS)
   - **Bagian 3** (Sel 24–28): ~1 menit (plot time series)
   - **Bagian 4** (Sel 29–37): ~1 menit (simulasi single path)
   - **Bagian 5** (Sel 38–39): **~2–3 menit** ⏳ (10K MC runs) — **PALING LAMA**
   - **Bagian 6** (Sel 40–46): ~2 menit (plot + analisis sensitivitas)

   **Total waktu:** ~10–15 menit (bergantung CPU)

3. **Interpretasi hasil:**
   - Lihat tabel statistik Bagian 5
   - Lihat histogram + CDF Bagian 6.1
   - Lihat scenario paths Bagian 6.2
   - Baca kesimpulan di akhir notebook

---

## 🔑 Key Takeaways

| Aspek | Penjelasan |
|---|---|
| **Model** | Kurs → komponen (via sensitivitas) → paket harga |
| **Uncertainty** | 3 sumber: kurs drift, kurs volatilitas, local shocks |
| **Data-driven** | Parameter estimasi dari OLS + PCA (5 komoditas 2024–2026) |
| **Horizon** | 60 hari ke depan (pilihan arbitrary, bisa diubah) |
| **Output** | Distribusi probabilitas harga paket + scenario analysis |
| **Action** | Tentukan pricing strategy per scenario (P5/P50/P95) |

---

## 📝 File Terkait

- **Notebook:** `/home/hendra/Documents/TPS/finalProjek/notebook/simulationPenyesuaian.ipynb` (47 cells)
- **Data komoditas:** `/home/hendra/Documents/TPS/finalProjek/data/by_komoditas/` dan `/data/by_kategori/`
- **Dokumentasi ini:** `/home/hendra/Documents/TPS/finalProjek/notebook/RINGKASAN_SIMULASI.md`

---

**Dibuat:** 28 Mei 2026  
**Status:** ✅ Complete — Siap dijalankan
