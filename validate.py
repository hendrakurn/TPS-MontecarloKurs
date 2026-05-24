"""Sanity check inti simulasi (jalan offline, hanya butuh numpy)."""

import numpy as np

from config.goods_params import GOODS
from config.scenarios import (
    SCENARIOS,
    DEFAULT_INITIAL_RATE,
    DEFAULT_LOGISTICS_SIGMA,
)
from simulation.monte_carlo import run_monte_carlo


def run_scenario(name, n_runs=500, days=60, seed=42):
    sc = SCENARIOS[name]
    return run_monte_carlo(
        mu=sc["mu"],
        sigma=sc["sigma"],
        goods=GOODS,
        initial_rate=DEFAULT_INITIAL_RATE,
        logistics_sigma=DEFAULT_LOGISTICS_SIGMA,
        days=days,
        n_runs=n_runs,
        seed=seed,
    )


def main():
    print("=" * 64)
    print("VALIDASI INTI SIMULASI — paket makan")
    print("=" * 64)

    results = {name: run_scenario(name) for name in SCENARIOS}

    for name, res in results.items():
        s = res["summary"]
        print(f"\n[{name}]")
        print(f"  Kurs akhir rata-rata : {res['exchange_rates'][:, -1].mean():,.0f}")
        print(f"  Keranjang mingguan   : mean +{s['basket']['mean']:.2f}%  "
              f"(P10 +{s['basket']['p10']:.2f}% .. P90 +{s['basket']['p90']:.2f}%)")
        print(f"  Peluang keranjang >5%: {s['basket']['prob_gt_5']:.0f}%")
        print(f"  Paket paling terdampak: {s['most_sensitive']} "
              f"(+{s['per_good'][s['most_sensitive']]['mean']:.2f}%)")

    print("\n" + "-" * 64)

    # CEK 1: krisis > stabil
    stabil = results["Stabil (karakter 2017)"]["summary"]["basket"]["mean"]
    krisis = results["Krisis (karakter 2020)"]["summary"]["basket"]["mean"]
    ok1 = krisis > stabil
    print(f"CEK 1 krisis > stabil : krisis={krisis:.2f}% vs stabil={stabil:.2f}%"
          f"  → {'OK' if ok1 else 'GAGAL'}")

    # CEK 2: mie ayam > sarapan nasi uduk (sensitivity lebih tinggi)
    melemah = results["Melemah Bertahap (karakter 2022)"]["summary"]["per_good"]
    mie = melemah["Mie Ayam Bakso"]["mean"]
    sarapan = melemah["Sarapan Nasi Uduk + Tempe"]["mean"]
    ok2 = mie > sarapan
    print(f"CEK 2 mie ayam > sarapan: mie=+{mie:.2f}% vs sarapan=+{sarapan:.2f}%"
          f"  → {'OK' if ok2 else 'GAGAL'}")

    # CEK 3: distribusi 1000 run bervariasi
    inc = results["Melemah Bertahap (karakter 2022)"]["final_increase"][:, 0]
    spread = inc.std()
    ok3 = spread > 0.01
    print(f"CEK 3 distribusi bervariasi: std={spread:.4f}"
          f"  → {'OK' if ok3 else 'GAGAL'}")

    # CEK 4: delay terlihat (harga bergerak bertahap)
    res = results["Melemah Bertahap (karakter 2022)"]
    names = res["names"]
    i0 = names.index("Nasi Ayam Telur Sayur")
    p = res["prices"][0, i0, :]
    ok4 = abs(p[60] - p[0]) > abs(p[1] - p[0])
    print(f"CEK 4 delay (nasi ayam): hari1={p[1]:,.0f}  hari30={p[30]:,.0f}  "
          f"hari60={p[60]:,.0f}  → {'OK' if ok4 else 'GAGAL'}")

    all_ok = all([ok1, ok2, ok3, ok4])
    print("\n" + ("✓ Semua CEK OK — simulasi berperilaku benar." if all_ok
                  else "✗ Ada CEK yang gagal — periksa parameter."))


if __name__ == "__main__":
    main()
