# Brainstorm Perluasan Model

## Judul Arah Pengembangan

**Perluasan Simulasi Dampak Pelemahan Rupiah ke Belanja Bulanan Rumah Tangga Umum**

## 1. Tujuan Perluasan

Versi awal proyek menggunakan **paket makan warung per porsi** sebagai contoh mikro untuk menunjukkan bagaimana perubahan kurs dapat merambat ke harga produk akhir melalui komponen penyusunnya.

Versi lanjutan yang lebih luas dan lebih berimpact adalah memperluas simulasi ke:

**keranjang belanja bulanan rumah tangga umum**

Dengan perluasan ini, proyek tidak hanya menjawab:

```text
apakah kurs memengaruhi harga satu produk akhir?
```

Tetapi juga:

```text
berapa perubahan total belanja rumah tangga per bulan
saat kurs berfluktuasi?
```

## 2. Strategi Model Dua Level

Perluasan model menggunakan dua level analisis:

### Level Mikro

Contoh produk akhir:

**paket makan warung per porsi**

Komposisi utama:

```text
nasi + ayam + tempe + sambal
```

Fungsi level mikro:

- alat edukasi yang sangat mudah dipahami
- menunjukkan mekanisme transmisi biaya dari kurs ke produk akhir
- memberi contoh konkret bagaimana komponen berbeda punya sensitivitas dan delay berbeda

### Level Makro

Objek utama:

**keranjang belanja bulanan rumah tangga umum**

Fungsi level makro:

- menunjukkan dampak agregat ke pengeluaran rumah tangga
- memberi ukuran impact yang lebih luas
- membuat hasil lebih terasa bagi audiens umum

## 3. Profil Rumah Tangga yang Digunakan

Profil dasar yang dipilih:

**rumah tangga umum**

Alasan:

- paling netral
- tidak terlalu sempit seperti mahasiswa/kost
- tidak terlalu spesifik konteks sosialnya
- mudah dipakai sebagai baseline komunikasi publik

Untuk versi pertama, pola konsumsi dianggap:

**jumlah konsumsi tetap**

Artinya:

- rumah tangga tetap membeli jumlah barang yang sama
- simulasi mengukur dampak murni dari perubahan harga
- belum memasukkan substitusi perilaku atau pengurangan konsumsi

## 4. Struktur Keranjang Belanja Bulanan

Kategori yang wajib masuk:

- `pangan`
- `kebutuhan rumah tangga`
- `elektronik ringan / barang sensitif impor`

### 4.1 Pangan

Contoh item:

- beras
- ayam
- telur
- minyak goreng
- gula
- cabai / bumbu
- tempe / tahu

### 4.2 Kebutuhan Rumah Tangga

Contoh item:

- sabun mandi
- deterjen
- tisu / kebutuhan kebersihan sederhana
- gas LPG atau proxy biaya memasak

### 4.3 Elektronik Ringan

Contoh item:

- charger
- lampu LED
- baterai

Kategori ini penting untuk menunjukkan bahwa:

- ada barang yang sangat sensitif ke impor
- walaupun tidak dibeli sesering pangan, kontribusinya tetap relevan untuk pengeluaran bulanan

## 5. Hubungan Level Mikro dan Makro

Level mikro dan makro tidak berdiri sendiri.

Hubungannya:

- `paket makan warung` dipakai untuk **mendemonstrasikan mekanisme**
- `keranjang belanja bulanan` dipakai untuk **mengukur dampak total**

Narasi yang diinginkan:

```text
kurs memengaruhi biaya komponen
-> biaya komponen memengaruhi harga produk akhir
-> banyak produk dan item rumah tangga yang berubah bersama
-> total belanja bulanan rumah tangga ikut berubah
```

## 6. Parameter Model yang Digunakan

Untuk setiap item atau komponen, parameter minimum:

- `base_price`
- `quantity`
- `sensitivitas kurs`
- `adjustment_speed`
- `sigma_lokal`
- `category`

Parameter bersama:

- `mu`
- `sigma`
- `sigma_logistik`
- horizon simulasi
- jumlah run Monte Carlo

## 7. Prinsip Estimasi Parameter

### 7.1 Base Price

Diambil dari harga terbaru yang realistis.

### 7.2 Sensitivitas Kurs

Diprioritaskan dari historical price series jika tersedia.

Bentuk minimum:

```text
r_harga_t = a + beta * r_kurs_t
```

### 7.3 Delay Harga

Diprioritaskan dari pola lag historis.

Bentuk minimum:

```text
r_harga_t = beta0 * r_kurs_t + beta1 * r_kurs_t-1 + beta2 * r_kurs_t-2
```

### 7.4 Shock Logistik

Shock bersama lintas item.

Makna:

- distribusi
- transportasi
- BBM
- tekanan rantai pasok umum

### 7.5 Shock Lokal

Shock spesifik item yang tidak dijelaskan oleh kurs.

Makna:

- cuaca
- stok lokal
- panen
- keputusan distributor
- pasokan daerah

## 8. Model Mikro

Produk akhir:

**paket makan warung per porsi**

Harga akhir produk dihitung dari:

```text
harga_produk_t =
    biaya_nasi_t
  + biaya_ayam_t
  + biaya_tempe_t
  + biaya_sambal_t
  + markup
```

Dengan:

```text
biaya_sambal_t = cabai_t + minyak_t + bumbu_t
```

Tujuan model mikro:

- menunjukkan mekanisme cost pass-through
- menunjukkan bahwa tiap komponen tidak merespons sama
- menjadi contoh yang mudah dicerna

## 9. Model Makro

Total belanja rumah tangga bulanan dihitung dari penjumlahan seluruh item:

```text
belanja_bulanan_t =
    sum(quantity_i_per_month * price_i,t)
```

Output utama:

- total belanja bulanan awal
- total belanja bulanan akhir
- kenaikan rupiah per bulan
- kenaikan persentase per bulan
- distribusi Monte Carlo total belanja

## 10. Output yang Ingin Dituju

### Output Mikro

- harga komponen per waktu
- harga paket makan per porsi
- komponen paling sensitif
- komponen paling lambat/cepat menyesuaikan

### Output Makro

- total belanja bulanan rumah tangga umum
- kontribusi kategori ke kenaikan total
- item paling mendorong kenaikan pengeluaran
- peluang total belanja naik di atas ambang tertentu

### Output Komunikasi

Hasil utama yang diinginkan:

```text
efek kecil di banyak item
dapat berkumpul menjadi kenaikan belanja bulanan
yang terasa bagi rumah tangga umum
```

## 11. Data yang Dibutuhkan

### Data Wajib

- historical USD/IDR
- historical price series untuk item pangan utama
- harga terbaru item keranjang
- kuantitas konsumsi bulanan

### Data Prioritas

Historical series item yang diprioritaskan:

- beras
- ayam
- telur
- minyak goreng
- gula
- cabai
- satu item elektronik representatif

### Fallback

Jika tidak semua item punya series historis penuh:

- gunakan pendekatan hybrid
- item prioritas tetap data-driven
- item lain dapat memakai asumsi terjelaskan

## 12. Kelebihan Perluasan Ini

- lebih luas dari satu contoh produk
- lebih terasa impact-nya
- lebih dekat ke pertanyaan nyata rumah tangga
- tetap punya contoh mikro yang mudah dipahami
- hasilnya lebih cocok untuk presentasi, artikel, dan media sosial

## 13. Risiko dan Mitigasi

### Risiko 1

Model jadi terlalu lebar dan sulit selesai.

Mitigasi:

- tetap pakai satu profil rumah tangga
- batasi jumlah item per kategori
- fokus pada impact utama: total belanja bulanan

### Risiko 2

Data item tidak lengkap.

Mitigasi:

- gunakan hybrid parsial
- prioritaskan pangan utama dan satu item elektronik

### Risiko 3

Audiens bingung antara contoh mikro dan hasil makro.

Mitigasi:

- pisahkan jelas dua level analisis
- mikro untuk mekanisme
- makro untuk impact total

## 14. Keputusan Final Brainstorm Perluasan

- proyek tetap mempertahankan `paket makan warung` sebagai contoh mikro
- proyek diperluas ke `keranjang belanja bulanan rumah tangga umum`
- kategori utama adalah `pangan + rumah tangga + elektronik ringan`
- output impact utama adalah `kenaikan total belanja per bulan`
- pola konsumsi diasumsikan tetap pada versi pertama
- model tetap edukatif, mekanistik, dan berbasis stochastic simulation + Monte Carlo

