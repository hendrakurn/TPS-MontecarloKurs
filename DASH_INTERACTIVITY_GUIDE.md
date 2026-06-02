# 🎬 Panduan Interaktivitas & Animasi untuk Dash App

## 📋 Struktur Flow Simulasi (Current Understanding)

```
┌─────────────────────────────────────────────────────────────┐
│                    INPUT PARAMETERS                         │
├─────────────────────────────────────────────────────────────┤
│ • Skenario kurs (μ, σ)                                      │
│ • Durasi (30-90 hari)                                       │
│ • Jumlah Monte Carlo runs (100-1000)                        │
│ • Sensitivitas paket makan (6 paket)                        │
│ • Volatilitas logistik                                      │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ↓
        ┌──────────────────────────────┐
        │   SIMULASI MONTE CARLO       │
        │  (Jalankan N kali)           │
        │  ├─ GBM Kurs per hari        │
        │  ├─ Cost pass-through        │
        │  └─ Harga paket makan        │
        └──────────────────┬───────────┘
                           │
                           ↓
        ┌──────────────────────────────┐
        │    DISTRIBUSI HASIL          │
        │  (N jalur berbeda)           │
        │  ├─ Min, P10, Mean, P90, Max │
        │  └─ Probabilitas             │
        └──────────────────┬───────────┘
                           │
                           ↓
          ┌────────────────────────────┐
          │   VISUALISASI (CHARTS)     │
          │  ├─ Kurs path              │
          │  ├─ Price path             │
          │  ├─ Fan chart              │
          │  └─ Histogram              │
          └────────────────────────────┘
```

---

## 🔄 **APA YANG BISA DIINTERAKTIFKAN?**

### **Kategori 1: Input Parameters (Real-time Change)**

**User action:** Geser slider / pilih dropdown  
**Effect:** Chart dan hasil update INSTANTLY  
**Tools:** Dash Callbacks + `dcc.Slider`, `dcc.Dropdown`

#### Contoh Konkret:

```
┌─ SLIDER: Sensitivitas "Mie Ayam Bakso"
│  Initial: 0.38 (terigu banyak impor)
│  User geser ke: 0.50 (lebih sensitif)
│  
│  INSTANT EFFECT:
│  ├─ Chart harga Mie naik lebih curam
│  ├─ Histogram Mie bergeser ke kanan
│  └─ Metric "Kenaikan Mie Ayam" berubah dari +10% → +15%
│
└─ Ini BUKAN animasi, tapi "responsif real-time"
```

---

### **Kategori 2: Simulation Animation (Time-Step)**

**User action:** Klik "Play Simulation" button  
**Effect:** Visualisasi bergerak step-by-step  
**Tools:** Dash `dcc.Interval` atau manual callback

#### Contoh 1: Day-by-Day Animation

```
Hari 0:  Kurs = 15,500   Mie Ayam = 15,000
           │                │
Hari 1:    │ → 15,680      │ → 15,120  (lag effect)
           │                │
Hari 2:    │ → 15,900      │ → 15,350  (kurs naik, harga mulai naik)
           │                │
Hari 5:    │ → 16,400      │ → 15,800  (sudah keliatan effect)
           │                │
Hari 60:   └─ 17,200       └─ 17,300   (final)

ANIMASI: Garis bergerak dari kiri ke kanan, harga naik perlahan.
User BISA PAUSE/RESUME untuk diskusi detail.
```

#### Contoh 2: Monte Carlo Distribution Growing

```
Run 1:   Kurs path → Harga final = +8%   [1 dot di histogram]
Run 2:   Kurs path → Harga final = +12%  [2 dots di histogram]
Run 3:   Kurs path → Harga final = +7%   [3 dots di histogram]
...
Run 500: [Histogram penuh dengan 500 dots]

ANIMASI: Histogram bertambah bar-by-bar saat run simulasi berjalan.
Mirip progress animation tapi educational.
```

---

## 🎨 **APA YANG BISA DIANIMASIKAN?**

### **Animasi Type 1: Sequential Animation (Hari per hari)**

**Durasi:** 3-5 detik total (atau user adjust)  
**Efek:** Educational, lihat bagaimana perubahan terjadi

```
Timeline Animation:
┌─ Kurs Chart ────────────────────────────────────┐
│  │
│  ├─ Day 1:  Garis bergerak ke (1, 15680)
│  ├─ Day 2:  Garis bergerak ke (2, 15900)
│  ├─ Day 3:  Garis bergerak ke (3, 16100)
│  └─ ...
│  └─ Day 60: Garis final ke (60, 17200)
└──────────────────────────────────────────────────┘

SEIRING bergeraknya kurs:
┌─ Harga Paket Chart ──────────────────────────────┐
│  ├─ Mie Ayam:     15000 → 15120 → 15350 → ... → 17300 ✓
│  ├─ Kopi Susu:    8000  → 8050  → 8200  → ... → 9100  ✓
│  ├─ Nasi Uduk:    8000  → 8001  → 8010  → ... → 8400  ✓
│  └─ (3 tertinggi sensitivitas disorot)
└──────────────────────────────────────────────────┘
```

**Benefit untuk Mahasiswa:**
- Lihat **cause & effect** real-time (kurs naik → harga naik delay)
- Paham **lag effect** (kenapa harga tidak langsung naik)
- Paham **sensitivitas berbeda** (Mie naik cepat, Nasi Uduk lambat)

---

### **Animasi Type 2: Distribution Animation (MC Spread)**

**Durasi:** 5-10 detik (banyak runs)  
**Efek:** Lihat ketidakpastian terbentuk

```
Start:
┌─ Histogram ─────────────────────────────┐
│  │                                       │
│  │ (Kosong)                              │
│  │_____________________________________│
│  -5%  0%  +5%  +10%  +15%  +20%
└─────────────────────────────────────────┘

Run 1 selesai:
┌─ Histogram ─────────────────────────────┐
│  │                                       │
│  │  █                                    │ (+8%)
│  │_____________________________________│
│  -5%  0%  +5%  +10%  +15%  +20%
└─────────────────────────────────────────┘

Run 2 selesai:
┌─ Histogram ─────────────────────────────┐
│  │                                       │
│  │  █  █                                 │ (+8%, +12%)
│  │_____________________________________│
│  -5%  0%  +5%  +10%  +15%  +20%
└─────────────────────────────────────────┘

...

Run 500 selesai:
┌─ Histogram ─────────────────────────────┐
│  │                                       │
│  │    ███████ ████  ████  ██ █           │ (Bell curve!)
│  │_____________________________________│
│  -5%  0%  +5%  +10%  +15%  +20%
└─────────────────────────────────────────┘

Display: "Running simulation 1/500..." "Running simulation 234/500..."
```

**Benefit untuk Mahasiswa:**
- Paham **Monte Carlo** (bukan hanya teori)
- Lihat **distribusi terbentuk** dari banyak run random
- Intuisi: **kenapa kita butuh banyak run?** (supaya bisa lihat rentang kemungkinan)

---

### **Animasi Type 3: Comparison Fade-In/Transition**

**Durasi:** 0.5-1 detik  
**Efek:** Smooth transition saat parameter berubah

```
User geser slider sensitivitas Mie Ayam dari 0.38 → 0.50:

Sebelum:                    Sesudah:
┌─ Histogram ──┐           ┌─ Histogram ──┐
│  ███  █       │   Fade   │    ████ ██    │ (bergeser ke kanan!)
│_____________│  Smooth   │_____________│
└──────────────┘           └──────────────┘

Chart harga Mie juga smooth-transition naik lebih tinggi.
```

**Benefit:** Tidak jarring/jump, terlihat "profesional"

---

### **Animasi Type 4: Flow/Sankey Visualization**

**Durasi:** Loop animation  
**Efek:** Edukasional, tunjukkan flow dari Kurs → Harga

```
                    HARI T
    
┌─────────────────────────────────────────┐
│  Kurs: Rp 15,680                        │
│        (↑ 1.16% dari awal)              │
│          │                              │
│          │ (GBM: random walk)          │
│          ▼                              │
│                                         │
│  Supply Chain Costs:                    │
│  ├─ Bahan baku (terigu, pakan ayam)    │
│  ├─ Transportasi (BBM)                 │
│  └─ Import duties                      │
│          │                              │
│          ▼ (25% adjustment speed)      │
│                                         │
│  Harga Mie Ayam: Rp 15,120             │
│                (↑ 0.8% dari awal)      │
│  ✓ Naik, tapi lebih lambat dari kurs!  │
└─────────────────────────────────────────┘
```

Arrows animasi mengalir dengan smooth atau pulse effect.

---

## 🎯 **Rekomendasi Fitur Interaktivitas untuk DASH**

### **Tier 1: MUST HAVE (Foundational)**

- ✅ **Real-time Parameter Update** (Callbacks)
  - Slider sensitivitas per paket
  - Update chart instantly
  - Metric numbers change live
  
- ✅ **Play/Pause Button**
  - Jalankan simulasi day-by-day
  - User bisa pause untuk lihat detail
  - Kurs & harga bergerak together

### **Tier 2: NICE TO HAVE (Enhancement)**

- ✅ **Speed Control Slider**
  - Seberapa cepat animasi (1x, 2x, 5x kecepatan)
  - Untuk presentasi/video
  
- ✅ **Monte Carlo Progress Animation**
  - Show "Running run X/500"
  - Histogram tumbuh real-time
  
- ✅ **Smooth Transitions**
  - Fade/transition saat parameter berubah
  - Tidak langsung jump

### **Tier 3: NICE TO HAVE (Advanced)**

- ✅ **Sankey/Flow Diagram**
  - Visualisasi: Kurs → Cost → Price
  - Animated arrows
  
- ✅ **Multi-Run Comparison**
  - Play 3 runs simultan
  - Lihat "best case", "median", "worst case"
  - Bandingkan skenario side-by-side

---

## 📐 **Technical Implementation Roadmap (Dash)**

```
Phase 1: Setup & Callbacks (1-2 hari)
├─ Create Dash app structure
├─ Implement basic callbacks (parameter → chart update)
└─ Test responsiveness

Phase 2: Animation Layer (2-3 hari)
├─ Add Interval component untuk time-step animation
├─ Implement Play/Pause button
└─ Smooth transitions dengan Plotly animation

Phase 3: Polish & Interactivity (1-2 hari)
├─ Add speed control
├─ Progress animation untuk MC runs
└─ UI/UX improvements

Phase 4: Advanced Features (optional)
├─ Sankey diagram
├─ Multi-run comparison
└─ Export results
```

---

## 🎓 **Dari Perspektif Pembelajaran Mahasiswa**

| Fitur | Apa yang Dipelajari |
|-------|-------------------|
| **Real-time parameter update** | Sensitivitas output terhadap input |
| **Day-by-day animation** | Lag effect, propagasi kurs → harga |
| **MC progress animation** | Kenapa butuh banyak run, ketidakpastian |
| **Distribution animation** | Central limit theorem, bell curve terbentuk |
| **Speed control** | Fleksibilitas presentasi, student-paced learning |
| **Flow diagram** | Understand causal chain: Kurs → Supply → Harga |

---

## 💡 **Rekomendasi: START SIMPLE**

Saran saya untuk MVP (Minimum Viable Product):

1. **Buat Dash app struktur dasar**
2. **Implementasi callbacks:**
   - Slider sensitivitas → chart update (Tier 1)
   - Parameter run → re-run simulasi
3. **Tambah 1 animasi:**
   - Day-by-day timeline animation (Play/Pause button)
4. **Test dengan user (mahasiswa)**
5. **Iterasi berdasarkan feedback**

Ini cukup untuk fulfill requirement "interaktif + animasi" tanpa overcomplicating!

---

## 🚀 **Next Step**

Mau saya mulai buatkan Dash app dengan:
- [ ] Struktur basic (layout, sidebar)
- [ ] Callbacks untuk parameter update
- [ ] Plotly animation frame (day-by-day)
- [ ] Play/Pause button

?
