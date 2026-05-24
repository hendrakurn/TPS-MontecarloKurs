"""
Model transmisi harga: cost pass-through dengan lag (delay penyesuaian).

Untuk setiap barang, tiap hari:

    1. Hitung target harga ideal hari ini:
         target = base_price * (1 + sensitivity * kurs_change
                                  + logistics_shock
                                  + local_shock)

    2. Harga aktual bergerak LAMBAT menuju target (smoothing/delay):
         price_t = price_{t-1} + adjustment_speed * (target - price_{t-1})

kurs_change = (kurs_t - kurs_awal) / kurs_awal, yaitu persentase perubahan kurs
relatif terhadap kurs awal simulasi.
"""

import numpy as np


def simulate_prices(
    exchange_rates,
    initial_rate,
    goods,
    logistics_sigma,
    rng=None,
):
    """Simulasikan jalur harga semua barang mengikuti jalur kurs.

    Args:
        exchange_rates: np.ndarray (n_runs, days+1) hasil simulate_exchange_rate.
        initial_rate: kurs awal yang sama dipakai sebagai acuan kurs_change.
        goods: dict barang -> param (lihat config/goods_params.py).
        logistics_sigma: volatilitas shock logistik harian (sama untuk semua barang).
        rng: numpy Generator opsional.

    Returns:
        dict:
            "names": list nama barang sesuai urutan,
            "prices": np.ndarray (n_runs, n_goods, days+1) jalur harga,
            "base_prices": np.ndarray (n_goods,) harga awal.
    """
    if rng is None:
        rng = np.random.default_rng()

    names = list(goods.keys())
    n_runs, n_days_plus1 = exchange_rates.shape
    days = n_days_plus1 - 1
    n_goods = len(names)

    base_prices = np.array([goods[n]["base_price"] for n in names], dtype=float)
    sensitivity = np.array([goods[n]["sensitivity"] for n in names], dtype=float)
    speed = np.array([goods[n]["adjustment_speed"] for n in names], dtype=float)
    local_sigma = np.array([goods[n]["local_sigma"] for n in names], dtype=float)

    # persentase perubahan kurs terhadap kurs awal: (n_runs, days+1)
    kurs_change = (exchange_rates - initial_rate) / initial_rate

    # shock logistik: sama untuk semua barang dalam satu run/hari -> (n_runs, days+1)
    logistics_shock = rng.normal(0.0, logistics_sigma, size=(n_runs, n_days_plus1))
    logistics_shock[:, 0] = 0.0  # hari 0 tidak ada gangguan

    # shock lokal: berbeda tiap barang -> (n_runs, n_goods, days+1)
    local_shock = rng.normal(
        0.0,
        local_sigma[None, :, None],
        size=(n_runs, n_goods, n_days_plus1),
    )
    local_shock[:, :, 0] = 0.0

    prices = np.empty((n_runs, n_goods, n_days_plus1), dtype=float)
    prices[:, :, 0] = base_prices[None, :]

    # broadcast helper shapes
    base_b = base_prices[None, :]          # (1, n_goods)
    sens_b = sensitivity[None, :]          # (1, n_goods)
    speed_b = speed[None, :]               # (1, n_goods)

    for t in range(1, n_days_plus1):
        kc_t = kurs_change[:, t][:, None]          # (n_runs, 1)
        log_t = logistics_shock[:, t][:, None]     # (n_runs, 1)
        loc_t = local_shock[:, :, t]               # (n_runs, n_goods)

        target = base_b * (1.0 + sens_b * kc_t + log_t + loc_t)
        prev = prices[:, :, t - 1]
        prices[:, :, t] = prev + speed_b * (target - prev)

    return {"names": names, "prices": prices, "base_prices": base_prices}
