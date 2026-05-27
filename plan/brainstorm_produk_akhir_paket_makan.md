# Brainstorm Produk Akhir

## Judul Arah Brainstorm

**Simulasi Dampak Pelemahan Rupiah terhadap Harga Kebutuhan Sehari-hari melalui Produk Akhir Paket Makan Warung**

## 1. Ide Utama

Arah yang dipilih adalah menunjukkan secara sederhana bahwa pelemahan rupiah dapat berdampak pada kebutuhan sehari-hari masyarakat umum melalui **satu produk akhir yang sangat dekat dengan kehidupan sehari-hari**, yaitu **paket makan warung**.

Produk akhir ini dipilih karena:

- sangat umum digunakan masyarakat
- mudah dipahami dalam waktu singkat
- tersusun dari beberapa komponen bahan yang berbeda sifatnya
- memungkinkan variasi sensitivitas kurs, shock logistik, shock lokal, dan delay harga

Dengan pendekatan ini, simulasi tidak berhenti pada pernyataan:

```text
kurs naik -> harga naik
```

Tetapi menunjukkan rantai yang lebih realistis:

```text
kurs berubah
-> biaya sebagian bahan ikut tertekan
-> distribusi dan logistik ikut berubah
-> tiap bahan merespons dengan kecepatan berbeda
-> biaya paket makan berubah
-> harga yang dibayar masyarakat ikut terdampak
```

## 2. Produk Akhir yang Dipilih

Produk akhir utama:

**Paket makan warung per porsi**

Komposisi utama yang disepakati:

```text
Nasi + ayam + tempe + sambal
```

Unit analisis:

**harga satu porsi / satu jualan**

Alasan pemilihan unit:

- lebih konkret untuk masyarakat umum
- mudah dijelaskan dalam artikel dan presentasi
- mudah diterjemahkan ke biaya bahan baku
- cocok untuk membandingkan dampak antar skenario kurs

## 3. Struktur Komponen Produk Akhir

Produk akhir dipisahkan ke dua level:

### Level 1 - Komponen Bahan

Komponen inti:

- `beras`
- `ayam`
- `tempe`
- `cabai merah`
- `minyak goreng`
- `bawang / bumbu dasar`

Interpretasi:

- `nasi` dibentuk dari harga beras per kg menjadi biaya nasi per porsi
- `ayam` menjadi komponen protein utama dengan sensitivitas menengah-tinggi
- `tempe` menjadi komponen lokal yang lebih stabil
- `sambal` dibentuk dari cabai + minyak + bumbu, sehingga cenderung memiliki shock lokal lebih tinggi

### Level 2 - Produk Akhir

Harga akhir paket makan dihitung dari:

```text
biaya semua komponen per porsi + markup sederhana penjual
```

Dengan struktur ini, proyek bisa menunjukkan:

- mana bahan yang paling rentan terhadap kurs
- mana bahan yang paling bergejolak karena faktor lokal
- bagaimana gabungan semua bahan memengaruhi harga satu porsi

## 4. Alasan Model Ini Kuat

Model produk akhir seperti paket makan warung lebih kuat daripada langsung mensimulasikan 7 barang terpisah, karena:

- masyarakat umum lebih relate ke satu porsi makan daripada ke parameter ekonomi abstrak
- komponen penyusunnya cukup beragam
- ada campuran barang lokal, semi-lokal, dan yang sensitif pada logistik
- hasil akhirnya mudah dijelaskan sebagai dampak riil ke pengeluaran harian

Produk ini juga bagus secara akademik karena:

- ada level komponen dan level agregat
- memudahkan analisis cost pass-through
- cocok dengan model stochastic, lag, dan Monte Carlo

## 5. Parameter yang Akan Digunakan

Untuk setiap komponen bahan, model membutuhkan parameter berikut:

- `base_price`
- `sensitivitas terhadap kurs`
- `delay / adjustment speed`
- `shock logistik`
- `shock lokal`
- `takaran per porsi`

Untuk produk akhir, model membutuhkan:

- `markup`
- opsional `adjustment_speed_produk` jika ingin harga jual warung tidak langsung mengikuti biaya bahan

## 6. Prinsip Estimasi Parameter

Keputusan metodologis yang dipilih:

**sensitivitas dan delay diutamakan berbasis data historis, bukan asumsi penuh**

Fallback yang disepakati:

**hybrid parsial**

Artinya:

- komponen yang punya historical series cukup akan diestimasi dari data
- komponen yang datanya tidak lengkap akan memakai asumsi terjelaskan

### 6.1 Base Price

`base_price` diambil dari harga terbaru komponen, misalnya dari PIHPS, BPS, atau sumber harga pangan resmi.

### 6.2 Sensitivitas terhadap Kurs

Sensitivitas komponen idealnya diestimasi dari pola historis antara:

```text
perubahan harga komponen
vs
perubahan kurs USD/IDR
```

Bentuk minimum:

```text
r_harga_t = a + beta * r_kurs_t
```

Di sini:

- `r_harga_t` = return atau persen perubahan harga komponen
- `r_kurs_t` = return atau persen perubahan kurs
- `beta` = estimasi sensitivitas komponen terhadap kurs

Interpretasi:

- `beta` besar -> komponen lebih responsif ke kurs
- `beta` kecil -> komponen lebih tidak langsung atau lebih stabil

### 6.3 Delay Harga

Delay diestimasi dari lag respons harga terhadap kurs.

Bentuk minimum:

```text
r_harga_t = beta0 * r_kurs_t + beta1 * r_kurs_t-1 + beta2 * r_kurs_t-2
```

Interpretasi:

- pengaruh dominan di `t` -> respons cepat
- pengaruh dominan di `t-1` atau `t-2` -> ada delay

Nilai ini nanti diterjemahkan ke:

`adjustment_speed`

Contoh:

- respons cepat -> `adjustment_speed` tinggi
- respons lambat -> `adjustment_speed` rendah

### 6.4 Shock Logistik

`shock_logistik` tetap dimodelkan sebagai faktor bersama untuk semua komponen.

Makna:

- gangguan distribusi
- perubahan BBM
- biaya transportasi
- tekanan rantai pasok nasional

Karena sulit diobservasi langsung, `shock_logistik` bisa:

- diambil sebagai asumsi kecil berbasis fraksi volatilitas kurs
- atau diaproksimasi dari residual bersama antar komponen

### 6.5 Shock Lokal

`shock_lokal` adalah faktor spesifik komponen yang tidak dijelaskan oleh kurs.

Makna:

- cuaca
- panen
- stok lokal
- gangguan pasokan daerah
- keputusan penjual atau distributor

Komponen seperti `cabai` dan `ayam` diperkirakan punya `shock_lokal` lebih besar daripada `beras`.

## 7. Model yang Digunakan

### 7.1 Model Kurs

Kurs harian disimulasikan dengan proses stokastik dari `mu` dan `sigma` yang sudah dihitung.

### 7.2 Model Harga Komponen

Setiap komponen bahan memiliki:

- perubahan target harga karena kurs
- tambahan shock logistik
- tambahan shock lokal
- penyesuaian bertahap menuju harga target

### 7.3 Model Harga Produk Akhir

Harga akhir paket makan per porsi:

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

Jika ingin lebih realistis:

- harga jual produk akhir juga bisa diberi delay tambahan
- jadi warung tidak selalu langsung menaikkan harga walau biaya bahan naik

### 7.4 Monte Carlo

Setelah model satu jalur benar, simulasi diulang berkali-kali untuk melihat:

- rata-rata perubahan harga produk akhir
- rentang kemungkinan perubahan harga
- probabilitas harga melewati ambang tertentu
- skenario terbaik, median, dan terburuk

## 8. Data yang Dibutuhkan

### 8.1 Data Wajib

- historical kurs USD/IDR
- historical price series untuk komponen utama
- harga terbaru untuk semua komponen
- takaran komponen per porsi

### 8.2 Komponen yang Diprioritaskan Punya Historical Series

Minimal:

- `beras`
- `ayam`
- `cabai merah`
- `minyak goreng`

Jika tersedia, tambahkan:

- `tempe`
- `bawang`

### 8.3 Data Tambahan

- asumsi markup warung
- satuan dan konversi per porsi
- frekuensi data yang akan dipakai, mingguan atau bulanan

## 9. Tujuan Analisis

Dengan desain ini, proyek ingin menjawab:

- apakah fluktuasi kurs bisa dirasakan sampai ke harga satu porsi makan?
- bahan mana yang paling mendorong kenaikan harga produk akhir?
- apakah semua bahan merespons kurs dengan cara yang sama?
- komponen mana yang lebih dipengaruhi kurs, dan mana yang lebih dipengaruhi shock lokal?
- seberapa cepat kenaikan kurs terasa di harga produk akhir?

## 10. Kelebihan Konsep Ini

- sangat relate untuk audiens umum
- punya komponen penyusun yang bervariasi
- cocok untuk menjelaskan sensitivitas, shock logistik, shock lokal, dan delay
- lebih mudah divisualisasikan
- lebih kuat secara narasi daripada hanya memplot 7 komoditas terpisah

## 11. Risiko dan Mitigasi

### Risiko 1

Historical series tidak lengkap untuk semua komponen.

Mitigasi:

- gunakan hybrid parsial
- dokumentasikan komponen yang data-driven dan komponen yang assumption-backed

### Risiko 2

Produk akhir terlalu sederhana dan terlihat hanya sebagai penjumlahan harga.

Mitigasi:

- tampilkan bahwa tiap komponen punya pola respons berbeda
- tampilkan sambal sebagai komponen dengan shock lokal tinggi
- tampilkan adanya delay di level komponen dan opsional di level produk akhir

### Risiko 3

Audiens gagal menangkap hubungan kurs dengan kebutuhan sehari-hari.

Mitigasi:

- gunakan harga satu porsi sebagai output utama
- gunakan komponen yang sangat familiar
- tampilkan visual rantai dari kurs -> bahan -> harga satu porsi

## 12. Keputusan Final Brainstorm

Keputusan yang dikunci dari brainstorm ini:

- produk akhir utama adalah **paket makan warung per porsi**
- komposisi utama adalah **nasi + ayam + tempe + sambal**
- model dilakukan pada level komponen lalu diagregasikan ke level produk akhir
- sensitivitas dan delay diprioritaskan dari **data historis**
- shock logistik dan shock lokal tetap dimodelkan sebagai unsur stokastik
- fallback metodologi adalah **hybrid parsial**
- tujuan utama adalah menunjukkan secara sederhana bahwa fluktuasi rupiah bisa merambat ke kebutuhan sehari-hari masyarakat umum

