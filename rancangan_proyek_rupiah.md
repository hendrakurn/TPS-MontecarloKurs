# Rancangan Proyek Pemodelan dan Simulasi

## Judul

**Simulasi Dampak Pelemahan Rupiah terhadap Harga Kebutuhan Sehari-hari & Rantai Pengaruh Kurs ke Masyarakat Umum**

### Framing Akademik yang Disarankan

Untuk laporan, presentasi, dan komunikasi ke dosen, proyek ini sebaiknya diposisikan sebagai:

**simulasi mekanisme transmisi pelemahan rupiah ke harga kebutuhan sehari-hari melalui rantai pasok**

Framing ini penting agar proyek tidak dipahami sebagai hubungan langsung:

```text
kurs naik -> semua harga langsung naik
```

Sebaliknya, proyek harus menekankan bahwa dampak kurs:

- tidak langsung
- tidak seragam antarbarang
- dipengaruhi faktor perantara
- mengandung ketidakpastian

## 1. Deskripsi Singkat

Proyek ini bertujuan membuat simulasi edukatif yang menjelaskan bagaimana pelemahan nilai tukar rupiah terhadap dolar AS dapat memengaruhi harga kebutuhan sehari-hari. Fokus utama proyek bukan untuk memprediksi ekonomi nasional secara akurat, tetapi untuk menunjukkan mekanisme transmisi dari perubahan kurs menuju perubahan biaya impor, biaya produksi, distribusi, dan akhirnya harga yang dibayar masyarakat.

Target audiens utama adalah masyarakat umum, termasuk warga desa atau orang yang tidak secara langsung memperhatikan kurs dolar. Simulasi ini ingin menjawab pertanyaan sederhana:

> "Kalau saya tidak membeli dolar, mengapa pelemahan rupiah tetap bisa memengaruhi harga barang yang saya beli?"

Proyek akan dibuat dalam bentuk aplikasi visual interaktif. Pengguna dapat mengubah parameter seperti tingkat pelemahan rupiah, sensitivitas barang terhadap kurs, biaya distribusi, keterlambatan penyesuaian harga, dan faktor lokal lain yang memengaruhi harga. Perubahan parameter tersebut akan langsung terlihat pada grafik harga dan visualisasi rantai pengaruh kurs.

Poin penting yang harus selalu dijaga:

> Model ini tidak menyatakan bahwa pelemahan rupiah otomatis membuat semua harga langsung naik. Model ini menunjukkan bahwa pelemahan rupiah dapat menambah tekanan biaya pada rantai pasok, dan besarnya dampak bergantung pada jenis barang, struktur biaya, stok, distribusi, dan kecepatan penyesuaian harga.

## 2. Latar Belakang Masalah

Nilai tukar rupiah terhadap dolar AS sering dianggap sebagai isu yang jauh dari kehidupan sehari-hari. Banyak orang menganggap kurs hanya penting untuk importir, investor, pemerintah, atau pelaku bisnis besar. Padahal, banyak kebutuhan sehari-hari memiliki hubungan langsung maupun tidak langsung dengan dolar.

Contohnya:

- Barang impor langsung seperti obat tertentu, elektronik, atau bahan pangan tertentu.
- Barang lokal yang memakai bahan baku impor.
- Produk pertanian yang memakai pupuk, pestisida, atau alat produksi dengan komponen impor.
- Barang yang harga akhirnya dipengaruhi biaya logistik, bahan bakar, dan distribusi.
- Produk UMKM yang memakai kemasan, mesin, bahan tambahan, atau bahan baku dari luar negeri.

Dengan pemodelan dan simulasi, hubungan tersebut dapat dijelaskan secara visual dan kuantitatif tanpa harus memakai bahasa ekonomi yang terlalu rumit.

## 3. Tujuan Proyek

Tujuan utama proyek:

- Mengedukasi masyarakat umum tentang hubungan antara pelemahan rupiah dan harga kebutuhan sehari-hari.
- Menunjukkan bahwa dampak kurs tidak selalu langsung, tetapi merambat melalui rantai pasok.
- Menunjukkan bahwa kurs hanyalah salah satu faktor, bukan satu-satunya penentu harga.
- Memodelkan perubahan harga barang dengan pendekatan stokastik.
- Membuat simulasi interaktif yang memungkinkan pengguna mencoba berbagai skenario.
- Menghasilkan insight tentang barang mana yang paling sensitif terhadap pelemahan rupiah.
- Menunjukkan bahwa simulasi dapat membantu memahami sistem nyata yang kompleks.

## 4. Konsep Utama

Konsep inti proyek adalah rantai pengaruh kurs:

```text
Pelemahan Rupiah
    -> Biaya impor naik
    -> Biaya bahan baku/produksi naik
    -> Biaya distribusi dan logistik ikut tertekan
    -> Distributor atau penjual menyesuaikan harga
    -> Harga kebutuhan sehari-hari naik
    -> Daya beli masyarakat turun
```

Tidak semua barang terdampak dengan tingkat yang sama. Setiap barang memiliki sensitivitas berbeda terhadap kurs.

Contoh:

- Obat impor: sensitivitas tinggi.
- Elektronik: sensitivitas tinggi.
- Pupuk: sensitivitas sedang sampai tinggi.
- Minyak goreng: sensitivitas sedang.
- Beras lokal: sensitivitas rendah, tetapi tetap bisa terdampak melalui pupuk, BBM, dan distribusi.
- Telur atau ayam: bisa terdampak melalui pakan ternak dan logistik.

Simulasi harus menunjukkan bahwa dampak kurs memiliki tiga karakter penting:

- **Tidak merata:** setiap barang memiliki sensitivitas berbeda.
- **Tidak selalu langsung:** ada delay karena stok lama dan keputusan penjual.
- **Tidak pasti:** perubahan kurs, distribusi, dan harga mengandung unsur acak.

Tambahkan satu prinsip interpretasi:

- **Tidak satu faktor:** harga tidak semata-mata bergerak karena kurs, tetapi karena kombinasi kurs, logistik, stok, dan keputusan pelaku pasar.

## 5. Bentuk Output Proyek

Output utama proyek adalah aplikasi simulasi interaktif, artikel Notion, dan materi publikasi media sosial.

### 5.1 Aplikasi Interaktif

Aplikasi sebaiknya memiliki fitur berikut:

- Simulasi perubahan kurs USD/IDR selama 30 sampai 60 hari virtual.
- Grafik harga beberapa barang kebutuhan sehari-hari.
- Visualisasi rantai pengaruh kurs ke harga barang.
- Slider untuk mengubah parameter simulasi.
- Perbandingan skenario, misalnya rupiah stabil, melemah ringan, melemah tajam, dan volatil tinggi.
- Ringkasan insight dalam bahasa sederhana.

Catatan penting:

- `30 sampai 60 hari` adalah horizon waktu di dalam model, bukan observasi nyata selama 30 sampai 60 hari di dunia nyata.
- Satu kali simulasi dapat menghitung 60 hari virtual hanya dalam beberapa detik.
- Horizon ini dipilih agar efek bertahap, delay harga, dan pengaruh stok masih terlihat jelas.

Output visual yang disarankan:

- Grafik time-series kurs.
- Grafik time-series harga tiap barang.
- Diagram rantai pengaruh kurs.
- Bar chart kenaikan harga akhir per barang.
- Indikator "barang paling terdampak".
- Indikator "kenaikan total keranjang belanja".
- Animasi sederhana proses perubahan dari kurs ke harga.

### 5.2 Artikel Notion

Artikel Notion minimal memuat:

- Latar belakang masalah.
- Penjelasan pemodelan dan simulasi.
- Rantai pengaruh kurs ke masyarakat umum.
- Model matematis dan asumsi.
- Distribusi probabilitas yang digunakan.
- Visualisasi hasil simulasi.
- Analisis sensitivitas.
- Insight dan kesimpulan.
- Link aplikasi interaktif.
- Screenshot bukti publikasi media sosial.

### 5.3 Publikasi Instagram

Instagram digunakan untuk menjelaskan ide dalam format singkat, visual, dan mudah dipahami dalam 30 detik pertama.

Format yang disarankan:

- Carousel 6 sampai 8 slide.
- Reels singkat 30 sampai 45 detik.
- Caption sederhana dengan contoh barang sehari-hari.
- Call-to-action menuju artikel Notion atau aplikasi simulasi.

## 6. Rekomendasi Barang yang Disimulasikan

Gunakan 5 sampai 7 barang agar simulasi tetap jelas dan tidak terlalu kompleks.

Rekomendasi utama:

| Barang | Alasan Dipilih | Sensitivitas terhadap Kurs |
|---|---|---|
| Obat-obatan tertentu | Banyak bahan baku farmasi masih bergantung pada impor | Tinggi |
| Pupuk | Berpengaruh ke biaya produksi pertanian | Sedang sampai tinggi |
| Minyak goreng | Terkait bahan produksi, distribusi, dan harga komoditas | Sedang |
| Gula | Sebagian pasokan atau input dapat terkait impor | Sedang |
| Pakan ternak | Banyak komponen bahan baku dapat terpengaruh pasar global | Sedang sampai tinggi |
| Beras | Barang lokal, tetapi terdampak tidak langsung melalui pupuk dan distribusi | Rendah sampai sedang |
| Elektronik kecil | Contoh barang impor langsung yang mudah dipahami masyarakat | Tinggi |

Untuk menjaga fokus ke kebutuhan sehari-hari, rekomendasi barang final:

```text
1. Beras
2. Minyak goreng
3. Gula
4. Pupuk
5. Pakan ternak
6. Obat-obatan umum
7. Elektronik kecil, misalnya charger atau lampu LED
```

Catatan:

- Beras tetap dimasukkan walaupun bukan barang impor utama, karena penting untuk menjelaskan dampak tidak langsung.
- Elektronik kecil dipakai sebagai pembanding barang yang dampaknya lebih langsung.
- Pupuk dan pakan ternak penting untuk menjelaskan efek lanjutan ke petani, peternak, dan konsumen desa.

## 7. Model yang Digunakan

Model yang direkomendasikan adalah **stochastic discrete-time simulation dengan Monte Carlo**.

Simulasi berjalan per hari. Pada setiap hari, kurs berubah secara acak, kemudian perubahan kurs menambah atau mengurangi tekanan biaya pada barang sesuai sensitivitas masing-masing. Harga barang tidak harus langsung berubah karena ada delay penyesuaian harga, pengaruh stok, biaya distribusi, dan faktor lokal lain.

Dengan kata lain, model ini adalah model **transmisi biaya**, bukan model **hubungan langsung satu-banding-satu antara kurs dan harga**.

### 7.1 Model Kurs

Kurs dimodelkan sebagai random walk sederhana:

```text
Kurs_t = Kurs_(t-1) * (1 + shock_t)
```

Dengan:

```text
shock_t ~ Normal(mu, sigma)
```

Keterangan:

- `mu` = rata-rata perubahan kurs harian.
- `sigma` = volatilitas perubahan kurs harian.
- Jika `mu > 0`, rupiah cenderung melemah.
- Jika `sigma` besar, kurs lebih tidak stabil.

Contoh interpretasi:

- `mu = 0.0005` berarti kurs cenderung naik sekitar 0.05% per hari.
- `sigma = 0.005` berarti perubahan harian dapat berfluktuasi sekitar 0.5%.

### 7.2 Model Harga Barang

Harga barang dipengaruhi oleh harga dasar, perubahan kurs, sensitivitas kurs, biaya distribusi, faktor lokal, dan delay penyesuaian.

Model sederhana:

```text
target_price_i,t = base_price_i * (1 + sensitivity_i * kurs_change_t + logistics_shock_t + local_shock_i,t)
```

Harga aktual tidak langsung mengikuti target price. Gunakan mekanisme smoothing atau delay:

```text
price_i,t = price_i,t-1 + adjustment_speed_i * (target_price_i,t - price_i,t-1)
```

Keterangan:

- `i` = barang ke-i.
- `base_price_i` = harga awal barang.
- `sensitivity_i` = sensitivitas barang terhadap perubahan kurs.
- `kurs_change_t` = persentase perubahan kurs dari nilai awal atau dari hari sebelumnya.
- `logistics_shock_t` = gangguan biaya logistik acak.
- `local_shock_i,t` = faktor lokal acak seperti distribusi, pasokan, atau keputusan harga di tingkat pelaku pasar.
- `adjustment_speed_i` = kecepatan penyesuaian harga.

Barang dengan stok lama atau rantai distribusi panjang memiliki `adjustment_speed` lebih kecil. Artinya, harga berubah lebih lambat.

Interpretasi model:

- Jika kurs naik tetapi `adjustment_speed` kecil, harga bisa berubah lambat.
- Jika kurs naik tetapi `local_shock` kecil dan stok masih ada, harga bisa relatif stabil untuk beberapa hari.
- Jika kurs stabil tetapi `local_shock` dan logistik terganggu, sebagian barang tetap bisa naik.

Hal ini penting agar hasil simulasi tidak terlihat seperti:

```text
kurs naik sedikit -> semua harga langsung naik dengan pola yang sama
```

### 7.3 Model Monte Carlo

Monte Carlo digunakan untuk menjalankan banyak skenario acak.

Contoh:

```text
Jumlah simulasi = 500 atau 1000 skenario
Durasi simulasi = 60 hari
Output = distribusi kemungkinan kenaikan harga
```

Dari Monte Carlo, proyek dapat menghasilkan:

- Rata-rata kenaikan harga.
- Skenario terbaik, tengah, dan terburuk.
- Probabilitas harga naik lebih dari 5%.
- Probabilitas keranjang belanja naik lebih dari batas tertentu.
- Barang yang paling sering menjadi penyumbang kenaikan terbesar.

## 8. Variabel Model

### 8.1 Variabel Input

| Variabel | Makna | Contoh Nilai |
|---|---|---|
| `initial_exchange_rate` | Kurs awal USD/IDR | 16000 |
| `simulation_days` | Lama simulasi | 60 hari |
| `mu` | tren pelemahan/penguatan harian | 0.0005 |
| `sigma` | volatilitas kurs harian | 0.005 |
| `base_price_i` | harga awal barang | Rp15.000/kg |
| `sensitivity_i` | sensitivitas barang terhadap kurs | 0.1 sampai 0.8 |
| `adjustment_speed_i` | kecepatan penyesuaian harga | 0.05 sampai 0.5 |
| `logistics_sigma` | volatilitas biaya logistik | 0.002 sampai 0.01 |
| `local_sigma_i` | volatilitas faktor lokal per barang | 0.001 sampai 0.01 |
| `quantity_i` | jumlah barang dalam keranjang belanja | 1 sampai 10 |
| `n_simulations` | jumlah simulasi Monte Carlo | 500 atau 1000 |

### 8.2 Variabel Output

| Variabel | Makna |
|---|---|
| `exchange_rate_series` | simulasi kurs harian |
| `price_series_i` | simulasi harga harian barang ke-i |
| `price_increase_i` | persentase kenaikan harga barang |
| `basket_cost_t` | total biaya keranjang belanja |
| `basket_increase` | kenaikan total belanja |
| `risk_probability` | peluang harga/belanja melewati ambang tertentu |
| `most_sensitive_item` | barang yang paling terdampak |

## 9. Asumsi Model

Asumsi yang digunakan:

- Kurs USD/IDR dimodelkan sebagai proses stokastik harian.
- Harga barang tidak berubah sempurna mengikuti kurs karena ada stok, distribusi, dan keputusan penjual.
- Setiap barang memiliki sensitivitas berbeda terhadap kurs.
- Dampak kurs pada barang lokal dapat terjadi secara tidak langsung melalui input produksi dan logistik.
- Beberapa perubahan harga dapat dipicu atau diperkuat faktor lokal non-kurs.
- Model ini bersifat edukatif, bukan alat prediksi ekonomi resmi.
- Harga dasar barang dapat berasal dari data nyata atau asumsi realistis.
- Simulasi tidak memasukkan semua faktor ekonomi seperti kebijakan pemerintah, subsidi, panen raya, inflasi umum, dan perubahan permintaan besar-besaran.

Asumsi penting untuk ditulis di artikel agar pembaca paham batasan model.

## 10. Data dan Resource yang Dibutuhkan

### 10.1 Data Utama

Data yang ideal:

- Kurs USD/IDR historis.
- Harga kebutuhan pokok atau harga eceran barang.
- Informasi umum tentang barang yang sensitif terhadap impor.
- Data harga pupuk, pakan ternak, obat, atau bahan pangan tertentu jika tersedia.

Sumber data yang bisa digunakan:

- Bank Indonesia untuk kurs.
- BPS untuk data harga dan inflasi.
- PIHPS Nasional untuk harga pangan strategis.
- Kementerian Perdagangan untuk harga bahan pokok.
- Marketplace atau toko online untuk contoh harga barang elektronik kecil.
- Artikel atau laporan ekonomi sebagai referensi utama.

### 10.2 Data Minimal Jika Data Lengkap Sulit Didapat

Jika waktu terbatas, gunakan pendekatan berikut:

- Ambil kurs historis dari sumber resmi atau dataset publik.
- Ambil harga awal barang dari sumber umum.
- Tetapkan sensitivitas kurs berdasarkan asumsi yang dijelaskan.
- Jelaskan bahwa angka sensitivitas adalah asumsi simulasi edukatif.

Contoh format data barang:

| Barang | Harga Awal | Sensitivitas Kurs | Kecepatan Penyesuaian | Jumlah dalam Keranjang |
|---|---:|---:|---:|---:|
| Beras | 15000 | 0.15 | 0.10 | 5 |
| Minyak goreng | 18000 | 0.35 | 0.20 | 2 |
| Gula | 17000 | 0.30 | 0.20 | 2 |
| Pupuk | 12000 | 0.55 | 0.25 | 1 |
| Pakan ternak | 10000 | 0.50 | 0.25 | 1 |
| Obat umum | 25000 | 0.70 | 0.35 | 1 |
| Charger/lampu LED | 30000 | 0.80 | 0.40 | 1 |

Angka di atas bukan data final. Gunakan sebagai placeholder awal untuk simulasi.

## 11. Tools yang Bisa Digunakan

### 11.1 Tools Implementasi

Rekomendasi utama:

- **Python** untuk simulasi.
- **Streamlit** untuk aplikasi interaktif.
- **NumPy** untuk random number generation dan simulasi Monte Carlo.
- **Pandas** untuk data tabel.
- **Plotly** untuk grafik interaktif.
- **Matplotlib** sebagai alternatif grafik statis.

Stack yang disarankan:

```text
Python + Streamlit + NumPy + Pandas + Plotly
```

Alasan:

- Cepat dibuat.
- Mudah dipresentasikan.
- Cocok untuk slider parameter real-time.
- Mudah di-embed atau direkam untuk Notion.

### 11.2 Tools Dokumentasi

- Notion untuk artikel utama.
- Canva atau Figma untuk desain carousel Instagram.
- Google Sheets untuk menyusun data awal jika diperlukan.
- GitHub untuk menyimpan kode.
- Streamlit Community Cloud, Hugging Face Spaces, atau Render untuk deploy app.

## 12. Rancangan Aplikasi Interaktif

### 12.1 Halaman Utama

Komponen utama:

- Judul proyek.
- Ringkasan singkat: "Simulasi ini menunjukkan bagaimana pelemahan rupiah dapat merambat ke harga barang sehari-hari."
- Panel kontrol parameter.
- Grafik kurs.
- Grafik harga barang.
- Diagram rantai pengaruh.
- Ringkasan hasil.

### 12.2 Parameter Interaktif

Slider atau input:

- Kurs awal.
- Durasi simulasi.
- Tren pelemahan rupiah.
- Volatilitas kurs.
- Biaya logistik.
- Jumlah simulasi Monte Carlo.
- Skenario:
  - stabil
  - melemah ringan
  - melemah tajam
  - volatil tinggi

Opsional:

- Pengguna bisa memilih barang yang ingin ditampilkan.
- Pengguna bisa mengubah sensitivitas tiap barang.
- Pengguna bisa mengubah keranjang belanja.

### 12.3 Output Ringkasan

Contoh kalimat output:

```text
Dalam simulasi 60 hari, keranjang belanja naik rata-rata 4.8%.
Barang paling sensitif adalah obat umum dan elektronik kecil.
Peluang total belanja naik lebih dari 5% adalah 37%.
```

Kalimat harus sederhana agar cocok untuk masyarakat umum.

## 13. Strategi Agar Ide Menarik dan Sesuai Tema

Strategi utama:

- Jangan membuat proyek terlihat seperti prediksi kurs.
- Jangan menjelaskan proyek sebagai hubungan langsung `kurs naik = harga naik`.
- Tekankan bahwa ini adalah simulasi edukatif tentang rantai dampak.
- Gunakan barang yang dekat dengan kehidupan sehari-hari.
- Jelaskan stokastik secara sederhana sebagai "ketidakpastian".
- Tampilkan hasil sebagai skenario, bukan ramalan pasti.
- Buat pembaca sadar bahwa dampak kurs bisa langsung dan tidak langsung.

Hubungan dengan tema pemodelan dan simulasi:

- Pemodelan: menyederhanakan sistem ekonomi nyata menjadi variabel kurs, sensitivitas barang, logistik, dan penyesuaian harga.
- Simulasi: menjalankan model selama beberapa hari untuk melihat kemungkinan perubahan harga.
- Stokastik: kurs dan biaya logistik diberi unsur acak.
- Distribusi probabilitas: perubahan kurs menggunakan distribusi normal.
- Monte Carlo: menjalankan banyak skenario untuk melihat rentang kemungkinan hasil.
- Analisis sensitivitas: mengubah parameter untuk melihat faktor yang paling berpengaruh.

Kalimat inti untuk laporan:

```text
Model ini tidak bertujuan meramalkan harga secara presisi, tetapi memberikan pemahaman tentang bagaimana ketidakpastian nilai tukar dapat merambat ke harga barang melalui rantai pasok.
```

Kalimat pengaman yang bisa dipakai di laporan dan presentasi:

```text
Pelemahan rupiah tidak otomatis membuat semua harga langsung naik. Dampaknya muncul melalui tekanan biaya pada rantai pasok, dan besarnya pengaruh bergantung pada sensitivitas barang, logistik, stok, serta kecepatan penyesuaian harga.
```

## 14. Rencana Eksekusi dan Pengerjaan

### Tahap 1 - Finalisasi Scope

Tentukan:

- Barang final yang digunakan.
- Durasi simulasi, misalnya 60 hari.
- Jumlah skenario Monte Carlo, misalnya 1000.
- Sumber data harga awal.
- Parameter awal sensitivitas barang.

Output tahap ini:

- Tabel barang dan parameter.
- Diagram konsep rantai pengaruh.

### Tahap 2 - Penyusunan Model

Kerjakan:

- Definisikan model kurs harian.
- Definisikan model harga barang.
- Definisikan delay penyesuaian harga.
- Definisikan keranjang belanja.
- Definisikan output metrik.

Output tahap ini:

- Rumus model.
- Pseudocode simulasi.
- Asumsi model.

### Tahap 3 - Implementasi Simulasi

Kerjakan:

- Buat fungsi simulasi kurs.
- Buat fungsi simulasi harga barang.
- Buat fungsi Monte Carlo.
- Buat grafik hasil.
- Validasi output dengan beberapa parameter sederhana.

Output tahap ini:

- Script Python awal.
- Grafik simulasi statis.
- Tabel hasil.

### Tahap 4 - Pembuatan App Interaktif

Kerjakan:

- Bangun app Streamlit.
- Tambahkan slider parameter.
- Tambahkan pilihan skenario.
- Tambahkan grafik interaktif.
- Tambahkan ringkasan hasil dalam bahasa sederhana.

Output tahap ini:

- Aplikasi interaktif lokal.
- Link deploy jika memungkinkan.

### Tahap 5 - Analisis Sensitivitas

Uji beberapa skenario:

- Rupiah stabil.
- Rupiah melemah pelan.
- Rupiah melemah cepat.
- Kurs sangat volatil.
- Biaya logistik rendah vs tinggi.
- Barang dengan sensitivitas rendah vs tinggi.

Output tahap ini:

- Perbandingan grafik.
- Tabel insight.
- Kesimpulan barang paling terdampak.

### Tahap 6 - Artikel Notion

Susun artikel:

- Latar belakang.
- Penjelasan model.
- Asumsi dan data.
- Hasil simulasi.
- Analisis sensitivitas.
- Insight untuk masyarakat umum.
- Kesimpulan.
- Link app.

Output tahap ini:

- Artikel Notion lengkap.
- PDF ekspor dari Notion.

### Tahap 7 - Publikasi Instagram

Kerjakan:

- Buat carousel.
- Buat caption.
- Tag anggota kelompok.
- Tambahkan link artikel di bio atau caption jika memungkinkan.
- Ambil screenshot bukti publikasi.

Output tahap ini:

- Post Instagram.
- Screenshot bukti publikasi.

## 15. Pseudocode Simulasi

```python
set initial_exchange_rate
set list_of_goods
set simulation_days
set n_simulations

for each simulation in n_simulations:
    exchange_rate[0] = initial_exchange_rate

    for each good:
        price[good][0] = base_price[good]

    for day in 1 to simulation_days:
        shock = random_normal(mu, sigma)
        exchange_rate[day] = exchange_rate[day - 1] * (1 + shock)

        kurs_change = (exchange_rate[day] - initial_exchange_rate) / initial_exchange_rate
        logistics_shock = random_normal(0, logistics_sigma)

        for each good:
            local_shock = random_normal(0, local_sigma[good])
            target_price = base_price[good] * (
                1
                + sensitivity[good] * kurs_change
                + logistics_shock
                + local_shock
            )

            price[good][day] = price[good][day - 1] + adjustment_speed[good] * (
                target_price - price[good][day - 1]
            )

    calculate basket_cost
    store final price increase

aggregate all simulations
show average, percentile, and probability of high increase
```

## 16. Analisis yang Harus Ada

Analisis minimal:

- Bagaimana harga berubah saat rupiah stabil vs melemah?
- Barang apa yang paling sensitif terhadap kurs?
- Bagaimana delay penyesuaian harga memengaruhi hasil?
- Bagaimana biaya logistik memperbesar dampak kurs?
- Dalam kondisi apa kurs naik tetapi sebagian harga belum langsung merespons?
- Dalam kondisi apa barang lokal ikut terdampak meskipun bukan barang impor langsung?
- Berapa peluang keranjang belanja naik lebih dari ambang tertentu?
- Apakah dampak ke barang lokal bisa muncul secara tidak langsung?

Analisis sensitivitas:

- Ubah `mu` untuk melihat efek tren pelemahan.
- Ubah `sigma` untuk melihat efek volatilitas kurs.
- Ubah `sensitivity_i` untuk melihat barang yang paling rentan.
- Ubah `adjustment_speed_i` untuk melihat efek stok dan delay harga.
- Ubah `logistics_sigma` untuk melihat efek ketidakpastian distribusi.
- Ubah `local_sigma_i` untuk melihat pengaruh ketidakpastian lokal non-kurs.

## 17. Batasan Proyek

Batasan yang perlu disebutkan:

- Model tidak memprediksi harga aktual di pasar.
- Sensitivitas barang bisa berupa asumsi jika data detail sulit ditemukan.
- Model tidak memasukkan kebijakan subsidi atau intervensi pemerintah.
- Model tidak memasukkan faktor musim panen, cuaca, dan permintaan hari besar.
- Simulasi hanya menunjukkan kemungkinan dampak berdasarkan asumsi.
- Kenaikan kurs dalam model tidak berarti semua harga harus naik secara identik pada waktu yang sama.

Batasan ini bukan kelemahan fatal. Justru penting untuk menunjukkan bahwa model adalah penyederhanaan dari realitas.

## 18. Strategi Artikel Notion

Struktur artikel yang direkomendasikan:

1. Judul dan identitas kelompok.
2. Hook: "Mengapa kurs dolar bisa memengaruhi harga barang di desa?"
3. Penjelasan singkat pemodelan dan simulasi.
4. Rantai pengaruh kurs.
5. Barang yang dipilih.
6. Model dan asumsi.
7. Hasil simulasi.
8. Analisis sensitivitas.
9. Insight untuk masyarakat umum.
10. Kesimpulan.
11. Link app dan referensi.
12. Screenshot publikasi media sosial.

Gaya penulisan:

- Gunakan bahasa sederhana.
- Hindari istilah ekonomi yang terlalu berat.
- Jika memakai istilah teknis, langsung beri contoh.
- Pakai analogi "harga tidak naik karena dolar saja, tetapi karena rantai biaya berubah".

## 19. Strategi Instagram agar Dipahami dalam 30 Detik

Tujuan Instagram:

- Membuat orang langsung paham bahwa kurs memengaruhi hidup sehari-hari.
- Membuat pembaca tertarik membuka artikel atau app.
- Menjelaskan ide tanpa harus membaca laporan panjang.

### 19.1 Format Carousel

Rekomendasi 7 slide:

| Slide | Isi |
|---|---|
| 1 | Hook besar: "Tidak beli dolar, tapi harga belanja bisa ikut naik. Kenapa?" |
| 2 | Visual sederhana: Rupiah melemah -> biaya impor naik |
| 3 | Rantai pengaruh: impor -> produksi -> distribusi -> harga pasar |
| 4 | Contoh barang: pupuk, pakan ternak, obat, minyak, elektronik |
| 5 | Cuplikan simulasi: harga barang berubah dalam 60 hari |
| 6 | Insight utama: barang dengan input impor lebih sensitif |
| 7 | Ajakan: coba simulasi dan baca artikel |

### 19.2 Aturan 30 Detik Pertama

Agar orang paham cepat:

- Slide pertama harus berisi pertanyaan yang dekat dengan kehidupan.
- Jangan mulai dengan definisi kurs.
- Gunakan contoh barang konkret.
- Pakai satu alur visual sederhana.
- Hindari grafik yang terlalu ramai.
- Tampilkan satu angka simulasi yang mudah diingat.

Contoh hook:

```text
Kamu tidak pernah beli dolar.
Tapi kenapa harga pupuk, obat, dan barang harian bisa ikut naik?
```

Contoh kalimat sederhana:

```text
Saat rupiah melemah, barang yang memakai bahan impor bisa menjadi lebih mahal.
Dampaknya bisa sampai ke petani, pedagang, dan pembeli harian.
```

### 19.3 Tips Visual

- Gunakan ikon sederhana: uang, kapal impor, gudang, toko, keranjang belanja.
- Gunakan warna berbeda untuk tingkat dampak:
  - hijau = rendah
  - kuning = sedang
  - merah = tinggi
- Gunakan panah besar untuk menunjukkan rantai sebab-akibat.
- Maksimal 1 ide utama per slide.
- Gunakan font besar dan kontras tinggi.
- Jangan memasukkan rumus di Instagram. Rumus cukup di artikel.

### 19.4 Caption Instagram

Draft caption:

```text
Kenapa pelemahan rupiah bisa terasa sampai ke harga kebutuhan sehari-hari?

Dalam proyek simulasi ini, kami mencoba menjelaskan rantai pengaruh kurs:
rupiah melemah -> biaya impor naik -> biaya produksi/distribusi berubah -> harga barang ikut terdampak.

Simulasi ini bukan ramalan harga, tetapi alat edukasi untuk memahami mengapa perubahan kurs bisa memengaruhi masyarakat umum, termasuk yang tidak pernah membeli dolar secara langsung.

Link artikel dan simulasi ada di bio.
```

Pastikan:

- Tag semua anggota kelompok.
- Sertakan screenshot post untuk PDF pengumpulan.
- Gunakan visual dari app agar postingan terlihat berbasis proyek nyata.

## 20. Pembagian Tugas Kelompok

Jika kelompok terdiri dari 3 orang:

| Anggota | Tanggung Jawab |
|---|---|
| Anggota 1 | Model, rumus, asumsi, dan analisis sensitivitas |
| Anggota 2 | Implementasi app Streamlit dan visualisasi |
| Anggota 3 | Artikel Notion, desain Instagram, dan presentasi |

Semua anggota tetap perlu memahami model utama agar presentasi tidak bergantung pada satu orang.

## 21. Kriteria Keberhasilan

Proyek dianggap berhasil jika:

- Ada model stokastik yang jelas.
- Distribusi probabilitas disebutkan dan dijelaskan.
- Simulasi bisa dijalankan secara interaktif.
- Pengguna bisa mengubah parameter dan melihat efeknya.
- Ada animasi atau visual dinamis.
- Artikel Notion menjelaskan masalah, model, asumsi, hasil, dan insight.
- Hasil simulasi dapat dipahami masyarakat umum.
- Post Instagram mampu menjelaskan inti proyek dalam waktu singkat.

## 22. Ringkasan Keputusan Desain

Keputusan utama proyek:

- Topik: dampak pelemahan rupiah ke harga kebutuhan sehari-hari.
- Audiens: masyarakat umum, termasuk warga desa.
- Model: stochastic daily simulation + Monte Carlo.
- Distribusi utama: normal distribution untuk shock kurs, biaya logistik, dan faktor lokal.
- Output utama: app interaktif, artikel Notion, dan Instagram carousel.
- Fokus edukasi: mekanisme transmisi biaya melalui rantai pasok, bukan relasi langsung kurs ke harga dan bukan prediksi harga resmi.
- Barang utama: beras, minyak goreng, gula, pupuk, pakan ternak, obat, dan elektronik kecil.

## 23. Catatan untuk AI Agent

Jika dokumen ini digunakan sebagai konteks AI agent, ikuti prinsip berikut:

- Jangan mengubah topik menjadi prediksi ekonomi nasional.
- Jangan menyederhanakan model menjadi `kurs naik = harga naik`.
- Jaga fokus pada edukasi masyarakat umum.
- Prioritaskan simulasi yang sederhana, transparan, dan mudah dijelaskan.
- Gunakan bahasa Indonesia yang jelas.
- Hindari klaim faktual yang tidak didukung data.
- Jika data tidak tersedia, gunakan asumsi eksplisit dan beri label sebagai asumsi.
- Pastikan app memiliki parameter interaktif real-time.
- Pastikan hasil akhir mencakup simulasi stokastik, visualisasi, analisis sensitivitas, dan insight.
- Jangan membuat model terlalu kompleks sampai sulit dijelaskan di kelas.

## 24. Versi Singkat Ide

Proyek ini membuat simulasi interaktif untuk menunjukkan bagaimana pelemahan rupiah terhadap dolar dapat merambat ke harga kebutuhan sehari-hari. Kurs dimodelkan sebagai proses acak harian. Setiap barang memiliki sensitivitas berbeda terhadap kurs, biaya logistik, dan keterlambatan penyesuaian harga. Dengan Monte Carlo, simulasi dijalankan berkali-kali untuk melihat rentang kemungkinan kenaikan harga. Hasilnya digunakan untuk mengedukasi masyarakat bahwa dampak kurs dapat terasa bahkan oleh orang yang tidak pernah membeli dolar secara langsung.
