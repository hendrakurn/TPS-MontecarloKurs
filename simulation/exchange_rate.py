"""
Model kurs USD/IDR: Geometric Brownian Motion (GBM) versi diskrit harian.

    kurs_t = kurs_{t-1} * (1 + shock_t),   shock_t ~ Normal(mu, sigma)

GBM hanya mengatur BAGAIMANA kurs bergerak satu hari ke depan. Karakter
pergerakan (tren + volatilitas) ditentukan oleh mu & sigma yang berasal dari
kalibrasi/skenario, bukan dari GBM itu sendiri.
"""

import numpy as np


def simulate_exchange_rate(mu, sigma, days, initial_rate, n_runs=1, rng=None):
    """Simulasikan jalur kurs harian.

    Args:
        mu: tren perubahan kurs harian.
        sigma: volatilitas perubahan kurs harian.
        days: jumlah hari simulasi (horizon ke depan).
        initial_rate: kurs awal (Rupiah per USD).
        n_runs: jumlah jalur (untuk Monte Carlo). Default 1.
        rng: numpy Generator opsional untuk reproducibility.

    Returns:
        np.ndarray shape (n_runs, days + 1). Kolom 0 = kurs awal.
    """
    if rng is None:
        rng = np.random.default_rng()

    # shock harian untuk semua run sekaligus: shape (n_runs, days)
    shocks = rng.normal(loc=mu, scale=sigma, size=(n_runs, days))

    # faktor pertumbuhan harian (1 + shock), lalu kumulatif perkalian
    growth = np.cumprod(1.0 + shocks, axis=1)

    rates = np.empty((n_runs, days + 1), dtype=float)
    rates[:, 0] = initial_rate
    rates[:, 1:] = initial_rate * growth
    return rates
