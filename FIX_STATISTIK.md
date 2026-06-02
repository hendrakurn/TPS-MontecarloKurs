# 🔧 Fix: Statistik & Info Update (v2.1)

## 🐛 **Masalah (v2.0)**

Statistik di Tab 4 tidak update ketika user ubah parameter seperti:
- Skenario (dropdown)
- Durasi simulasi (slider)
- Jumlah MC runs (slider)

**Penyebab:** Callback MC hanya trigger saat tombol diklik, tidak saat parameter berubah.

---

## ✅ **Solusi (v2.1)**

### **Auto-Trigger untuk Parameter Major**

MC sekarang **otomatis run** ketika user ubah:
- 🔴 **Skenario Kurs** (scenario-dropdown)
- 🔴 **Durasi Simulasi** (days-slider)
- 🔴 **Jumlah MC Runs** (n-runs-slider)

### **Manual Trigger untuk Tuning**

Tombol 🎲 **masih diperlukan** jika user ubah:
- 🟡 Kurs Awal (initial-rate-slider)
- 🟡 Volatilitas Logistik (logistics-sigma-slider)
- 🟡 Sensitivitas per Paket (sensitivity sliders)

---

## 🎮 **Workflow Baru**

### **Scenario: Ubah Skenario**
```
1. Dropdown "Skenario Kurs" → pilih "Krisis"
2. ✓ Tab 1 instant update (single-run)
3. ✓ Tab 2, 3, 4 AUTO-UPDATE dengan skenario baru (tidak perlu klik tombol)
   → Lihat grafik ensemble paths berubah
   → Lihat statistik berubah
```

### **Scenario: Ubah Durasi**
```
1. Slider "Durasi" → ubah dari 60 ke 90 hari
2. ✓ Tab 1 instant update (chart x-axis lebih panjang)
3. ✓ Tab 2, 3, 4 AUTO-UPDATE (ensemble untuk 90 hari)
```

### **Scenario: Ubah N Runs**
```
1. Slider "N Runs" → ubah dari 500 ke 1000
2. ✓ Tab 1 tidak berubah (single-run tetap 1)
3. ✓ Tab 2, 3, 4 AUTO-UPDATE (ensemble lebih smooth karena 1000 runs)
```

### **Scenario: Fine-tuning Sensitivitas**
```
1. Scroll sidebar → Sensitivitas Paket
2. Ubah slider "Mie Ayam Bakso" dari 0.38 → 0.50
3. ✓ Tab 1 instant update (harga Mie bergerak berbeda)
4. ⚠️ Tab 2, 3, 4 TIDAK auto-update (sensitivitas adalah tuning)
5. Klik tombol 🎲 "Jalankan Monte Carlo" untuk update statistik
6. ✓ Tab 2, 3, 4 update dengan sensitivitas baru
```

---

## 📊 **Efek di UI**

### **Status Message**
```
Sebelum MC selesai:
"Menjalankan simulasi..." (loading)

Setelah MC selesai:
"✓ Monte Carlo selesai (500 runs) pada 14:32:15"
```

### **Performance**
- Auto-trigger untuk parameter major
- ~1-2 detik untuk n_runs=500
- ~3-5 detik untuk n_runs=1000
- Browser mungkin freeze sebentar saat MC berjalan

---

## 🔍 **Testing Checklist**

```
[ ] Ubah Skenario → Tab 2 auto-update
[ ] Ubah Durasi → Tab 2 auto-update  
[ ] Ubah N Runs → Tab 2 auto-update
[ ] Ubah Sensitivity → Tab 2 TIDAK auto-update (expected)
    [ ] Klik tombol MC → Tab 2 UPDATE (expected)
[ ] Ubah Initial Rate → Tab 2 TIDAK auto-update (expected)
[ ] Ubah Logistics Sigma → Tab 2 TIDAK auto-update (expected)
[ ] Statistik numbers sesuai dengan parameter (not all 0% like before)
```

---

## 💡 **Catatan**

### **Mengapa tidak semua parameter trigger MC?**

**Parameter Major** (Auto-trigger):
- Skenario, Durasi, N Runs
- Significantly change result distribution
- Good untuk quick exploration

**Parameter Tuning** (Manual trigger):
- Initial Rate, Logistics Sigma, Sensitivitas
- Fine-tuning tanpa regenerate penuh
- User control kapan compute

Trade-off antara responsiveness dan performance.

---

## 🚀 **Cara Menggunakan (Updated)**

```bash
cd /home/hendra/Documents/TPS/finalProjek && ./run_dash.sh
```

Browser → **http://localhost:8050**

**Sekarang statistik seharusnya update otomatis!** ✨

---

## ❓ **FAQ**

**Q: Statistik masih tidak update?**  
A: Pastikan:
1. Kamu ubah salah satu dari: Skenario, Durasi, atau N Runs
2. Tunggu loading selesai (status message)
3. Klik Tab 4 untuk refresh (browser cache)

**Q: Terlalu sering auto-update, application lambat!**  
A: Ini trade-off. Jika perlu, kita bisa:
- Extend auto-trigger hanya untuk Scenario saja (tidak Days/N_Runs)
- Atau kurangi default N_Runs dari 500 ke 250

**Q: Sensitivitas ubah tapi statistik tidak update?**  
A: NORMAL! Klik tombol 🎲 untuk update.

**Q: Numbers masih sangat kecil (+0.4%, +0.5%)?**  
A: Ini dependent dari:
- Scenario (kurs volatility)
- Sensitivity values
- Random seed
- Jika masih aneh, cek sensitivity sliders value-nya (mungkin default)

---

## ✅ **DONE!**

Statistik sekarang should update otomatis untuk parameter major changes!
