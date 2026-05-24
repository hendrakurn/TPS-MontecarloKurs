"""
Simulasi Dampak Pelemahan Rupiah terhadap Harga Makan Sehari-hari
Aplikasi interaktif berbasis Streamlit + Monte Carlo.

Cara menjalankan:
    streamlit run app.py
"""

import numpy as np
import streamlit as st

from config.goods_params import GOODS
from config.scenarios import (
    SCENARIOS,
    DEFAULT_SCENARIO,
    DEFAULT_INITIAL_RATE,
    DEFAULT_LOGISTICS_SIGMA,
)
from simulation.monte_carlo import run_monte_carlo
from utils.visualizations import (
    format_insight_text,
    plot_basket_comparison,
    plot_exchange_rate_path,
    plot_fan_chart,
    plot_mc_histogram,
    plot_price_paths,
    plot_scenario_comparison,
)

# ---------------------------------------------------------------------------
# Konfigurasi halaman
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Simulasi Kurs & Harga Makan",
    page_icon="🍽️",
    layout="wide",
)

# ---------------------------------------------------------------------------
# Sidebar — panel kontrol parameter
# ---------------------------------------------------------------------------
with st.sidebar:
    st.title("⚙️ Parameter Simulasi")
    st.markdown("Ubah parameter di bawah untuk melihat efeknya pada harga makan.")

    scenario_name = st.selectbox(
        "Skenario Kurs",
        options=list(SCENARIOS.keys()),
        index=0,
        help="Pilih kondisi pergerakan rupiah yang ingin disimulasikan.",
    )
    sc = SCENARIOS[scenario_name]
    st.caption(sc["deskripsi"])

    st.markdown("---")

    initial_rate = st.slider(
        "Kurs Awal (Rp/USD)",
        min_value=14_000, max_value=18_000,
        value=DEFAULT_INITIAL_RATE, step=100,
        help="Nilai tukar rupiah terhadap dolar saat awal simulasi.",
    )

    days = st.slider(
        "Durasi Simulasi (hari)",
        min_value=30, max_value=90, value=60, step=10,
        help="Berapa hari ke depan yang disimulasikan.",
    )

    n_runs = st.slider(
        "Jumlah Run Monte Carlo",
        min_value=100, max_value=1000, value=500, step=100,
        help="Lebih banyak run = distribusi lebih halus, tapi lebih lambat.",
    )

    logistics_sigma = st.slider(
        "Volatilitas Logistik",
        min_value=0.001, max_value=0.010,
        value=DEFAULT_LOGISTICS_SIGMA, step=0.001,
        format="%.3f",
        help="Seberapa besar gangguan distribusi/BBM harian (sama untuk semua paket).",
    )

    with st.expander("🔧 Ubah Sensitivitas Paket (opsional)"):
        st.caption(
            "Geser untuk mengeksplorasi bagaimana sensitivitas "
            "mempengaruhi hasil."
        )
        custom_sensitivity = {}
        for name, params in GOODS.items():
            custom_sensitivity[name] = st.slider(
                f"{name}",
                min_value=0.05, max_value=0.90,
                value=float(params["sensitivity"]),
                step=0.05,
                key=f"sens_{name}",
            )

    run_button = st.button("▶ Jalankan Simulasi", type="primary", use_container_width=True)

# ---------------------------------------------------------------------------
# Siapkan GOODS dengan sensitivitas yang mungkin sudah diubah user
# ---------------------------------------------------------------------------
goods_runtime = {
    name: {**params, "sensitivity": custom_sensitivity[name]}
    for name, params in GOODS.items()
}

# ---------------------------------------------------------------------------
# Cache Monte Carlo — hanya hitung ulang kalau parameter berubah
# ---------------------------------------------------------------------------
@st.cache_data(show_spinner="Menjalankan simulasi Monte Carlo…")
def cached_run(scenario_name, initial_rate, days, n_runs, logistics_sigma,
               sensitivities_tuple):
    sc = SCENARIOS[scenario_name]
    # rebuild goods dengan sensitivitas dari tuple (hashable untuk cache key)
    sens_dict = dict(sensitivities_tuple)
    goods_local = {
        name: {**GOODS[name], "sensitivity": sens_dict[name]}
        for name in GOODS
    }
    return run_monte_carlo(
        mu=sc["mu"],
        sigma=sc["sigma"],
        goods=goods_local,
        initial_rate=initial_rate,
        logistics_sigma=logistics_sigma,
        days=days,
        n_runs=n_runs,
        seed=None,
    )


@st.cache_data(show_spinner="Menghitung perbandingan skenario…")
def cached_all_scenarios(initial_rate, days, n_runs, logistics_sigma,
                          sensitivities_tuple):
    sens_dict = dict(sensitivities_tuple)
    goods_local = {
        name: {**GOODS[name], "sensitivity": sens_dict[name]}
        for name in GOODS
    }
    results = {}
    for sc_name, sc_params in SCENARIOS.items():
        res = run_monte_carlo(
            mu=sc_params["mu"],
            sigma=sc_params["sigma"],
            goods=goods_local,
            initial_rate=initial_rate,
            logistics_sigma=logistics_sigma,
            days=days,
            n_runs=n_runs,
            seed=42,
        )
        results[sc_name] = res["summary"]
    return results


# ---------------------------------------------------------------------------
# Jalankan simulasi (auto saat pertama kali, atau saat tombol ditekan)
# ---------------------------------------------------------------------------
sensitivities_tuple = tuple(
    (name, custom_sensitivity[name]) for name in GOODS
)

result = cached_run(
    scenario_name, initial_rate, days, n_runs,
    logistics_sigma, sensitivities_tuple,
)

# ---------------------------------------------------------------------------
# Header utama
# ---------------------------------------------------------------------------
st.title("🍽️ Simulasi Kurs Rupiah & Harga Makan Sehari-hari")
st.markdown(
    "Simulasi ini menunjukkan bagaimana **pelemahan rupiah** dapat "
    "merambat ke **harga makan sehari-hari**. "
    "Gunakan parameter di sidebar untuk bereksperimen."
)

# Metrik ringkasan di atas
col1, col2, col3, col4 = st.columns(4)
summary = result["summary"]
with col1:
    st.metric(
        "Kenaikan Keranjang Rata-rata",
        f"+{summary['basket']['mean']:.1f}%",
        delta=None,
    )
with col2:
    st.metric(
        "Peluang Keranjang Naik >5%",
        f"{summary['basket']['prob_gt_5']:.0f}%",
    )
with col3:
    st.metric(
        "Paket Paling Terdampak",
        summary["most_sensitive"],
        delta=f"+{summary['per_good'][summary['most_sensitive']]['mean']:.1f}%",
    )
with col4:
    kurs_final_median = float(np.median(result["exchange_rates"][:, -1]))
    kurs_change_pct = (kurs_final_median - initial_rate) / initial_rate * 100
    st.metric(
        f"Kurs Median Hari ke-{days}",
        f"Rp {kurs_final_median:,.0f}",
        delta=f"{kurs_change_pct:+.1f}%",
        delta_color="inverse",
    )

st.markdown("---")

# ---------------------------------------------------------------------------
# 4 Tab utama
# ---------------------------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "📈 Simulasi Satu Jalur",
    "📊 Distribusi Monte Carlo",
    "🔄 Perbandingan Skenario",
    "💡 Insight",
])

# ---- Tab 1: Single run ----
with tab1:
    st.subheader("Simulasi Satu Jalur (Run Pertama)")
    st.caption(
        "Ini adalah SATU jalur kemungkinan. Setiap kali simulasi dijalankan "
        "ulang, jalurnya akan berbeda karena ada unsur acak."
    )

    st.plotly_chart(
        plot_exchange_rate_path(result["exchange_rates"], initial_rate),
        use_container_width=True,
    )
    st.plotly_chart(
        plot_price_paths(result["prices"], result["names"], result["base_basket"]),
        use_container_width=True,
    )

    # Tabel harga akhir run pertama
    st.markdown("**Harga Paket Makan di Akhir Simulasi (Run Pertama)**")
    rows = []
    for i, name in enumerate(result["names"]):
        base = GOODS[name]["base_price"]
        final = result["prices"][0, i, -1]
        delta = final - base
        pct = delta / base * 100
        rows.append({
            "Paket Makan": name,
            "Harga Awal": f"Rp {base:,.0f}",
            "Harga Akhir (run ini)": f"Rp {final:,.0f}",
            "Perubahan": f"Rp {delta:+,.0f} ({pct:+.1f}%)",
        })
    st.table(rows)

# ---- Tab 2: Monte Carlo distribution ----
with tab2:
    st.subheader(f"Distribusi dari {n_runs} Simulasi Monte Carlo")
    st.caption(
        "Setiap simulasi menghasilkan jalur kurs dan harga yang berbeda. "
        "Histogram di bawah menunjukkan seberapa sering setiap tingkat "
        "kenaikan terjadi dari semua simulasi."
    )

    st.plotly_chart(
        plot_fan_chart(result["exchange_rates"], initial_rate),
        use_container_width=True,
    )
    st.plotly_chart(
        plot_mc_histogram(result["final_increase"], result["names"]),
        use_container_width=True,
    )

    # Tabel statistik
    st.markdown("**Ringkasan Statistik Monte Carlo**")
    stat_rows = []
    for name in result["names"]:
        s = summary["per_good"][name]
        base = GOODS[name]["base_price"]
        est_mean = base * (1 + s["mean"] / 100)
        stat_rows.append({
            "Paket Makan": name,
            "Harga Awal": f"Rp {base:,.0f}",
            "Rata-rata Akhir": f"Rp {est_mean:,.0f} ({s['mean']:+.1f}%)",
            "P10 (skenario baik)": f"{s['p10']:+.1f}%",
            "P90 (skenario berat)": f"{s['p90']:+.1f}%",
            "Peluang >5%": f"{s['prob_gt_5']:.0f}%",
            "Peluang >10%": f"{s['prob_gt_10']:.0f}%",
        })
    st.table(stat_rows)

# ---- Tab 3: Scenario comparison ----
with tab3:
    st.subheader("Perbandingan Semua Skenario")
    st.caption(
        "Setiap skenario mewakili karakter berbeda dari pergerakan rupiah. "
        "Parameter μ (tren) dan σ (volatilitas) dikalibrasi dari periode "
        "historis yang berbeda."
    )

    with st.spinner("Menghitung semua skenario…"):
        all_summaries = cached_all_scenarios(
            initial_rate, days, n_runs, logistics_sigma, sensitivities_tuple,
        )

    st.plotly_chart(
        plot_scenario_comparison(all_summaries),
        use_container_width=True,
    )
    st.plotly_chart(
        plot_basket_comparison(all_summaries),
        use_container_width=True,
    )

    # Tabel ringkasan basket per skenario
    st.markdown("**Ringkasan Keranjang Mingguan per Skenario**")
    basket_rows = []
    for sc_name, sc_summary in all_summaries.items():
        b = sc_summary["basket"]
        basket_rows.append({
            "Skenario": sc_name,
            "Rata-rata Kenaikan": f"{b['mean']:+.2f}%",
            "P10 (skenario baik)": f"{b['p10']:+.2f}%",
            "P90 (skenario berat)": f"{b['p90']:+.2f}%",
            "Peluang >5%": f"{b['prob_gt_5']:.0f}%",
            "Paket Paling Terdampak": sc_summary["most_sensitive"],
        })
    st.table(basket_rows)

# ---- Tab 4: Insight ----
with tab4:
    st.subheader("💡 Insight Simulasi")

    insight_text = format_insight_text(
        summary=summary,
        goods=GOODS,
        days=days,
        initial_rate=initial_rate,
        scenario_name=scenario_name,
    )
    st.markdown(insight_text)

    st.markdown("---")
    st.markdown("**Penjelasan parameter skenario yang dipilih:**")
    col_a, col_b, col_c = st.columns(3)
    with col_a:
        st.metric("μ (tren harian)", f"{sc['mu']*100:.4f}%/hari")
    with col_b:
        st.metric("σ (volatilitas harian)", f"{sc['sigma']*100:.4f}%/hari")
    with col_c:
        st.metric("Kurs Awal", f"Rp {initial_rate:,.0f}")

    st.markdown("---")
    with st.expander("📖 Cara Membaca Hasil Ini"):
        st.markdown("""
**Apa itu simulasi ini?**
Model matematika yang menjalankan pergerakan kurs secara acak selama beberapa
hari, lalu menghitung bagaimana perubahan kurs itu merambat ke harga makan
melalui rantai pasok.

**Apa itu Monte Carlo?**
Simulasi dijalankan ribuan kali dengan angka acak yang berbeda. Dari ribuan
hasil itu, kita bisa bicara soal "peluang" — bukan satu angka pasti.

**Kenapa harga tidak langsung naik?**
Ada delay (stok lama, keputusan penjual menahan harga). Parameter
*adjustment_speed* yang kecil merepresentasikan penjual yang tidak langsung
menaikkan harga meski harga bahan naik.

**Keterbatasan model:**
- Tidak memodelkan subsidi pemerintah atau intervensi BI.
- Sensitivitas tiap paket adalah asumsi, bukan data survei resmi.
- Hasil bukan prediksi — ini alat eksplorasi dan edukasi.
        """)

# ---------------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------------
st.markdown("---")
st.caption(
    "Proyek Pemodelan dan Simulasi Stokastik · "
    "Model: GBM + Cost Pass-Through + Monte Carlo · "
    "Kalibrasi: data USD/IDR historis via yfinance"
)
