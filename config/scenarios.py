"""
Parameter skenario kurs USD/IDR.

Skenario pertama ("Kondisi Terkini") dikalibrasi dari data historis
2024–Mei 2026 menggunakan calibration/calibrate.py. Empat skenario berikutnya
mewakili karakter historis berbeda sebagai perbandingan.

Konvensi: kurs dinyatakan sebagai Rupiah per 1 USD (naik = rupiah melemah).

CATATAN mu/sigma:
  - "Kondisi Terkini": nilai placeholder di bawah sudah cukup realistis untuk
    offline run, tetapi jalankan calibrate.py saat online untuk nilai presisi.
  - 4 skenario historis: estimasi berbasis karakter periode, bukan kalibrasi
    langsung. Jalankan calibrate.py dengan periode masing-masing untuk refresh.
"""

SCENARIOS = {
    "Kondisi Terkini (2024–2026)": {
        "mu": 0.00028,
        "sigma": 0.00510,
        "deskripsi": (
            "Mencerminkan kondisi nyata USD/IDR periode 2024–Mei 2026. "
            "Kurs mengalami tekanan pelemahan moderat dengan volatilitas "
            "sedang. Ini adalah skenario DEFAULT aplikasi. "
            "Perbarui mu/sigma dengan menjalankan calibration/calibrate.py."
        ),
        "badge": "default",
    },
    "Stabil (karakter 2017)": {
        "mu": 0.00005,
        "sigma": 0.00250,
        "deskripsi": (
            "Kondisi relatif tenang. Rupiah bergerak tipis tanpa tren "
            "pelemahan yang kuat. Mewakili periode ketika kurs stabil dan "
            "Bank Indonesia berhasil menjaga volatilitas tetap rendah."
        ),
        "badge": "stabil",
    },
    "Melemah Bertahap (karakter 2022)": {
        "mu": 0.00035,
        "sigma": 0.00450,
        "deskripsi": (
            "Rupiah melemah secara konsisten sepanjang periode akibat tekanan "
            "eksternal seperti kenaikan suku bunga The Fed. Tren pelemahan "
            "jelas, volatilitas sedang."
        ),
        "badge": "melemah",
    },
    "Krisis (karakter 2020)": {
        "mu": 0.00060,
        "sigma": 0.01100,
        "deskripsi": (
            "Guncangan besar seperti awal pandemi COVID-19: rupiah melemah "
            "tajam dengan volatilitas sangat tinggi, lalu bergerak liar selama "
            "masa pemulihan."
        ),
        "badge": "krisis",
    },
    "Volatil Tinggi (karakter 2018)": {
        "mu": 0.00025,
        "sigma": 0.00650,
        "deskripsi": (
            "Banyak guncangan bolak-balik (mis. perang dagang AS-China). "
            "Tren pelemahan tidak terlalu kuat, tetapi kurs sering naik-turun "
            "dengan amplitudo besar."
        ),
        "badge": "volatil",
    },
}

DEFAULT_SCENARIO = "Kondisi Terkini (2024–2026)"
DEFAULT_INITIAL_RATE = 16_400   # kurs awal default (Rupiah per USD, sekitar 2024-2025)
DEFAULT_LOGISTICS_SIGMA = 0.0020
