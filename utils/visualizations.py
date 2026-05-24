"""
Fungsi grafik Plotly untuk aplikasi simulasi rupiah.

Semua fungsi menerima data hasil run_monte_carlo() dan mengembalikan
plotly.graph_objects.Figure yang langsung bisa ditampilkan di Streamlit
via st.plotly_chart(fig, use_container_width=True).
"""

import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

# Palet warna untuk paket makan
MEAL_COLORS = [
    "#E63946",  # merah — nasi ayam (paling populer, highlight)
    "#F4A261",  # oranye — nasi goreng
    "#2A9D8F",  # teal — mie ayam
    "#457B9D",  # biru — nasi padang
    "#6A994E",  # hijau — sarapan (paling terlindungi)
    "#9B5DE5",  # ungu — kopi susu
]


def _format_rp(value: float) -> str:
    """Format nilai Rupiah menjadi string ringkas."""
    if value >= 1_000_000:
        return f"Rp {value/1_000_000:.1f}jt"
    return f"Rp {value:,.0f}"


# ---------------------------------------------------------------------------
# Tab 1 — Simulasi Satu Jalur
# ---------------------------------------------------------------------------

def plot_exchange_rate_path(exchange_rates: np.ndarray, initial_rate: float) -> go.Figure:
    """Grafik kurs harian untuk satu run (run pertama dari array)."""
    rates = exchange_rates[0]  # ambil run pertama
    days = np.arange(len(rates))
    pct_change = (rates - initial_rate) / initial_rate * 100

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=days, y=rates,
        mode="lines",
        line=dict(color="#E63946", width=2),
        name="Kurs USD/IDR",
        hovertemplate="Hari %{x}<br>Kurs: Rp %{y:,.0f}<extra></extra>",
    ))
    fig.add_hline(
        y=initial_rate,
        line=dict(color="gray", dash="dash", width=1),
        annotation_text="Kurs awal",
        annotation_position="right",
    )
    fig.update_layout(
        title="Pergerakan Kurs USD/IDR (satu jalur simulasi)",
        xaxis_title="Hari ke-",
        yaxis_title="Rupiah per USD",
        height=320,
        margin=dict(t=50, b=40),
        hovermode="x unified",
        template="plotly_white",
    )
    return fig


def plot_price_paths(prices: np.ndarray, names: list, base_prices: np.ndarray) -> go.Figure:
    """Grafik harga semua paket makan untuk satu run (run pertama)."""
    n_days = prices.shape[2] - 1
    days = np.arange(n_days + 1)

    fig = go.Figure()
    for i, (name, color) in enumerate(zip(names, MEAL_COLORS)):
        path = prices[0, i, :]
        fig.add_trace(go.Scatter(
            x=days, y=path,
            mode="lines",
            line=dict(color=color, width=2),
            name=name,
            hovertemplate=f"{name}<br>Hari %{{x}}: Rp %{{y:,.0f}}<extra></extra>",
        ))
    fig.update_layout(
        title="Simulasi Harga Paket Makan (satu jalur)",
        xaxis_title="Hari ke-",
        yaxis_title="Harga per porsi/gelas (Rp)",
        height=380,
        margin=dict(t=50, b=40),
        legend=dict(orientation="h", yanchor="bottom", y=-0.35, xanchor="left", x=0),
        hovermode="x unified",
        template="plotly_white",
    )
    return fig


# ---------------------------------------------------------------------------
# Tab 2 — Distribusi Monte Carlo
# ---------------------------------------------------------------------------

def plot_fan_chart(exchange_rates: np.ndarray, initial_rate: float,
                   max_paths: int = 200) -> go.Figure:
    """Fan chart: sampel jalur kurs dari semua run Monte Carlo."""
    n_runs, n_points = exchange_rates.shape
    days = np.arange(n_points)

    # ambil sampel acak agar tidak terlalu berat
    idx = np.random.default_rng(0).choice(n_runs, size=min(max_paths, n_runs),
                                          replace=False)
    sample = exchange_rates[idx]

    fig = go.Figure()

    # area P10-P90
    p10 = np.percentile(exchange_rates, 10, axis=0)
    p90 = np.percentile(exchange_rates, 90, axis=0)
    median = np.percentile(exchange_rates, 50, axis=0)

    fig.add_trace(go.Scatter(
        x=np.concatenate([days, days[::-1]]),
        y=np.concatenate([p90, p10[::-1]]),
        fill="toself",
        fillcolor="rgba(230,57,70,0.12)",
        line=dict(color="rgba(255,255,255,0)"),
        name="P10–P90 (80% run ada di sini)",
        hoverinfo="skip",
    ))

    # jalur individual (transparan)
    for row in sample:
        fig.add_trace(go.Scatter(
            x=days, y=row,
            mode="lines",
            line=dict(color="rgba(230,57,70,0.08)", width=1),
            showlegend=False,
            hoverinfo="skip",
        ))

    # median
    fig.add_trace(go.Scatter(
        x=days, y=median,
        mode="lines",
        line=dict(color="#E63946", width=2.5),
        name="Median",
        hovertemplate="Hari %{x}<br>Median: Rp %{y:,.0f}<extra></extra>",
    ))

    fig.add_hline(
        y=initial_rate,
        line=dict(color="gray", dash="dash", width=1),
        annotation_text="Kurs awal",
        annotation_position="right",
    )
    fig.update_layout(
        title=f"Fan Chart: {n_runs} jalur kurs Monte Carlo",
        xaxis_title="Hari ke-",
        yaxis_title="Rupiah per USD",
        height=360,
        margin=dict(t=50, b=40),
        template="plotly_white",
    )
    return fig


def plot_mc_histogram(final_increase: np.ndarray, names: list) -> go.Figure:
    """Histogram distribusi kenaikan harga semua paket dari Monte Carlo."""
    fig = make_subplots(
        rows=2, cols=3,
        subplot_titles=names,
        horizontal_spacing=0.10,
        vertical_spacing=0.18,
    )
    positions = [(1,1),(1,2),(1,3),(2,1),(2,2),(2,3)]

    for i, (name, color, (r, c)) in enumerate(zip(names, MEAL_COLORS, positions)):
        col_data = final_increase[:, i]
        mean_val = col_data.mean()
        fig.add_trace(
            go.Histogram(
                x=col_data,
                nbinsx=40,
                marker_color=color,
                opacity=0.75,
                name=name,
                showlegend=False,
                hovertemplate="Kenaikan: %{x:.1f}%<br>Frekuensi: %{y}<extra></extra>",
            ),
            row=r, col=c,
        )
        fig.add_vline(
            x=mean_val,
            line=dict(color="black", dash="dash", width=1.5),
            row=r, col=c,
            annotation_text=f"rata2 {mean_val:+.1f}%",
            annotation_font_size=10,
        )

    fig.update_layout(
        title="Distribusi Kenaikan Harga dari 1.000 Simulasi",
        height=480,
        margin=dict(t=60, b=40),
        template="plotly_white",
    )
    fig.update_xaxes(title_text="Kenaikan (%)")
    return fig


# ---------------------------------------------------------------------------
# Tab 3 — Perbandingan Skenario
# ---------------------------------------------------------------------------

def plot_scenario_comparison(scenario_summaries: dict) -> go.Figure:
    """Bar chart: rata-rata kenaikan per paket makan di semua skenario."""
    scenario_names = list(scenario_summaries.keys())
    # ambil nama barang dari skenario pertama
    meal_names = list(list(scenario_summaries.values())[0]["per_good"].keys())

    fig = go.Figure()
    scenario_colors = ["#457B9D", "#6A994E", "#F4A261", "#E63946", "#9B5DE5"]

    for sc_name, color in zip(scenario_names, scenario_colors):
        means = [
            scenario_summaries[sc_name]["per_good"][m]["mean"]
            for m in meal_names
        ]
        fig.add_trace(go.Bar(
            name=sc_name,
            x=meal_names,
            y=means,
            marker_color=color,
            hovertemplate="%{x}<br>+%{y:.2f}%<extra>" + sc_name + "</extra>",
        ))

    fig.update_layout(
        title="Perbandingan Kenaikan Harga Rata-rata per Skenario",
        barmode="group",
        xaxis_title="Paket Makan",
        yaxis_title="Rata-rata kenaikan (%)",
        height=420,
        margin=dict(t=60, b=80),
        legend=dict(orientation="h", yanchor="bottom", y=-0.30, xanchor="left", x=0),
        template="plotly_white",
    )
    return fig


def plot_basket_comparison(scenario_summaries: dict) -> go.Figure:
    """Bar chart horizontal: kenaikan total keranjang mingguan per skenario."""
    scenarios = list(scenario_summaries.keys())
    means = [scenario_summaries[sc]["basket"]["mean"] for sc in scenarios]
    p10s  = [scenario_summaries[sc]["basket"]["p10"]  for sc in scenarios]
    p90s  = [scenario_summaries[sc]["basket"]["p90"]  for sc in scenarios]
    colors = ["#457B9D", "#6A994E", "#F4A261", "#E63946", "#9B5DE5"]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        y=scenarios,
        x=means,
        orientation="h",
        marker_color=colors,
        error_x=dict(
            type="data",
            symmetric=False,
            array=[p90-m for p90, m in zip(p90s, means)],
            arrayminus=[m-p10 for p10, m in zip(p10s, means)],
            color="gray",
        ),
        hovertemplate="%{y}<br>Rata2: +%{x:.2f}%<extra></extra>",
    ))
    fig.update_layout(
        title="Kenaikan Total Keranjang Mingguan per Skenario",
        xaxis_title="Kenaikan biaya keranjang mingguan (%)",
        height=280,
        margin=dict(t=50, b=40),
        template="plotly_white",
    )
    return fig


# ---------------------------------------------------------------------------
# Tab 4 — Insight teks
# ---------------------------------------------------------------------------

def format_insight_text(summary: dict, goods: dict, days: int,
                        initial_rate: float, scenario_name: str) -> str:
    """Buat kalimat ringkasan insight dalam bahasa Indonesia sederhana."""
    basket = summary["basket"]
    most = summary["most_sensitive"]
    most_mean = summary["per_good"][most]["mean"]
    least = min(summary["per_good"], key=lambda k: summary["per_good"][k]["mean"])
    least_mean = summary["per_good"][least]["mean"]

    # hitung biaya keranjang mingguan
    base_basket = sum(
        goods[n]["base_price"] * goods[n]["quantity"] for n in goods
    )
    est_basket_after = base_basket * (1 + basket["mean"] / 100)

    lines = [
        f"**Skenario:** {scenario_name}",
        f"**Horizon simulasi:** {days} hari | **Jumlah simulasi:** 1.000 run",
        "",
        "---",
        "",
        f"Dalam simulasi ini, **biaya makan mingguan** (semua paket) "
        f"rata-rata naik **{basket['mean']:.1f}%** setelah {days} hari.",
        f"Dari {_format_rp(base_basket)}/minggu menjadi sekitar "
        f"**{_format_rp(est_basket_after)}/minggu**.",
        "",
        f"- Peluang biaya mingguan naik lebih dari 5%: **{basket['prob_gt_5']:.0f}%**",
        f"- Peluang biaya mingguan naik lebih dari 10%: **{basket['prob_gt_10']:.0f}%**",
        "",
        f"Paket paling terdampak: **{most}** (+{most_mean:.1f}% rata-rata)",
        f"Paket paling terlindungi: **{least}** (+{least_mean:.1f}% rata-rata)",
        "",
        "---",
        "",
        "> ⚠️ **Catatan penting:** Simulasi ini adalah alat edukasi, bukan prediksi "
        "harga. Dampak nyata bergantung pada banyak faktor di luar model ini "
        "(subsidi pemerintah, kebijakan BI, musim panen, dll.). "
        "Kenaikan kurs tidak otomatis membuat semua harga langsung naik — "
        "ada delay, stok penyangga, dan keputusan penjual yang menjadi penyangga.",
    ]
    return "\n".join(lines)
