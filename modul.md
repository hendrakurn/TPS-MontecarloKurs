# TIF212247 — Simulation & Modelling
## Materi Post-Midterm: Week 9–11
**Departemen Teknik Elektro & Teknologi Informasi — Universitas Gadjah Mada**
*Syukron Abu Ishaq Alfarozi, S.T., Ph.D.*

---

# WEEK 9: Interaction Models — Predator-Prey (Lotka-Volterra)

## 1. Review: Model Classifications

| Dimensi | Jenis | Keterangan |
|---|---|---|
| Deterministic vs Stochastic | Deterministic | Input sama → output sama |
| | Stochastic | Melibatkan randomness |
| Static vs Dynamic | Static | Tidak bergantung waktu |
| | Dynamic | State berubah terhadap waktu |
| Continuous vs Discrete | Continuous | ODE, waktu bernilai real |
| | Discrete | Difference equations |

> **Model hari ini: Deterministic, Dynamic, Continuous** — dua ODE tergabung yang menggambarkan evolusi dua populasi terhadap waktu.

## 2. Review: Metode Numerik ODE

Bentuk umum ODE:

$$\frac{dy}{dt} = f(t, y), \quad y(t_0) = y_0$$

**Metode yang telah dipelajari:**

- **Euler's Method (orde 1):** sederhana, kurang akurat
$$y_{n+1} = y_n + h \cdot f(t_n, y_n)$$

- **Runge-Kutta 2 (RK2):** akurasi menengah
- **Runge-Kutta 4 (RK4):** akurasi tinggi, paling umum digunakan
$$y_{n+1} = y_n + \frac{h}{6}(k_1 + 2k_2 + 2k_3 + k_4)$$

**Tool Python:** `scipy.integrate.odeint` atau `solve_ivp` — menggunakan metode RK adaptif otomatis.

## 3. Review: Model Pertumbuhan (System Dynamics)

**Pertumbuhan Eksponensial (tak terbatas):**
$$\frac{dN}{dt} = rN \implies N(t) = N_0 e^{rt}$$

**Pertumbuhan Logistik (terbatas):**
$$\frac{dN}{dt} = rN\left(1 - \frac{N}{K}\right)$$

- $K$ = carrying capacity — populasi akan stabil di nilai $K$

**Twist hari ini:** Apa yang terjadi jika *dua populasi* saling berinteraksi? Pertumbuhan satu bergantung pada yang lain!

## 4. Tipe Interaksi Biologis

| Interaksi | Contoh | Spesies A | Spesies B |
|---|---|---|---|
| Predation | Wolf–Rabbit | + | − |
| Competition | Dua spesies tanaman | − | − |
| Mutualism | Bee–Flower | + | + |
| Commensalism | Remora–Shark | + | 0 |
| Parasitism | Tapeworm–Host | + | − |

**Fokus hari ini: Predation** — satu spesies (predator) diuntungkan dengan cara mengonsumsi spesies lain (prey).

*Contoh klasik:* Lynx & Snowshoe Hare (data Hudson Bay Kanada, 1845–1935)

**Mengapa dimodelkan?** Memahami osilasi predator-prey membantu dalam: manajemen satwa liar, kuota perikanan, pengendalian penyakit, dan konservasi ekosistem.

## 5. Model Lotka-Volterra

### Asumsi:
- Prey ($x$) tumbuh secara eksponensial tanpa predator
- Predator ($y$) hanya bertahan hidup dengan memakan prey
- Pertemuan antara prey dan predator proporsional dengan $x \cdot y$
- Tidak ada struktur spasial maupun struktur usia

### Variabel State:
- $x(t)$ — ukuran populasi prey
- $y(t)$ — ukuran populasi predator

### Persamaan Lotka-Volterra:

$$\frac{dx}{dt} = \alpha x - \beta xy$$

$$\frac{dy}{dt} = \delta xy - \gamma y$$

| Parameter | Makna Biologis |
|---|---|
| $\alpha$ | Laju kelahiran prey |
| $\beta$ | Laju predasi |
| $\delta$ | Pertumbuhan predator per prey yang dimakan |
| $\gamma$ | Laju kematian predator |

### Interpretasi Setiap Term:

**Prey:** $\frac{dx}{dt} = \alpha x - \beta xy$
- $+\alpha x$: prey tumbuh secara eksponensial (tanpa predator)
- $-\beta xy$: prey berkurang karena predasi; laju $\propto$ kedua populasi

**Predator:** $\frac{dy}{dt} = \delta xy - \gamma y$
- $+\delta xy$: predator mendapat keuntungan dari memakan prey
- $-\gamma y$: predator mati dengan laju kematian alami $\gamma$

> **Key Insight: Coupling** — Kedua persamaan saling tergabung (coupled); $x$ dan $y$ saling mempengaruhi. Hal ini menghasilkan perilaku osilasi yang tidak akan muncul jika hanya satu populasi.

## 6. Dari ODE ke Iterasi (Bentuk Δ)

**Step 1 — Tulis ulang sebagai perubahan per langkah $\Delta t$:**

$$\Delta x \approx (\alpha x - \beta xy)\,\Delta t$$
$$\Delta y \approx (\delta xy - \gamma y)\,\Delta t$$

**Step 2 — Aturan update Euler:**

$$x_{n+1} = x_n + (\alpha x_n - \beta x_n y_n)\,\Delta t$$
$$y_{n+1} = y_n + (\delta x_n y_n - \gamma y_n)\,\Delta t$$

**Step 3 — Loop iterasi Python:**
```python
for n in range(steps):
    dx = (a*x - b*x*y) * dt
    dy = (d*x*y - g*y) * dt
    x = x + dx  # prey
    y = y + dy  # predator
    X.append(x); Y.append(y)
```

> **Mengapa pakai scipy?** Euler manual mengakumulasi error seiring waktu. `odeint`/`solve_ivp` menggunakan RK adaptif — menyesuaikan $\Delta t$ secara otomatis untuk akurasi.

## 7. Titik Kesetimbangan (Equilibrium Points)

Cari kesetimbangan dengan menetapkan $\frac{dx}{dt} = 0$ dan $\frac{dy}{dt} = 0$:

**Trivial Equilibrium: $(0, 0)$**
- Kedua populasi punah
- Tidak stabil — populasi kecil apapun akan tumbuh (jika $\alpha > 0$)

**Non-trivial Equilibrium: $(x^*, y^*)$**

$$x^* = \frac{\gamma}{\delta}, \qquad y^* = \frac{\alpha}{\beta}$$

- Kedua populasi koeksistensi dalam keseimbangan
- Gangguan kecil menghasilkan orbit mengelilingi titik ini

## 8. Analisis Phase Plane

**Null-clines (di mana laju = 0):**
- Prey null-cline ($dx/dt = 0$): $y = \alpha/\beta$ (horizontal)
- Predator null-cline ($dy/dt = 0$): $x = \gamma/\delta$ (vertikal)

**Phase portrait menunjukkan:**
- Orbit tertutup mengelilingi kesetimbangan non-trivial
- Solusi bersifat **periodik** — tidak pernah spiral ke dalam atau ke luar
- Setiap orbit = kondisi awal berbeda $(x_0, y_0)$

**Siklus biologis:**
1. Prey melimpah → predator berkembang
2. Predasi tinggi → prey menurun
3. Prey langka → predator kelaparan
4. Predator sedikit → prey pulih → dst.

## 9. Solusi Time-Series

**Output time-series yang khas:**
- Kedua populasi berosilasi dengan periode yang sama
- Terdapat **phase lag**: puncak predator mengikuti puncak prey
- Amplitudo bergantung pada kondisi awal

## 10. Analisis Parameter

| Parameter | Makna Biologis | Jika Naik → | Kesetimbangan |
|---|---|---|---|
| $\alpha$ | Laju kelahiran prey | Osilasi prey lebih besar | $y^* = \alpha/\beta$ **naik** |
| $\beta$ | Laju predasi | Prey lebih tertekan | $y^* = \alpha/\beta$ **turun** |
| $\delta$ | Efisiensi predator | Predator bertahan lebih lama | $x^* = \gamma/\delta$ **turun** |
| $\gamma$ | Laju kematian predator | Predator menurun lebih cepat | $x^* = \gamma/\delta$ **naik** |

### Paradoks Perikanan Volterra
Selama WWI, aktivitas perikanan berkurang. Yang diharapkan: lebih banyak ikan. Yang diamati: **lebih banyak hiu!**

Penjelasan LV: mengurangi predasi ($\downarrow \beta$) menaikkan $y^*$.

### Keterbatasan Model:
- Tidak ada carrying capacity untuk prey
- Tidak ada struktur usia/jenis kelamin
- Mengasumsikan pencampuran sempurna (perfect mixing)
- Sensitif terhadap kondisi awal

## 11. Implementasi Python dengan scipy

```python
import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt

def lotka_volterra(y, t, a, b, d, g):
    x, y_ = y
    dxdt = a*x - b*x*y_
    dydt = d*x*y_ - g*y_
    return [dxdt, dydt]

# Parameter
a, b, d, g = 1.0, 0.1, 0.075, 1.5
y0 = [10, 5]  # kondisi awal [prey, predator]
t = np.linspace(0, 50, 1000)

# Selesaikan ODE
sol = odeint(lotka_volterra, y0, t, args=(a, b, d, g))

# Plot time series
plt.plot(t, sol[:, 0], label='Prey')
plt.plot(t, sol[:, 1], label='Predator')
plt.legend(); plt.show()

# Plot phase portrait
plt.plot(sol[:, 0], sol[:, 1])
plt.xlabel('Prey x'); plt.ylabel('Predator y')
plt.show()
```

## 12. Lab Assignment Week 9

**Tugas:** Implementasi Lotka-Volterra di Python; lakukan parameter study.

**Deliverables:**
1. Time-series: prey & predator vs. waktu (beri label sumbu & legenda)
2. Phase portrait: trajektori dengan kesetimbangan $(x^*, y^*)$ ditandai
3. Parameter sweep: ≥3 set, bandingkan amplitudo osilasi

**Set Parameter yang Disarankan:**

| Set | $\alpha$ | $\beta$ | $\delta$ | $\gamma$ |
|---|---|---|---|---|
| 1 | 1.0 | 0.10 | 0.075 | 1.5 |
| 2 | 0.5 | 0.10 | 0.075 | 1.5 |
| 3 | 1.0 | 0.05 | 0.075 | 1.5 |

**Pertanyaan Analisis:**
- Bagaimana mengurangi $\alpha$ mempengaruhi populasi predator?
- Apa yang terjadi pada $x^* = \gamma/\delta$ jika $\delta$ digandakan?
- Tambahkan term perburuan $-H$ pada persamaan prey — apa yang berubah?
- Hubungkan temuanmu dengan paradoks perikanan Volterra.

**Pengumpulan:** Jupyter Notebook (.ipynb) dikonversi ke PDF, sebelum Week 10.

---

## Ringkasan Week 9

**Persamaan Inti:**

$$\frac{dx}{dt} = \alpha x - \beta xy, \qquad \frac{dy}{dt} = \delta xy - \gamma y$$

$$\text{Kesetimbangan: } (x^*, y^*) = \left(\frac{\gamma}{\delta},\, \frac{\alpha}{\beta}\right)$$

---

---

# WEEK 10: Stochastic Models & Monte Carlo Methods

## 1. Deterministic vs. Stochastic Models

| | Deterministic | Stochastic |
|---|---|---|
| Randomness | Tidak ada | Ada |
| Input sama → | Output sama persis | Berbagai kemungkinan output |
| Contoh | Newton's Laws, Lotka-Volterra | Difusi partikel, pasar saham, mutasi genetik |
| Keunggulan | Sistem makro-level di mana rata-rata mendominasi | Sistem mikro-level dengan ketidakpastian inheren |

**Mengapa pakai Stochastic Models?** Fenomena dunia nyata sering melibatkan variabel yang tidak dapat diprediksi. Model stokastik membantu memahami **distribusi** hasil yang mungkin dan memperkirakan **probabilitas** daripada kepastian.

## 2. Randomness dalam Komputer

### True Random vs. Pseudo-Random

- **True Random:** Berdasarkan fenomena fisik (peluruhan radioaktif, kebisingan atmosfer)
- **Pseudo-Random (PRNG):** Algoritma yang menghasilkan urutan angka yang *tampak* acak

### Seeds
PRNG dimulai dengan **seed**. Seed yang sama → urutan angka yang sama. Penting untuk *reproducible research*!

```python
import numpy as np
np.random.seed(42)         # Set seed untuk reproduktibilitas

u = np.random.rand()           # Uniform [0.0, 1.0)
i = np.random.randint(1, 7)    # Integer dalam [1, 6] (dadu)
n = np.random.randn()          # Distribusi Normal (mean=0, std=1)
```

## 3. Linear Congruential Generator (LCG)

Salah satu algoritma PRNG tertua dan paling terkenal (Lehmer, 1951).

**Formula:**
$$X_{n+1} = (aX_n + c) \pmod{m}$$

| Parameter | Keterangan |
|---|---|
| $X_0$ | Seed (nilai awal) |
| $a$ | Multiplier ($0 < a < m$) |
| $c$ | Increment ($0 \leq c < m$) |
| $m$ | Modulus ($m > 0$) |

**Menghasilkan Uniform [0,1):** Bagi dengan $m$: $U_n = X_n / m$

### Contoh Perhitungan LCG
Parameter: $m=11$, $a=3$, $c=2$, seed $X_0=5$

| Step | Perhitungan | $X_n$ | $U_n$ |
|---|---|---|---|
| 1 | $(3 \times 5 + 2) \mod 11 = 17 \mod 11$ | 6 | 0.545 |
| 2 | $(3 \times 6 + 2) \mod 11 = 20 \mod 11$ | 9 | 0.818 |
| 3 | $(3 \times 9 + 2) \mod 11 = 29 \mod 11$ | 7 | 0.636 |
| 4 | $(3 \times 7 + 2) \mod 11 = 23 \mod 11$ | 1 | 0.091 |
| 5 | $(3 \times 1 + 2) \mod 11 = 5 \mod 11$ | **5** | — |

Urutan kembali ke seed → **periode = 5**.

> **Peringatan:** LCG cepat dan hemat memori, tetapi **tidak aman secara kriptografis**. Dapat menunjukkan korelasi serial (pola) di dimensi lebih tinggi.

## 4. Metode Inverse Transform

### Distribusi Diskrit
1. Bangkitkan uniform $U \sim [0,1)$
2. Temukan $i$ terkecil sehingga $U \leq \sum_{j=1}^{i} p_j$
3. Kembalikan $x_i$

*Contoh (lempar koin):* jika $U < 0.5$, Heads; jika tidak, Tails.

### Distribusi Kontinu
1. Bangkitkan uniform $U \sim [0,1)$
2. Hitung $X = F^{-1}(U)$
3. Kembalikan $X$

### Prinsip Inverse Transform
Jika $X$ memiliki CDF $F(x)$, maka variabel acak $U = F(X)$ memiliki distribusi uniform pada $[0,1]$. Membalikkannya memberikan $X = F^{-1}(U)$.

**Bukti:**
$$P(X \leq x) = P(F^{-1}(U) \leq x) = P(U \leq F(x)) = F(x) \quad \square$$

## 5. Distribusi Eksponensial & Normal

### Distribusi Eksponensial
Memodelkan waktu antar kejadian independen.

$$\text{PDF: } f(x) = \lambda e^{-\lambda x} \quad (x \geq 0)$$
$$\text{CDF: } F(x) = 1 - e^{-\lambda x}$$

**Formula Inverse Transform:**
$$X = -\frac{1}{\lambda} \ln(1-U) \approx -\frac{1}{\lambda} \ln(U)$$

### Distribusi Normal
CDF normal tidak memiliki invers closed-form!

**Box-Muller Transform (1958):** Bangkitkan dua variabel normal standar independen $Z_1, Z_2 \sim N(0,1)$ dari dua uniform $U_1, U_2 \sim (0,1]$:

$$Z_1 = \sqrt{-2 \ln U_1} \cos(2\pi U_2)$$
$$Z_2 = \sqrt{-2 \ln U_1} \sin(2\pi U_2)$$

**Untuk menggeser ke $N(\mu, \sigma^2)$:** $X = \mu + \sigma Z$

### Contoh Box-Muller
Goal: Bangkitkan dari $N(\mu=10, \sigma=2)$. Dengan $U_1=0.1353$, $U_2=0.125$:

$$Z_1 = \sqrt{-2\ln(0.1353)} \cdot \cos(2\pi \times 0.125) = \sqrt{4} \cdot \frac{\sqrt{2}}{2} = 1.414$$

$$X = 10 + 2(1.414) = 12.828$$

```python
import numpy as np
N = 10000
U1 = np.random.uniform(0, 1, N)
U2 = np.random.uniform(0, 1, N)

R = np.sqrt(-2 * np.log(U1))
Theta = 2 * np.pi * U2
Z1 = R * np.cos(Theta)
Z2 = R * np.sin(Theta)
Z = np.concatenate((Z1, Z2))  # 2N sampel normal standar
```

## 6. Metode Acceptance-Rejection

Digunakan ketika CDF $F(x)$ sulit diinvers secara analitik (von Neumann, 1951).

**Algoritma:** Distribusi target $f(x)$ pada interval $[a,b]$, dengan nilai maksimum $M$:

1. Bangkitkan $X_{prop} \sim \text{Uniform}(a,b)$
2. Bangkitkan $Y_{prop} \sim \text{Uniform}(0,M)$
3. Jika $Y_{prop} \leq f(X_{prop})$: **Accept**, kembalikan $X = X_{prop}$
4. Jika tidak: **Reject** dan ulangi dari step 1

**Efisiensi:** Probabilitas penerimaan = luas area di bawah $f(x)$ / luas bounding box. Pilih $M$ sedekat mungkin dengan maksimum $f(x)$.

### Contoh: Target $f(x) = 2x$ pada $[0,1]$, $M=2$

| Iterasi | $X_{prop}$ | $Y_{prop}$ | $Y_{prop} \leq 2X_{prop}$? | Hasil |
|---|---|---|---|---|
| 1 | 0.3 | 1.6 | $1.6 \leq 0.6$? **Tidak** | Reject |
| 2 | 0.7 | 0.4 | $0.4 \leq 1.4$? **Ya** | **Accept** → $X=0.7$ |

## 7. Metode Monte Carlo

**Definisi:** Kelas luas algoritma komputasi yang mengandalkan **sampling acak berulang** untuk memperoleh hasil numerik.

**Dinamai dari:** Kasino Monte Carlo di Monaco.

**Kegunaan:** Optimisasi, integrasi numerik, sampling dari distribusi probabilitas.

**Core Idea:**
1. Definisikan domain input yang mungkin
2. Bangkitkan input secara acak dari distribusi probabilitas
3. Lakukan komputasi deterministik pada input
4. Agregasikan hasilnya

### Contoh Klasik: Estimasi π

- Persegi sisi $2r$ → area $= 4r^2$
- Lingkaran jari-jari $r$ → area $= \pi r^2$
- Rasio: $\frac{\text{Lingkaran}}{\text{Persegi}} = \frac{\pi}{4}$

**Algoritma:**
1. Bangkitkan titik acak $(x,y)$ dalam $[-r,r] \times [-r,r]$
2. Cek apakah titik berada di dalam lingkaran: $x^2 + y^2 \leq r^2$
3. Ulangi $N$ kali
4. $\pi \approx 4 \times \frac{\text{Titik dalam lingkaran}}{N}$

```python
import numpy as np
N = 100000
inside = 0
for i in range(N):
    x = np.random.uniform(-1, 1)
    y = np.random.uniform(-1, 1)
    if x**2 + y**2 <= 1.0:
        inside += 1
pi_estimate = 4 * inside / N
print(f"Estimasi π: {pi_estimate}")
```

> **Hukum Bilangan Besar:** Ketika $N \to \infty$, estimasi konvergen ke nilai sebenarnya. Error menurun proporsional dengan $1/\sqrt{N}$.

## 8. Confidence dalam Simulasi Monte Carlo

**Hukum $1/\sqrt{N}$:**
$$\text{Error} \propto \frac{\sigma}{\sqrt{N}}$$

- Untuk mengurangi error setengahnya → butuh **4× lebih banyak** simulasi
- Untuk 1 digit desimal lebih presisi (error 10× lebih kecil) → butuh **100× lebih banyak** simulasi

**Confidence Interval 95%:**
$$\text{Hasil} = \hat{I} \pm 1.96 \frac{\sigma}{\sqrt{N}}$$

**Mengapa Monte Carlo?** Unggul untuk masalah berdimensi tinggi (seperti integral 10D di fisika atau keuangan) di mana metode berbasis grid menjadi tidak mungkin secara komputasi (**Curse of Dimensionality**).

## 9. Random Walk (Drunkard's Walk)

**Konsep:** Objek matematis yang menggambarkan jalur yang terdiri dari langkah-langkah acak yang berurutan.

**1D Random Walk (paling sederhana):**
- Mulai dari $x = 0$
- Setiap langkah: gerak kiri $(-1)$ dengan probabilitas $p$, atau kanan $(+1)$ dengan prob $1-p$
- Biasanya $p = 0.5$ (unbiased)

**Jarak yang Diharapkan** setelah $N$ langkah (unbiased):
- Posisi yang diharapkan: $\langle x \rangle = 0$
- Jarak RMS: $\sqrt{\langle x^2 \rangle} = \sqrt{N}$

**Aplikasi:**
- Gerak Brownian (fisika)
- Fluktuasi harga saham (keuangan)
- Genetic drift (biologi)
- PageRank Algorithm (jaringan)
- Stochastic Gradient Descent (machine learning)

### 2D Random Walk di Python

```python
import numpy as np
import matplotlib.pyplot as plt

N_steps = 1000
x, y = [0], [0]

for _ in range(N_steps):
    direction = np.random.randint(1, 5)
    if direction == 1:    # Kanan
        x.append(x[-1] + 1); y.append(y[-1])
    elif direction == 2:  # Kiri
        x.append(x[-1] - 1); y.append(y[-1])
    elif direction == 3:  # Atas
        x.append(x[-1]); y.append(y[-1] + 1)
    elif direction == 4:  # Bawah
        x.append(x[-1]); y.append(y[-1] - 1)

plt.plot(x, y)
plt.title("2D Random Walk")
plt.show()
```

## 10. Lab Assignment Week 10

**Task A: Monte Carlo π**
Estimasi $\pi$ menggunakan metode Monte Carlo untuk $N \in \{10^2, 10^3, 10^4, 10^5\}$.
*Deliverable:* Plot estimasi $\pi$ vs $N$ (skala log di sumbu-x) dan tunjukkan konvergensi ke nilai $\pi$ sebenarnya.

**Task B: Random Walk**
Simulasikan 50 random walker 2D independen, masing-masing mengambil $N=1000$ langkah dari $(0,0)$.
*Deliverable:* Plot semua 50 jalur dalam satu grafik (gunakan alpha rendah). Hitung dan cetak jarak akhir rata-rata dari origin.

**Pertanyaan Analisis:**
- Dalam Task A, bagaimana error $|\pi_{est} - \pi|$ berubah seiring $N$ meningkat? Apakah sesuai laju teoritis $1/\sqrt{N}$?
- Dalam Task B, apakah jarak akhir rata-rata mendekati $\sqrt{1000} \approx 31.6$?
- Jika kamu mengubah probabilitas dalam random walk (mis. 60% peluang ke kanan), apa yang terjadi? Ini disebut **biased random walk**.

**Pengumpulan:** Jupyter Notebook (.ipynb) dikonversi ke PDF, sebelum Week 11.

---

## Ringkasan Week 10

**Konsep Inti:**
- **Monte Carlo:** Gunakan randomness untuk memecahkan masalah deterministik
- **Konvergensi:** Akurasi meningkat dengan $\sqrt{N}$ sampel
- **Random Walk:** Memodelkan difusi dan trajektori stokastik

---

---

# WEEK 11: Data-Driven Models — Linear & Nonlinear Regression

## 1. Mechanistic vs. Empirical Models

| | Mechanistic (First-Principles) | Empirical (Data-Driven) |
|---|---|---|
| Dasar | Teori atau hukum fisika (mis. $F=ma$, Lotka-Volterra) | Data observasi (mis. data penjualan historis) |
| Transparansi | White-box — kita tahu cara kerja internal | Black-box — tidak perlu tahu cara kerja internal |
| Keunggulan | Menjelaskan **mengapa** sesuatu terjadi | Memprediksi **apa** yang akan terjadi |
| Kelemahan | Sulit dibangun jika sistem terlalu kompleks | Rawan gagal di luar data observasi (extrapolation) |

**Kapan pakai Data-Driven Models?** Ketika teori yang mendasari tidak diketahui atau terlalu kompleks, tetapi kita memiliki data historis yang melimpah. Kita mencari pola untuk memetakan input ($X$) ke output ($Y$).

> **Penting:** Data-driven models mempelajari *korelasi*, bukan *kausalitas*. Jika sensor selalu gagal tepat sebelum mesin rusak, AI mungkin mengira sensor *menyebabkan* kerusakan.

## 2. Simple Linear Regression

**Tujuan:** Temukan garis lurus terbaik melalui sekumpulan titik data $(x_i, y_i)$.

**Persamaan:**
$$y = mx + c$$

- $m$: Slope (laju perubahan)
- $c$: Intercept (nilai ketika $x = 0$)

**Metode: Ordinary Least Squares (OLS)**

Minimumkan jumlah kuadrat selisih (residual) antara nilai $y$ yang diamati dan nilai $\hat{y}$ yang diprediksi:

$$\text{Minimumkan } S = \sum_{i=1}^{n}(y_i - \hat{y}_i)^2$$

> Kita menggunakan error kuadrat karena memberikan penalti lebih berat pada error besar dan membuat matematikanya dapat didiferensiasi.

## 3. Evaluasi Kualitas Model: R² dan Residuals

### Koefisien Determinasi (R²)

Mengukur proporsi variansi dalam variabel dependen ($y$) yang dapat diprediksi dari variabel independen ($x$).

$$R^2 = 1 - \frac{\text{Sum of Squared Residuals (SSR)}}{\text{Total Sum of Squares (SST)}}$$

- $R^2 \approx 1$: Fit sempurna (model menjelaskan semua variansi)
- $R^2 \approx 0$: Fit buruk (model tidak menjelaskan apa-apa)

### Residual Plot
Residual harus tersebar secara **acak** di sekitar 0. Jika ada pola (mis. kurva atau variansi yang meningkat), model linear kemungkinan salah!

## 4. Bahaya Statistik Buta: Anscombe's Quartet

Empat dataset memiliki statistik ringkasan yang **persis sama**:
- Mean $x$: 9.0, Variansi $x$: 11.0
- Mean $y$: 7.50, Variansi $y$: 4.12
- Korelasi: 0.816
- Garis regresi: $y = 0.5x + 3.0$, $R^2 = 0.67$

Namun visualisasinya sangat berbeda:
- **Dataset I:** Cocok untuk regresi linear
- **Dataset II:** Non-linear (kurva parabola)
- **Dataset III:** Dirusak oleh satu outlier
- **Dataset IV:** Hanya satu titik yang menarik garis

> **Pelajaran: Selalu plot datamu!**

## 5. Overfitting & Bias-Variance Tradeoff

### Overfitting
Polinomial derajat $N-1$ akan selalu melewati $N$ titik dengan sempurna, tetapi akan berosilasi liar di antara dan melampaui titik-titik tersebut.

> **Ingat: Menghafal masa lalu ≠ memprediksi masa depan!**

### Bias (Underfitting)
Error yang disebabkan oleh pendekatan masalah yang kompleks dengan model yang terlalu sederhana.
- **High Bias:** Model terlalu menyederhanakan → error tinggi pada data training DAN test

### Variance (Overfitting)
Error yang disebabkan oleh model yang terlalu sensitif terhadap fluktuasi kecil (noise) dalam data training.
- **High Variance:** Model menghafal noise → error training sangat rendah, error test sangat tinggi

### The Tradeoff
Seiring kompleksitas model meningkat, **Bias turun** (fit lebih baik ke data training) tetapi **Variance naik** (generalisasi lebih buruk ke data baru). Tujuannya menemukan "sweet spot" di tengah!

## 6. Model Nonlinear & Linearisasi

### Mengapa Nonlinear?
Banyak fenomena dunia nyata tidak tumbuh secara linear:
- Pertumbuhan populasi (Eksponensial)
- Penyebaran penyakit (Logistik/Sigmoid)
- Laju metabolisme (Power Law)

### Dua Pendekatan:
1. **Data Transformation (Linearisasi):** Terapkan operasi matematika (mis. logaritma) untuk mengubah data menjadi garis lurus, lalu gunakan OLS
2. **Direct Nonlinear Optimization:** Gunakan algoritma iteratif (mis. Levenberg-Marquardt) untuk fit kurva langsung ke data (`scipy.optimize.curve_fit`)

## 7. Model Eksponensial & Linearisasi

**Model Eksponensial:** $y = ae^{bx}$

Digunakan untuk pertumbuhan tak terbatas (mis. populasi bakteri awal, bunga majemuk).

**Linearisasi via Logaritma:**

$$\ln(y) = \ln(a) + bx$$

Ini adalah persamaan garis lurus: $Y = C + mX$ di mana:
- $Y = \ln(y)$, $X = x$
- $C = \ln(a)$ (Intercept), $m = b$ (Slope)

**Mengapa ditransformasi?** Plotting data di skala log adalah cara cepat untuk memverifikasi secara visual apakah hubungan bersifat eksponensial (akan terlihat lurus).

## 8. Model Power Law

**Model Power Law:** $y = ax^b$

Sangat umum di alam dan teknik (fraktal, Hukum Kleiber, prinsip Pareto).

**Linearisasi via Log-Log:**

$$\log(y) = \log(a) + b\log(x)$$

Garis lurus: $Y = C + mX$ di mana:
- $Y = \log(y)$, $X = \log(x)$
- $C = \log(a)$, $m = b$

**Mengidentifikasi Power Law:** Jika kamu plot kedua sumbu X dan Y pada skala logaritmik (log-log plot) dan data membentuk garis lurus, hubungannya adalah Power Law. Kemiringan garis adalah eksponen $b$.

## 9. Pertumbuhan Sigmoid (Logistik)

**Fungsi Logistik:**
$$y = \frac{L}{1 + e^{-k(x-x_0)}}$$

Memodelkan pertumbuhan terbatas, di mana entitas tumbuh cepat tetapi akhirnya mencapai "carrying capacity".

**Parameter:**
- $L$: Carrying capacity
- $k$: Kecuraman kurva (laju pertumbuhan)
- $x_0$: Titik tengah (inflection point)

**Kasus Penggunaan:** Penyebaran penyakit, dinamika populasi, adopsi teknologi.

**Fitting:** Biasanya di-fit langsung menggunakan `scipy.optimize.curve_fit` di Python.

## 10. Memilih Model yang Tepat

**Panduan Pemilihan:**
1. **Visual Inspection:** Apakah bentuk kurva masuk akal untuk data?
2. **Domain Knowledge:** Jika biologi menentukan pertumbuhan harus melandai, pilih Logistic, meskipun Polynomial lebih fit untuk data awal
3. **Residual Analysis:** Cek apakah residual acak
4. **Metrics:** Bandingkan $R^2$ dan RMSE pada dataset **test** yang terpisah untuk menghindari overfitting

## 11. Evaluasi Model: Out-of-Sample Testing

**Masalah dengan $R^2$:** Jika kita mengukur performa pada data yang sama yang digunakan untuk melatih model, model yang sangat kompleks akan terlihat sempurna ($R^2 \approx 1$).

**Solusi: Data Splitting**
Bagi dataset menjadi dua set yang terpisah:
- **Training Data (~70-80%):** Digunakan untuk fit parameter model
- **Test Data (~20-30%):** Dipegang! Digunakan **hanya sekali** untuk evaluasi performa

**Mengukur Overfitting:**
Plot Error (mis. RMSE) untuk data Train dan Test seiring kompleksitas model meningkat:
- **Train Error** terus menurun
- **Test Error** menurun awalnya, lalu **melonjak** saat overfitting dimulai!

> **Tujuan:** Pilih kompleksitas model yang meminimalkan **Test Error**, bukan Train Error!

## 12. Menambahkan Randomness: Monte Carlo + Regression

Jika parameter regresi (slope dan intercept) memiliki ketidakpastian, kita dapat menggunakan Monte Carlo:

- Daripada mengandalkan satu fit "terbaik", simulasikan ribuan kombinasi parameter yang mungkin dari distribusi probabilitasnya
- Plot 1.000 garis regresi yang disimulasikan → capture ketidakpastian model secara visual

Kita bergerak dari: *"Nilai yang diprediksi adalah tepat 50."*
Menjadi: *"Kita 95% yakin nilainya akan jatuh antara 45 dan 55."*

## 13. Model Data-Driven Lanjutan

| Model | Deskripsi | Contoh Aplikasi |
|---|---|---|
| **Machine Learning (ML)** | Algoritma seperti Random Forests, SVM untuk data non-linear berdimensi tinggi | Deteksi fraud, rekomendasi |
| **Deep Learning (DL)** | Neural Networks berlapis banyak untuk data tidak terstruktur yang kompleks | Pengenalan gambar, LLM (ChatGPT) |
| **Reinforcement Learning (RL)** | Agen belajar membuat keputusan dengan memaksimalkan reward | AlphaGo, kontrol robotik |

> **The Catch:** Model-model canggih ini sangat powerful tetapi sering bertindak sebagai "Black Box". Membutuhkan data dan komputasi masif, dan interpretasi internalnya sulit.

---

## Ringkasan Week 11

**Konsep Inti:**
- Model data-driven memetakan input ke output tanpa memerlukan teori yang mendasari
- **Selalu plot datamu** (Anscombe's Quartet!)
- Waspada overfitting: Model yang lebih kompleks tidak selalu lebih baik
- Evaluasi performa pada data **test** yang terpisah, bukan data training

---

---

# QUICK REFERENCE: Rumus-Rumus Penting

## Week 9 — Lotka-Volterra

$$\frac{dx}{dt} = \alpha x - \beta xy \qquad \frac{dy}{dt} = \delta xy - \gamma y$$

$$x^* = \frac{\gamma}{\delta}, \quad y^* = \frac{\alpha}{\beta}$$

## Week 10 — Stochastic & Monte Carlo

$$X_{n+1} = (aX_n + c) \pmod{m} \quad \text{(LCG)}$$

$$X = -\frac{1}{\lambda}\ln(U) \quad \text{(Eksponen. dari Uniform)}$$

$$Z_1 = \sqrt{-2\ln U_1}\cos(2\pi U_2) \quad \text{(Box-Muller)}$$

$$\pi \approx 4 \times \frac{\text{titik dalam lingkaran}}{N} \quad \text{(Monte Carlo } \pi\text{)}$$

$$\text{Error} \propto \frac{\sigma}{\sqrt{N}}, \quad \text{CI 95\%} = \hat{I} \pm 1.96\frac{\sigma}{\sqrt{N}}$$

$$\sqrt{\langle x^2 \rangle} = \sqrt{N} \quad \text{(RMS Random Walk)}$$

## Week 11 — Regression

$$\text{Minimize } S = \sum_{i=1}^{n}(y_i - \hat{y}_i)^2 \quad \text{(OLS)}$$

$$R^2 = 1 - \frac{\text{SSR}}{\text{SST}}$$

$$y = ae^{bx} \implies \ln y = \ln a + bx \quad \text{(Linearisasi Eksponensial)}$$

$$y = ax^b \implies \log y = \log a + b\log x \quad \text{(Linearisasi Power Law)}$$

$$y = \frac{L}{1+e^{-k(x-x_0)}} \quad \text{(Logistic/Sigmoid)}$$

---

# Macam-Macam Pemodelan dan Simulasi

---

## Daftar Isi
1. [Klasifikasi Model](#1-klasifikasi-model)
2. [Model Berdasarkan Sifat Matematis](#2-model-berdasarkan-sifat-matematis)
3. [Model Berdasarkan Waktu](#3-model-berdasarkan-waktu)
4. [Model Berdasarkan Skala & Pendekatan](#4-model-berdasarkan-skala--pendekatan)
5. [Model Fisik & Teknik](#5-model-fisik--teknik)
6. [Model Biologis & Ekologi](#6-model-biologis--ekologi)
7. [Model Sosial & Ekonomi](#7-model-sosial--ekonomi)
8. [Model Komputasi & AI](#8-model-komputasi--ai)
9. [Jenis Simulasi](#9-jenis-simulasi)
10. [Perbandingan Ringkas](#10-perbandingan-ringkas)

---

## 1. Klasifikasi Model

### 1.1 Deterministic vs. Stochastic

| | Deterministic | Stochastic |
|---|---|---|
| Definisi | Input sama → output sama persis | Input sama → output berbeda (mengandung randomness) |
| Matematis | Persamaan pasti | Distribusi probabilitas |
| Contoh | Gerak benda, sirkuit listrik, Lotka-Volterra | Difusi partikel, antrian, pasar saham |
| Kapan dipakai | Sistem makro, rata-rata mendominasi | Sistem mikro, ketidakpastian inheren |

### 1.2 Static vs. Dynamic

| | Static | Dynamic |
|---|---|---|
| Definisi | Tidak bergantung waktu | State berubah terhadap waktu |
| Output | Satu nilai tetap | Trajektori / time-series |
| Contoh | Analisis tegangan struktur, regresi | Pertumbuhan populasi, simulasi cuaca |

### 1.3 Continuous vs. Discrete

| | Continuous | Discrete |
|---|---|---|
| Waktu | Bernilai real ($t \in \mathbb{R}$) | Langkah-langkah diskrit ($t = 0, 1, 2, ...$) |
| Persamaan | ODE / PDE | Difference equations |
| Contoh | Dinamika fluida, populasi ODE | Cellular automata, simulasi event |

### 1.4 Mechanistic (White-box) vs. Empirical (Black-box)

| | Mechanistic | Empirical |
|---|---|---|
| Dasar | Hukum fisika / teori | Data observasi |
| Interpretabilitas | Tinggi — tahu *mengapa* | Rendah — hanya tahu *apa* |
| Contoh | Persamaan Newton, Navier-Stokes | Regresi, Neural Network |
| Kelemahan | Sulit jika sistem kompleks | Rawan extrapolation failure |

### 1.5 Lumped vs. Distributed

| | Lumped (Terpusat) | Distributed (Tersebar) |
|---|---|---|
| Asumsi | Parameter seragam di seluruh domain | Parameter bervariasi dalam ruang |
| Persamaan | ODE | PDE |
| Contoh | Sirkuit RLC ideal | Perambatan panas 2D, gelombang |

---

## 2. Model Berdasarkan Sifat Matematis

### 2.1 Model Aljabar (Algebraic Models)
- Hubungan langsung antara variabel tanpa turunan
- $y = f(x_1, x_2, ..., x_n)$
- **Contoh:** Hukum Ohm $V = IR$, Hukum Newton $F = ma$

### 2.2 Model ODE (Ordinary Differential Equations)
- Menggambarkan laju perubahan satu atau lebih variabel terhadap waktu
- $\frac{dy}{dt} = f(t, y)$
- **Contoh:** Pertumbuhan populasi, rangkaian RC, osilator harmonik, Lotka-Volterra

**Metode Numerik ODE:**
| Metode | Orde | Akurasi | Keterangan |
|---|---|---|---|
| Euler | 1 | Rendah | Paling sederhana |
| Runge-Kutta 2 (RK2) | 2 | Menengah | Lebih akurat dari Euler |
| Runge-Kutta 4 (RK4) | 4 | Tinggi | Paling umum digunakan |
| Adams-Bashforth | Variabel | Tinggi | Multi-step method |

### 2.3 Model PDE (Partial Differential Equations)
- Variabel bergantung pada lebih dari satu variabel bebas (waktu + ruang)
- **Contoh:**
  - Persamaan Panas: $\frac{\partial u}{\partial t} = \alpha \nabla^2 u$
  - Persamaan Gelombang: $\frac{\partial^2 u}{\partial t^2} = c^2 \nabla^2 u$
  - Persamaan Laplace: $\nabla^2 u = 0$
  - Persamaan Navier-Stokes (fluida)

### 2.4 Model Probabilistik
- Menggunakan distribusi probabilitas untuk menggambarkan ketidakpastian
- **Contoh:** Model Bayesian, rantai Markov, Hidden Markov Model (HMM)

### 2.5 Model Optimisasi
- Mencari nilai parameter yang meminimalkan atau memaksimalkan suatu fungsi tujuan
- **Contoh:** Linear Programming, Integer Programming, Nonlinear Optimization

---

## 3. Model Berdasarkan Waktu

### 3.1 Continuous-Time Models
- Waktu mengalir kontinu, menggunakan ODE/PDE
- **Contoh:** Dinamika mekanik, sirkuit analog, reaksi kimia

### 3.2 Discrete-Time Models
- Waktu melangkah dalam interval tetap
- Menggunakan difference equations: $x_{n+1} = f(x_n)$
- **Contoh:** Logistic map, model ekonomi periodik, filter digital

### 3.3 Discrete Event Simulation (DES)
- Sistem berubah hanya pada event tertentu (bukan tiap langkah waktu)
- **Contoh:** Simulasi antrian bank, sistem manufaktur, jaringan komputer
- **Tools:** SimPy (Python), Arena, AnyLogic

### 3.4 Hybrid Models
- Menggabungkan komponen kontinu dan diskrit
- **Contoh:** Sistem hybrid otomotif (mesin + kontrol digital), embedded systems

---

## 4. Model Berdasarkan Skala & Pendekatan

### 4.1 Equation-Based Modelling (EBM)
- Model dinyatakan secara eksplisit sebagai persamaan matematis
- **Contoh:** ODE, PDE, persamaan aljabar

### 4.2 Agent-Based Modelling (ABM)
- Sistem terdiri dari banyak agen otonom yang berinteraksi satu sama lain dan dengan lingkungan
- Perilaku global muncul dari aturan lokal (emergent behavior)
- **Contoh:** Simulasi lalu lintas, dinamika pasar, penyebaran penyakit, perilaku kawanan
- **Tools:** NetLogo, Mesa (Python), Repast

### 4.3 Cellular Automata (CA)
- Grid sel diskrit; setiap sel memiliki state yang berubah berdasarkan aturan tetangga
- **Contoh:** Game of Life (Conway), simulasi kebakaran hutan, penyebaran epidemi
- **Aturan terkenal:** Rule 30, Rule 110, Conway's Game of Life

### 4.4 System Dynamics (SD)
- Model tingkat tinggi menggunakan stocks (akumulasi) dan flows (laju perubahan)
- **Contoh:** Model Limits to Growth, dinamika rantai pasok, penyebaran penyakit SIR
- **Tools:** Vensim, Stella, AnyLogic

### 4.5 Multi-Scale Modelling
- Menggabungkan model di berbagai skala (mikro → meso → makro)
- **Contoh:** Simulasi material (atomistik + kontinum), sistem biologis

---

## 5. Model Fisik & Teknik

### 5.1 Model Mekanik
- **Gerak benda jatuh bebas:**
$$\frac{dv}{dt} = g - \frac{b}{m}v$$
- **Osilator Harmonik Sederhana:**
$$\frac{d^2x}{dt^2} + \omega^2 x = 0$$
- **Pendulum:**
$$\frac{d^2\theta}{dt^2} + \frac{g}{L}\sin\theta = 0$$

### 5.2 Model Termal
- Perambatan panas (konduksi, konveksi, radiasi)
- Persamaan panas 1D: $\frac{\partial T}{\partial t} = \alpha \frac{\partial^2 T}{\partial x^2}$

### 5.3 Model Elektrik
- Sirkuit RLC: $L\frac{di}{dt} + Ri + \frac{1}{C}\int i\,dt = V(t)$
- Model transmisi daya, kontrol motor

### 5.4 Model Fluida
- Persamaan Navier-Stokes (fluida viskos)
- Persamaan Bernoulli (fluida ideal)
- Simulasi CFD (Computational Fluid Dynamics)

### 5.5 Model Struktural
- Metode Elemen Hingga (FEM/FEA)
- Analisis tegangan, moda getaran, buckling

### 5.6 Model Kontrol
- Transfer function, state-space
- PID controller, LQR, MPC

---

## 6. Model Biologis & Ekologi

### 6.1 Model Pertumbuhan Populasi
- **Eksponensial:** $\frac{dN}{dt} = rN$
- **Logistik:** $\frac{dN}{dt} = rN\left(1 - \frac{N}{K}\right)$
- **Gompertz:** $\frac{dN}{dt} = rN\ln\left(\frac{K}{N}\right)$

### 6.2 Model Interaksi Populasi
- **Predator-Prey (Lotka-Volterra):**
$$\frac{dx}{dt} = \alpha x - \beta xy, \qquad \frac{dy}{dt} = \delta xy - \gamma y$$
- **Kompetisi (Lotka-Volterra generalisasi):**
$$\frac{dN_1}{dt} = r_1 N_1\left(1 - \frac{N_1 + \alpha_{12}N_2}{K_1}\right)$$
- **Mutualisme:** kedua spesies saling menguntungkan

### 6.3 Model Epidemiologi
- **SIR Model:**
$$\frac{dS}{dt} = -\beta SI, \quad \frac{dI}{dt} = \beta SI - \gamma I, \quad \frac{dR}{dt} = \gamma I$$
- **SEIR:** menambahkan kompartemen Exposed (masa inkubasi)
- **SIRS:** individu recovered bisa kembali susceptible
- **SIS:** tidak ada imunitas permanen

| Model | Kompartemen | Keterangan |
|---|---|---|
| SIR | Susceptible, Infected, Recovered | Penyakit dengan imunitas |
| SEIR | + Exposed | Ada masa inkubasi |
| SIRS | SIR + wane immunity | Imunitas sementara |
| SIS | Susceptible, Infected | Tanpa imunitas (mis. flu biasa) |

### 6.4 Model Biokimia & Reaksi
- Persamaan Michaelis-Menten (enzim kinetik)
- Model jaringan regulasi gen
- Simulasi sel tunggal (stochastic)

### 6.5 Model Ekosistem
- Carbon cycling, food web
- Model iklim sederhana (Energy Balance Model)

---

## 7. Model Sosial & Ekonomi

### 7.1 Model Ekonomi Makro
- Model IS-LM (keseimbangan pasar barang + uang)
- Model Solow (pertumbuhan ekonomi jangka panjang)
- Model Ramsey-Cass-Koopmans

### 7.2 Model Antrian (Queueing Theory)
- **M/M/1:** satu server, kedatangan Poisson, layanan eksponensial
- **M/M/c:** multi-server
- Parameter: $\lambda$ (laju kedatangan), $\mu$ (laju pelayanan), $\rho = \lambda/\mu$ (utilisasi)

### 7.3 Model Penyebaran Informasi & Sosial
- **Bass Diffusion Model:** adopsi produk baru
- **Model opini Deffuant:** dinamika opini dalam masyarakat
- **SIR untuk misinformasi:** penyebaran hoaks

### 7.4 Model Transportasi
- Simulasi lalu lintas (model Nagel-Schreckenberg)
- Model arus kendaraan makroskopik (LWR model)
- Rute optimal (Dijkstra, A*)

### 7.5 Model Keuangan
- **Geometric Brownian Motion:** $dS = \mu S\,dt + \sigma S\,dW$
- Model Black-Scholes (opsi keuangan)
- Value at Risk (VaR) dengan Monte Carlo

---

## 8. Model Komputasi & AI

### 8.1 Data-Driven Models (Regression)
| Model | Persamaan | Keterangan |
|---|---|---|
| Linear | $y = mx + c$ | Hubungan linear |
| Polynomial | $y = a_0 + a_1x + ... + a_nx^n$ | Hubungan nonlinear fleksibel |
| Exponential | $y = ae^{bx}$ | Pertumbuhan/peluruhan |
| Power Law | $y = ax^b$ | Scaling laws |
| Logistic/Sigmoid | $y = \frac{L}{1+e^{-k(x-x_0)}}$ | Pertumbuhan terbatas |

### 8.2 Machine Learning
| Jenis | Contoh Algoritma | Keterangan |
|---|---|---|
| Supervised | Linear/Logistic Regression, SVM, Decision Tree, Random Forest | Belajar dari data berlabel |
| Unsupervised | K-Means, DBSCAN, PCA | Menemukan pola tanpa label |
| Semi-supervised | Self-training, Label Propagation | Sedikit data berlabel |
| Reinforcement | Q-Learning, PPO, SAC | Belajar dari reward |

### 8.3 Deep Learning
| Arsitektur | Singkatan | Kegunaan Utama |
|---|---|---|
| Feedforward Neural Network | FNN / MLP | Klasifikasi, regresi umum |
| Convolutional Neural Network | CNN | Computer vision, gambar |
| Recurrent Neural Network | RNN | Data sekuensial/time-series |
| Long Short-Term Memory | LSTM | Time-series panjang |
| Transformer | — | NLP, LLM (ChatGPT, BERT) |
| Generative Adversarial Network | GAN | Generasi gambar/data |
| Variational Autoencoder | VAE | Generasi + kompresi data |

### 8.4 Nature-Inspired Algorithms (Metaheuristics)
| Algoritma | Inspirasi | Kegunaan |
|---|---|---|
| Genetic Algorithm (GA) | Evolusi Darwin | Optimisasi kombinatorial |
| Ant Colony Optimization (ACO) | Perilaku semut | Routing, TSP |
| Particle Swarm Optimization (PSO) | Kawanan burung/ikan | Optimisasi kontinu |
| Simulated Annealing (SA) | Pendinginan logam | Optimisasi global |
| Bee Algorithm | Perilaku lebah | Optimisasi |

### 8.5 Graph & Network Models
- **Erdős–Rényi:** random graph
- **Barabási–Albert:** scale-free network (preferential attachment)
- **Watts–Strogatz:** small-world network
- Aplikasi: jaringan sosial, internet, jaringan biologis

---

## 9. Jenis Simulasi

### 9.1 Monte Carlo Simulation
- Menggunakan sampling acak berulang untuk memperkirakan nilai numerik
- **Kegunaan:** estimasi integral, risk analysis, option pricing, radiasi medis
- **Konvergensi:** Error $\propto 1/\sqrt{N}$

### 9.2 Discrete Event Simulation (DES)
- Sistem direpresentasikan sebagai urutan event diskrit
- Jam simulasi melompat dari event ke event
- **Contoh:** Simulasi antrian, logistik, sistem manufaktur, jaringan paket

### 9.3 Agent-Based Simulation (ABS)
- Populasi agen heterogen berinteraksi dalam lingkungan
- Perilaku global muncul dari aturan lokal (emergent)
- **Contoh:** Simulasi pasar keuangan, lalu lintas, epidemi, kawanan drone

### 9.4 Continuous System Simulation
- Menggunakan ODE/PDE untuk memodelkan sistem kontinu
- Diselesaikan dengan metode numerik (Euler, RK4, dsb.)
- **Contoh:** Dinamika fluida, sistem kontrol, model populasi

### 9.5 System Dynamics Simulation
- Menggunakan stock & flow diagram
- Cocok untuk feedback loops dan kebijakan jangka panjang
- **Contoh:** Model pertumbuhan ekonomi, manajemen sumber daya alam

### 9.6 Cellular Automata Simulation
- Grid sel dengan aturan transisi state lokal
- **Contoh:** Conway's Game of Life, simulasi kebakaran hutan, CA lalu lintas

### 9.7 Finite Element Simulation (FEM)
- Domain fisik dibagi menjadi elemen-elemen kecil (mesh)
- Menyelesaikan PDE secara numerik pada setiap elemen
- **Contoh:** Analisis struktural, perpindahan panas, elektromagnetik

### 9.8 Molecular Dynamics (MD) Simulation
- Mensimulasikan gerakan atom/molekul menggunakan hukum Newton
- **Contoh:** Lipatan protein, desain obat, material nano

### 9.9 Stochastic Differential Equation (SDE) Simulation
- ODE dengan tambahan term noise
- $dX = f(X,t)\,dt + g(X,t)\,dW$
- **Contoh:** Gerak Brownian, model keuangan (Black-Scholes), populasi kecil

### 9.10 Multi-Physics Simulation
- Menggabungkan beberapa domain fisik secara bersamaan
- **Contoh:** Termo-mekanik (panas + deformasi), fluida-struktur (FSI)
- **Tools:** COMSOL, ANSYS, OpenFOAM

---

## 10. Perbandingan Ringkas

### 10.1 Berdasarkan Karakteristik

| Model/Simulasi | Deterministik | Stokastik | Kontinu | Diskrit | Spasial |
|---|:---:|:---:|:---:|:---:|:---:|
| ODE biasa | ✓ | | ✓ | | |
| PDE | ✓ | | ✓ | | ✓ |
| Monte Carlo | | ✓ | | ✓ | |
| Cellular Automata | ✓ / ✓ | ✓ / ✓ | | ✓ | ✓ |
| Agent-Based | ✓ | ✓ | | ✓ | ✓ |
| System Dynamics | ✓ | | ✓ | | |
| Discrete Event | ✓ | ✓ | | ✓ | |
| Random Walk | | ✓ | ✓ / ✓ | ✓ | ✓ |
| Machine Learning | ✓ | | — | — | |

### 10.2 Berdasarkan Kapan Digunakan

| Kondisi | Model yang Tepat |
|---|---|
| Teori diketahui, sistem sederhana | ODE / model aljabar |
| Teori diketahui, bergantung ruang | PDE / FEM |
| Data melimpah, teori tidak diketahui | Regression / Machine Learning |
| Sistem dengan banyak agen berinteraksi | Agent-Based Model |
| Sistem grid spasial, aturan lokal | Cellular Automata |
| Feedback loops, kebijakan jangka panjang | System Dynamics |
| Estimasi integral / probabilitas sulit | Monte Carlo |
| Antrian / logistik | Discrete Event Simulation |
| Skala atomistik / molekuler | Molecular Dynamics |
| Banyak domain fisik | Multi-Physics / FEM |

### 10.3 Tools & Software Populer

| Kategori | Tools |
|---|---|
| Pemrograman Umum | Python (NumPy, SciPy, Matplotlib), MATLAB, Julia |
| ODE / System Dynamics | SciPy, Simulink (MATLAB), Vensim, Stella |
| Agent-Based | NetLogo, Mesa (Python), Repast, AnyLogic |
| Discrete Event | SimPy (Python), Arena, Simul8 |
| FEM / Multi-Physics | ANSYS, COMSOL, Abaqus, OpenFOAM |
| Machine Learning | scikit-learn, TensorFlow, PyTorch |
| Molecular Dynamics | LAMMPS, GROMACS, NAMD |
| Optimisasi | DEAP (Python), CPLEX, Gurobi |

---

*Dokumen ini merupakan referensi macam-macam pemodelan dan simulasi untuk pelengkap materi TIF212247 — Simulation & Modelling, DTETI UGM.*