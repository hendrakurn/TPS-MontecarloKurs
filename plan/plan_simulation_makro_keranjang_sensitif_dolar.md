# Plan Tambahan Notebook

## Keranjang Barang Sensitif Dolar + Kebutuhan Pokok

## 1. Summary

Tambahkan notebook baru/terpisah untuk analisis makro:

```text
notebook/simulationMakro.ipynb
```

Notebook mikro tetap dipakai untuk analisis paket makan:

```text
notebook/simulationMikro.ipynb
```

Tujuan pemisahan:

- `simulationMikro.ipynb` fokus pada mekanisme mikro: paket nasi ayam tempe sambal.
- `simulationMakro.ipynb` fokus pada dampak lebih luas: total belanja bulanan rumah tangga.
- Notebook lebih mudah dibaca karena analisis mikro dan makro tidak tercampur.

Paket makan tetap dipakai sebagai bukti bahwa barang lokal relatif tidak terlalu sensitif terhadap kurs. Setelah itu, analisis diperluas dengan **Keranjang Barang Sensitif Dolar bulanan** untuk menunjukkan dampak yang lebih jelas ke masyarakat umum.

Keranjang baru berisi dua kelompok:

- Kebutuhan pokok data-driven dari `data/by_komoditas` dan `data/by_kategori`.
- Barang sensitif dolar assumption-backed dengan harga awal dari sumber retail/referensi, sensitivitas lebih tinggi, dan kuantitas bulanan realistis.

## 2. Narasi Utama

Narasi yang harus dijaga:

```text
Paket makan lokal dampaknya relatif kecil, tetapi ketika kebutuhan rumah tangga diperluas ke barang sensitif dolar, dampak fluktuasi kurs menjadi lebih terlihat pada total belanja bulanan.
```

Kalimat insight utama:

```text
Paket makan lokal relatif tahan karena komponennya banyak berasal dari pasar domestik. Namun, ketika keranjang diperluas ke obat, susu formula, elektronik kecil, sparepart motor, dan produk bermerek, pengaruh kurs menjadi lebih terlihat pada total belanja bulanan.
```

## 3. Struktur Notebook

Notebook makro disarankan memiliki struktur berikut:

```text
Bagian 1 - Load kurs dan parameter kurs
Bagian 2 - Load data kebutuhan pokok dari folder data
Bagian 3 - Estimasi parameter data-driven
Bagian 4 - Definisi barang sensitif dolar assumption-backed
Bagian 5 - Definisi keranjang belanja bulanan
Bagian 6 - Simulasi harga item dan total belanja
Bagian 7 - Monte Carlo keranjang bulanan
Bagian 8 - Visualisasi dan interpretasi
Bagian 9 - Perbandingan dengan insight mikro
```

## 4. Item Keranjang Bulanan

### 4.1 Kebutuhan Pokok Data-Driven

Gunakan kebutuhan pokok dari data yang sudah ada:

| Item | Sumber | Status |
|---|---|---|
| Beras | `data/by_komoditas/beras_kualitas_medium_i.csv` | data-driven |
| Daging ayam | `data/by_komoditas/daging_ayam_ras_segar.csv` atau `data/by_kategori/daging_ayam.csv` | data-driven |
| Telur ayam | `data/by_komoditas/telur_ayam_ras_segar.csv` | data-driven |
| Minyak goreng | `data/by_komoditas/minyak_goreng_kemasan_bermerk_1.csv` | data-driven |
| Gula pasir | `data/by_komoditas/gula_pasir_lokal.csv` | data-driven |
| Cabai merah | `data/by_kategori/cabai_merah.csv` | data-driven |

### 4.2 Barang Sensitif Dolar Assumption-Backed

Tambahkan barang sensitif dolar:

| Item | Baseline | Status |
|---|---:|---|
| Obat umum | Rp25.000/unit | assumption-backed |
| Susu formula / produk olahan impor | Rp95.000/kaleng 400g | assumption-backed |
| Charger / kabel data | Rp35.000/unit | assumption-backed |
| Sparepart motor ringan, misalnya busi | Rp25.000/unit | assumption-backed |
| Produk kebersihan bermerek, misalnya deterjen | Rp18.000/bungkus | assumption-backed |
| Lampu LED 9W | Rp13.700/unit | assumption-backed |

## 5. Kuantitas Bulanan Default

Gunakan kuantitas bulanan default:

| Item | Kuantitas Bulanan |
|---|---:|
| Beras | 20 kg/bulan |
| Ayam | 4 kg/bulan |
| Telur | 4 kg/bulan |
| Minyak goreng | 4 liter/bulan |
| Gula | 2 kg/bulan |
| Cabai merah | 1 kg/bulan |
| Obat umum | 2 unit/bulan |
| Susu formula / produk olahan impor | 1 unit/bulan |
| Charger / kabel data | 0.25 unit/bulan |
| Sparepart motor ringan | 0.25 unit/bulan |
| Deterjen bermerek | 2 bungkus/bulan |
| Lampu LED | 0.25 unit/bulan |

Catatan:

```text
Kuantitas pecahan berarti pembelian tidak terjadi setiap bulan, tetapi dirata-ratakan sebagai biaya bulanan.
```

Contoh:

- `0.25 charger/bulan` berarti rata-rata 1 charger setiap 4 bulan.
- `0.25 lampu LED/bulan` berarti rata-rata 1 lampu setiap 4 bulan.

## 6. Parameter Model

### 6.1 Item Data-Driven

Untuk item data-driven:

- pakai hasil estimasi `sensitivitas`, `delay`, dan `sigma_lokal` dari data historis seperti yang sudah dilakukan pada komponen paket makan.
- jika item belum pernah dihitung OLS di notebook mikro, jalankan fungsi estimasi yang sama di notebook makro.

Parameter yang harus ada untuk tiap item:

```text
base_price
sensitivity
adjustment_speed
sigma_lokal
quantity_per_month
category
parameter_source
```

### 6.2 Item Assumption-Backed

Untuk item assumption-backed, gunakan parameter eksplisit berikut sebagai default awal:

| Item | Sensitivitas | Adjustment Speed | Sigma Lokal |
|---|---:|---:|---:|
| Obat umum | 0.70 | 0.35 | 0.006 |
| Susu formula / produk olahan impor | 0.75 | 0.30 | 0.005 |
| Charger / kabel data | 0.85 | 0.45 | 0.008 |
| Sparepart motor ringan | 0.65 | 0.35 | 0.006 |
| Deterjen bermerek | 0.35 | 0.25 | 0.004 |
| Lampu LED 9W | 0.80 | 0.40 | 0.007 |

Framing metodologis:

```text
Barang sensitif dolar tidak digunakan untuk estimasi historis utama karena tidak tersedia time series resmi yang konsisten. Parameter dibuat sebagai asumsi terjelaskan berdasarkan kandungan impor dan sifat barang, lalu dipisahkan jelas dari item data-driven.
```

## 7. Model Perhitungan

Gunakan fungsi simulasi harga yang sama:

```text
target_price_i,t = base_price_i * (
    1
    + sensitivity_i * kurs_change_t
    + shock_logistik_t
    + shock_lokal_i,t
)

price_i,t = price_i,t-1 + adjustment_speed_i * (
    target_price_i,t - price_i,t-1
)
```

Total belanja bulanan:

```text
basket_cost_t = sum(price_i,t * quantity_per_month_i)
```

Kenaikan total belanja:

```text
basket_increase_pct = (basket_cost_T - basket_cost_0) / basket_cost_0 * 100
basket_increase_rp  = basket_cost_T - basket_cost_0
```

## 8. Monte Carlo

Jalankan Monte Carlo:

```text
n_runs = 10_000
days = 200
```

Alasan:

- `10_000` run konsisten dengan notebook mikro.
- `days = 200` konsisten dengan horizon simulasi terakhir yang sudah digunakan.
- hasil akhir yang disimpan adalah `basket_cost_T` untuk setiap run.

Output Monte Carlo:

- distribusi total belanja akhir
- distribusi kenaikan rupiah
- distribusi kenaikan persentase
- probabilitas belanja naik di atas ambang tertentu

## 9. Output Visual dan Interpretasi

Tambahkan output berikut:

- tabel item keranjang: `item`, `kategori`, `base_price`, `quantity`, `parameter_source`, `sensitivity`
- bar chart baseline belanja per kategori
- histogram hasil Monte Carlo total belanja bulanan
- percentile table `P5`, `P25`, `P50`, `P75`, `P95`
- probabilitas total belanja naik `>5%`, `>10%`, dan `>15%`
- stacked bar kontribusi kenaikan per kategori
- perbandingan ringkas:
  - paket makan lokal
  - keranjang kebutuhan pokok
  - keranjang sensitif dolar + kebutuhan pokok

## 10. Test Plan

### 10.1 Data Checks

- Semua file kebutuhan pokok tersedia dan bisa dibaca.
- Kolom tanggal dan harga berhasil dinormalisasi menjadi time series numerik.
- Item data-driven punya `base_price`, `sensitivity`, `adjustment_speed`, dan `sigma_lokal`.
- Item assumption-backed punya `base_price`, `quantity`, dan parameter eksplisit.

### 10.2 Model Checks

- Keranjang kebutuhan pokok saja harus bergerak lebih moderat daripada keranjang sensitif dolar.
- Barang elektronik/obat/susu formula harus memberi kontribusi sensitivitas lebih besar daripada beras atau telur.
- Total belanja bulanan harus lebih stabil daripada item tunggal, tetapi efek kurs tetap terlihat.

### 10.3 Scenario Checks

- Saat `mu` kurs dinaikkan, mean total belanja bulanan ikut naik.
- Saat `sigma` kurs dinaikkan, distribusi hasil Monte Carlo makin lebar.
- Saat item sensitif dolar dikeluarkan, dampak ke total belanja turun.

## 11. Assumptions

- Notebook mikro tetap mempertahankan model `paket nasi ayam tempe sambal`.
- Tambahan makro dibuat di notebook terpisah: `notebook/simulationMakro.ipynb`.
- Kebutuhan pokok memakai data historis dari folder `data`.
- Barang sensitif dolar memakai baseline + asumsi terjelaskan.
- Output utama tambahan adalah `kenaikan total belanja bulanan`, bukan harga paket makan.
- Tujuan narasi adalah menunjukkan dampak kurs yang tidak merata: barang lokal cenderung lebih tahan, barang impor/sensitif dolar lebih rentan.

## 12. Catatan Implementasi untuk Notebook

Notebook `simulationMakro.ipynb` sebaiknya tidak mengulang semua narasi mikro secara panjang. Cukup rujuk bahwa:

```text
Notebook mikro menunjukkan dampak kurs pada paket makan lokal relatif terbatas.
Notebook makro memperluas analisis ke keranjang belanja yang mengandung item lebih sensitif terhadap dolar.
```

Dengan struktur ini, pembaca bisa memahami:

- mikro = mekanisme
- makro = impact belanja bulanan

