"""
Runner Monte Carlo.

Menjalankan simulasi 'days' hari sebanyak 'n_runs' kali. Tiap run memakai
angka acak berbeda (jalur kurs + harga berbeda), lalu hasil akhirnya
dikumpulkan menjadi distribusi.

GBM bekerja per-hari (di exchange_rate.py); Monte Carlo membungkusnya dengan
mengulang seluruh horizon banyak kali untuk memetakan rentang kemungkinan.
"""

import numpy as np

from .exchange_rate import simulate_exchange_rate
from .price_model import simulate_prices


def run_monte_carlo(
    mu,
    sigma,
    goods,
    initial_rate,
    logistics_sigma,
    days=60,
    n_runs=1000,
    seed=None,
):
    """Jalankan Monte Carlo dan kembalikan jalur + ringkasan statistik.

    Returns dict:
        names              : list nama barang
        exchange_rates     : (n_runs, days+1) jalur kurs
        prices             : (n_runs, n_goods, days+1) jalur harga
        final_increase     : (n_runs, n_goods) % kenaikan harga di hari terakhir
        basket_increase    : (n_runs,) % kenaikan total keranjang belanja
        quantities         : (n_goods,) jumlah tiap barang dalam keranjang
        summary            : dict ringkasan per barang + keranjang
    """
    rng = np.random.default_rng(seed)

    exchange_rates = simulate_exchange_rate(
        mu, sigma, days, initial_rate, n_runs=n_runs, rng=rng
    )
    sim = simulate_prices(exchange_rates, initial_rate, goods, logistics_sigma, rng=rng)

    names = sim["names"]
    prices = sim["prices"]              # (n_runs, n_goods, days+1)
    base_prices = sim["base_prices"]    # (n_goods,)

    final_prices = prices[:, :, -1]                       # (n_runs, n_goods)
    final_increase = (final_prices - base_prices) / base_prices * 100.0

    quantities = np.array([goods[n]["quantity"] for n in names], dtype=float)
    base_basket = float(np.sum(base_prices * quantities))
    basket_cost = final_prices @ quantities               # (n_runs,)
    basket_increase = (basket_cost - base_basket) / base_basket * 100.0

    summary = _summarize(names, final_increase, basket_increase)

    return {
        "names": names,
        "exchange_rates": exchange_rates,
        "prices": prices,
        "final_increase": final_increase,
        "basket_increase": basket_increase,
        "quantities": quantities,
        "base_basket": base_basket,
        "summary": summary,
    }


def _summarize(names, final_increase, basket_increase):
    """Hitung ringkasan statistik per barang dan untuk keranjang."""
    per_good = {}
    for i, name in enumerate(names):
        col = final_increase[:, i]
        per_good[name] = {
            "mean": float(np.mean(col)),
            "median": float(np.median(col)),
            "p10": float(np.percentile(col, 10)),
            "p90": float(np.percentile(col, 90)),
            "prob_gt_5": float(np.mean(col > 5.0) * 100.0),
            "prob_gt_10": float(np.mean(col > 10.0) * 100.0),
        }

    basket = {
        "mean": float(np.mean(basket_increase)),
        "median": float(np.median(basket_increase)),
        "p10": float(np.percentile(basket_increase, 10)),
        "p90": float(np.percentile(basket_increase, 90)),
        "prob_gt_5": float(np.mean(basket_increase > 5.0) * 100.0),
        "prob_gt_10": float(np.mean(basket_increase > 10.0) * 100.0),
    }

    means = {n: per_good[n]["mean"] for n in names}
    most_sensitive = max(means, key=means.get)

    return {"per_good": per_good, "basket": basket, "most_sensitive": most_sensitive}
