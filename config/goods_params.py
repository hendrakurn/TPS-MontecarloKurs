"""
Parameter 6 paket makan sehari-hari yang disimulasikan.

Reframing dari komoditas individual (beras, minyak, dll.) ke paket makan
konkret membuat output lebih mudah dipahami masyarakat umum:
  "Makan siang warteg naik dari Rp 15.000 jadi Rp X"
jauh lebih relatable daripada "beras naik 6.1%".

Setiap paket punya:
    base_price        = harga paket saat ini (Rupiah per porsi/sajian)
    sensitivity       = rata-rata tertimbang sensitivitas bahan baku terhadap
                        perubahan kurs. Diturunkan dari komposisi bahan:
                        bahan impor tinggi (mie/terigu, pakan ayam, susu, kopi
                        impor) mendorong sensitivity lebih besar.
    adjustment_speed  = kecepatan penyesuaian harga menu oleh penjual (0..1).
                        Penjual warteg/warung cenderung menahan harga lebih lama
                        → speed lebih kecil dari komoditas mentah.
    local_sigma       = volatilitas faktor lokal (keputusan penjual, musim
                        bahan, persaingan warung sekitar).
    quantity          = berapa kali per minggu paket ini rata-rata dibeli
                        (dipakai untuk menghitung total biaya keranjang mingguan).
    deskripsi_bahan   = komposisi bahan utama dan alasan sensitivity-nya.

CATATAN ASUMSI:
    sensitivity & adjustment_speed adalah ASUMSI berbasis logika kandungan
    impor bahan baku. Harga awal dapat diperbarui dari survei harga aktual.
"""

GOODS = {
    "Nasi Ayam Telur Sayur": {
        "base_price": 15_000,
        "sensitivity": 0.28,
        "adjustment_speed": 0.12,
        "local_sigma": 0.0020,
        "quantity": 5,
        "satuan": "porsi",
        "deskripsi_bahan": (
            "Nasi ~30% (lokal, sensitivity rendah), ayam ~35% (pakan impor), "
            "telur ~15% (pakan impor), sayur ~10% (lokal), "
            "minyak goreng ~5%, gas/energy ~5%. "
            "Paket standar warteg, paling umum dikonsumsi."
        ),
    },
    "Nasi Goreng Telur": {
        "base_price": 12_000,
        "sensitivity": 0.25,
        "adjustment_speed": 0.12,
        "local_sigma": 0.0018,
        "quantity": 3,
        "satuan": "porsi",
        "deskripsi_bahan": (
            "Nasi ~35% (lokal), telur ~25% (pakan impor), "
            "minyak goreng ~20% (komponen impor), bumbu ~10%, gas ~10%. "
            "Sensitivity relatif rendah karena dominasi bahan lokal."
        ),
    },
    "Mie Ayam Bakso": {
        "base_price": 15_000,
        "sensitivity": 0.38,
        "adjustment_speed": 0.15,
        "local_sigma": 0.0025,
        "quantity": 3,
        "satuan": "porsi",
        "deskripsi_bahan": (
            "Mie (terigu ~30%, sebagian besar impor), ayam ~25% (pakan impor), "
            "bakso ~20% (daging + terigu), minyak ~10%, kaldu/bumbu ~15%. "
            "Sensitivity tertinggi karena terigu sangat tergantung impor."
        ),
    },
    "Nasi Padang Sederhana": {
        "base_price": 20_000,
        "sensitivity": 0.32,
        "adjustment_speed": 0.13,
        "local_sigma": 0.0022,
        "quantity": 2,
        "satuan": "porsi",
        "deskripsi_bahan": (
            "Nasi ~25% (lokal), daging/rendang kecil ~35% (pakan/komponen impor), "
            "sayur ~15% (lokal), bumbu ~15% (sebagian impor), minyak+gas ~10%. "
            "Harga lebih tinggi, tapi proporsi bahan lokal cukup besar."
        ),
    },
    "Sarapan Nasi Uduk + Tempe": {
        "base_price": 8_000,
        "sensitivity": 0.20,
        "adjustment_speed": 0.10,
        "local_sigma": 0.0015,
        "quantity": 5,
        "satuan": "porsi",
        "deskripsi_bahan": (
            "Nasi ~40% (lokal), tempe/tahu ~25% (kedelai sebagian impor), "
            "bumbu ~20% (campuran), minyak ~10%, gas ~5%. "
            "Paket paling terlindungi — mayoritas bahan lokal atau kedelai impor "
            "yang harganya relatif stabil."
        ),
    },
    "Kopi Susu": {
        "base_price": 8_000,
        "sensitivity": 0.38,
        "adjustment_speed": 0.15,
        "local_sigma": 0.0025,
        "quantity": 7,
        "satuan": "gelas",
        "deskripsi_bahan": (
            "Kopi ~35% (sebagian biji impor atau harga ikut pasar global), "
            "susu kental ~30% (bahan baku impor), gula ~15%, air+gas ~20%. "
            "Sensitivity cukup tinggi karena susu kental dan kopi punya "
            "komponen harga yang terkait pasar global."
        ),
    },
}
