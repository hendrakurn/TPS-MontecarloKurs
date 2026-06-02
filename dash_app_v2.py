"""
Simulasi Dampak Pelemahan Rupiah terhadap Harga Makan Sehari-hari
Aplikasi interaktif Dash dengan fitur:
- Animasi step-by-step simulasi
- Ensemble paths visualization (Monte Carlo)
- Keranjang belanja (makro view)
- Parameter real-time update

Cara menjalankan:
    python dash_app_v2.py

Buka browser di http://localhost:8050
"""

import os
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from dash import Dash, dcc, html, Input, Output, State, callback, ALL, callback_context
import dash_bootstrap_components as dbc
from datetime import datetime

from config.goods_params import GOODS
from config.scenarios import (
    SCENARIOS,
    DEFAULT_SCENARIO,
    DEFAULT_INITIAL_RATE,
    DEFAULT_LOGISTICS_SIGMA,
)
from simulation.monte_carlo import run_monte_carlo

# ============================================================================
# INITIALIZATION
# ============================================================================

app = Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
)

app.title = "Simulasi Kurs Rupiah & Harga Makan"

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================


def create_animated_kurs_chart(exchange_rates, initial_rate, days):
    """Create animated kurs chart dengan frame per hari."""
    run_0 = exchange_rates[0, :]
    days_array = np.arange(len(run_0))

    frames = []
    for day in range(len(run_0)):
        frame_data = [
            go.Scatter(
                x=days_array[:day+1],
                y=run_0[:day+1],
                mode='lines+markers',
                line=dict(color='#1f77b4', width=3),
                marker=dict(size=6),
                name='Kurs Actual',
                hovertemplate='Hari %{x}: Rp %{y:,.0f}<extra></extra>',
            )
        ]
        frames.append(go.Frame(data=frame_data, name=str(day)))

    fig = go.Figure(
        data=[
            go.Scatter(
                x=[0],
                y=[run_0[0]],
                mode='lines+markers',
                line=dict(color='#1f77b4', width=3),
                marker=dict(size=6),
                name='Kurs Actual',
                hovertemplate='Hari %{x}: Rp %{y:,.0f}<extra></extra>',
            ),
            go.Scatter(
                x=[0, days],
                y=[initial_rate, initial_rate],
                mode='lines',
                line=dict(color='gray', width=1, dash='dash'),
                name='Kurs Awal',
                hoverinfo='skip',
            )
        ],
        frames=frames,
    )

    fig.update_layout(
        title="📈 Pergerakan Kurs USD/IDR (Animasi)",
        xaxis_title="Hari",
        yaxis_title="Kurs (Rp/USD)",
        height=500,
        hovermode='x unified',
        showlegend=True,
        template='plotly_white',
        updatemenus=[
            dict(
                type="buttons",
                direction="left",
                buttons=[
                    dict(
                        args=[None, {"frame": {"duration": 100, "redraw": True},
                                    "fromcurrent": True}],
                        label="▶ Play",
                        method="animate"
                    ),
                    dict(
                        args=[[None], {"frame": {"duration": 0, "redraw": True},
                                      "mode": "immediate",
                                      "transition": {"duration": 0}}],
                        label="⏸ Pause",
                        method="animate"
                    ),
                    dict(
                        args=[[None], {"frame": {"duration": 0, "redraw": True},
                                      "mode": "immediate",
                                      "transition": {"duration": 0}}],
                        label="↻ Reset",
                        method="animate"
                    ),
                ],
                x=0.0,
                y=1.15,
                xanchor="left",
                yanchor="top",
            )
        ],
    )

    fig.update_xaxes(range=[0, days], showgrid=True, gridwidth=1, gridcolor='LightGray')
    return fig


def create_animated_price_chart(prices, names, base_prices, days):
    """Create animated price chart untuk semua paket."""
    run_0_prices = prices[0, :, :]
    days_array = np.arange(days + 1)
    colors = px.colors.qualitative.Set1

    frames = []
    for day in range(days + 1):
        frame_data = []
        for i, name in enumerate(names):
            frame_data.append(
                go.Scatter(
                    x=days_array[:day+1],
                    y=run_0_prices[i, :day+1],
                    mode='lines+markers',
                    name=name,
                    line=dict(color=colors[i % len(colors)], width=2),
                    marker=dict(size=4),
                    hovertemplate=f'{name}<br>Hari %{{x}}: Rp %{{y:,.0f}}<extra></extra>',
                )
            )
        frames.append(go.Frame(data=frame_data, name=str(day)))

    fig = go.Figure(
        data=[
            go.Scatter(
                x=[0],
                y=[run_0_prices[i, 0]],
                mode='lines+markers',
                name=names[i],
                line=dict(color=colors[i % len(colors)], width=2),
                marker=dict(size=4),
                hovertemplate=f'{names[i]}<br>Hari %{{x}}: Rp %{{y:,.0f}}<extra></extra>',
            )
            for i in range(len(names))
        ],
        frames=frames,
    )

    fig.update_layout(
        title="🍽️ Pergerakan Harga Paket Makan (Animasi)",
        xaxis_title="Hari",
        yaxis_title="Harga (Rp)",
        height=500,
        hovermode='x unified',
        showlegend=True,
        template='plotly_white',
        updatemenus=[
            dict(
                type="buttons",
                direction="left",
                buttons=[
                    dict(
                        args=[None, {"frame": {"duration": 100, "redraw": True},
                                    "fromcurrent": True}],
                        label="▶ Play",
                        method="animate"
                    ),
                    dict(
                        args=[[None], {"frame": {"duration": 0, "redraw": True},
                                      "mode": "immediate",
                                      "transition": {"duration": 0}}],
                        label="⏸ Pause",
                        method="animate"
                    ),
                    dict(
                        args=[[None], {"frame": {"duration": 0, "redraw": True},
                                      "mode": "immediate",
                                      "transition": {"duration": 0}}],
                        label="↻ Reset",
                        method="animate"
                    ),
                ],
                x=0.0,
                y=1.15,
                xanchor="left",
                yanchor="top",
            )
        ],
    )

    fig.update_xaxes(range=[0, days], showgrid=True, gridwidth=1, gridcolor='LightGray')
    return fig


def create_ensemble_paths_chart_per_paket(prices, names, base_prices, days, n_runs=100):
    """
    Create ensemble paths visualization PER PAKET (separate charts).

    Returns dict dengan key = nama paket, value = go.Figure
    """
    n_days = days + 1
    days_array = np.arange(n_days)

    figures = {}

    # Untuk setiap paket, buat chart terpisah
    for paket_idx, name in enumerate(names):
        prices_paket = prices[:, paket_idx, :]  # (n_runs, n_days)

        # Compute percentiles
        p5 = np.percentile(prices_paket, 5, axis=0)
        p50 = np.percentile(prices_paket, 50, axis=0)
        p95 = np.percentile(prices_paket, 95, axis=0)

        fig = go.Figure()

        # Add ensemble paths (thin grey lines)
        for run in range(min(n_runs, prices_paket.shape[0])):
            fig.add_trace(
                go.Scatter(
                    x=days_array,
                    y=prices_paket[run, :],
                    mode='lines',
                    name=None,
                    line=dict(color='rgba(150, 150, 150, 0.15)', width=0.8),
                    hoverinfo='skip',
                    showlegend=False,
                )
            )

        # Add percentile lines (thick, colored)
        fig.add_trace(
            go.Scatter(
                x=days_array,
                y=p95,
                mode='lines',
                name=f'P95 (Berat)',
                line=dict(color='#d62728', width=2.5),
                hovertemplate=f'Hari %{{x}}: Rp %{{y:,.0f}}<extra></extra>',
            )
        )

        fig.add_trace(
            go.Scatter(
                x=days_array,
                y=p50,
                mode='lines',
                name=f'P50 (Median)',
                line=dict(color='#ff7f0e', width=2.5),
                hovertemplate=f'Hari %{{x}}: Rp %{{y:,.0f}}<extra></extra>',
            )
        )

        fig.add_trace(
            go.Scatter(
                x=days_array,
                y=p5,
                mode='lines',
                name=f'P5 (Baik)',
                line=dict(color='#2ca02c', width=2.5),
                hovertemplate=f'Hari %{{x}}: Rp %{{y:,.0f}}<extra></extra>',
            )
        )

        # Add baseline
        base_price = base_prices[paket_idx]
        fig.add_hline(
            y=base_price,
            line_dash="dash",
            line_color="gray",
            annotation_text="Baseline",
            annotation_position="right",
        )

        fig.update_layout(
            title=f"🍽️ {name}",
            xaxis_title="Hari",
            yaxis_title="Harga (Rp)",
            height=400,
            hovermode='x unified',
            template='plotly_white',
            showlegend=True,
        )

        fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='LightGray')

        figures[name] = fig

    return figures


def create_ensemble_basket_chart(prices, quantities, base_prices, days, n_runs=100):
    """
    Ensemble paths untuk KERANJANG BELANJA (agregasi semua paket).
    """
    n_days = days + 1
    days_array = np.arange(n_days)

    # Hitung biaya keranjang per hari: (n_runs, n_days)
    basket_cost = (prices * quantities[np.newaxis, :, np.newaxis]).sum(axis=1)  # (n_runs, n_days)
    base_basket = (base_prices * quantities).sum()

    # Compute percentiles
    p5 = np.percentile(basket_cost, 5, axis=0)
    p50 = np.percentile(basket_cost, 50, axis=0)
    p95 = np.percentile(basket_cost, 95, axis=0)

    fig = go.Figure()

    # Add ensemble paths
    for run in range(min(n_runs, basket_cost.shape[0])):
        fig.add_trace(
            go.Scatter(
                x=days_array,
                y=basket_cost[run, :],
                mode='lines',
                name=None,
                line=dict(color='rgba(150, 150, 150, 0.15)', width=0.8),
                hoverinfo='skip',
                showlegend=False,
            )
        )

    # Add percentile lines
    fig.add_trace(
        go.Scatter(
            x=days_array,
            y=p95,
            mode='lines',
            name='P95 (Skenario Berat)',
            line=dict(color='#d62728', width=3),
            hovertemplate='Hari %{x}: Rp %{y:,.0f}<extra></extra>',
        )
    )

    fig.add_trace(
        go.Scatter(
            x=days_array,
            y=p50,
            mode='lines',
            name='P50 (Median)',
            line=dict(color='#ff7f0e', width=3),
            hovertemplate='Hari %{x}: Rp %{y:,.0f}<extra></extra>',
        )
    )

    fig.add_trace(
        go.Scatter(
            x=days_array,
            y=p5,
            mode='lines',
            name='P5 (Skenario Baik)',
            line=dict(color='#2ca02c', width=3),
            hovertemplate='Hari %{x}: Rp %{y:,.0f}<extra></extra>',
        )
    )

    # Add baseline
    fig.add_hline(
        y=base_basket,
        line_dash="dash",
        line_color="gray",
        annotation_text="Baseline",
        annotation_position="right",
    )

    fig.update_layout(
        title=f"🛒 Ensemble Keranjang Belanja Mingguan (Jalan: {min(n_runs, basket_cost.shape[0])}) + Percentile",
        xaxis_title="Hari",
        yaxis_title="Total Biaya Mingguan (Rp)",
        height=600,
        hovermode='x unified',
        template='plotly_white',
    )

    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor='LightGray')
    return fig


def create_summary_metrics(summary, goods, days, initial_rate, scenario_name):
    """Create summary metrics cards."""
    basket = summary['basket']

    return dbc.Container(
        dbc.Row([
            dbc.Col(
                dbc.Card([
                    dbc.CardBody([
                        html.H6("Kenaikan Keranjang (Rata-rata)", className="card-title"),
                        html.H3(f"+{basket['mean']:.1f}%", className="text-primary"),
                        html.Small(f"P5: {basket['p10']:.1f}%, P95: {basket['p90']:.1f}%"),
                    ])
                ]),
                width=3,
            ),
            dbc.Col(
                dbc.Card([
                    dbc.CardBody([
                        html.H6("Peluang Keranjang >5%", className="card-title"),
                        html.H3(f"{basket['prob_gt_5']:.0f}%", className="text-success"),
                    ])
                ]),
                width=3,
            ),
            dbc.Col(
                dbc.Card([
                    dbc.CardBody([
                        html.H6("Paket Paling Terdampak", className="card-title"),
                        html.H3(f"{summary['most_sensitive']}", className="text-danger"),
                        html.Small(f"+{summary['per_good'][summary['most_sensitive']]['mean']:.1f}%"),
                    ])
                ]),
                width=3,
            ),
            dbc.Col(
                dbc.Card([
                    dbc.CardBody([
                        html.H6("Skenario", className="card-title"),
                        html.H5(scenario_name, className="text-info"),
                    ])
                ]),
                width=3,
            ),
        ], className="g-3 mb-4"),
        fluid=True,
    )


# ============================================================================
# LAYOUT
# ============================================================================

app.layout = dbc.Container([
    # Header
    dbc.Row([
        dbc.Col([
            html.H1("🍽️ Simulasi Kurs Rupiah & Harga Makan", className="mb-2"),
            html.P(
                "Eksplorasi bagaimana pelemahan rupiah menyebabkan harga makan naik. "
                "Ubah parameter untuk simulasi, lalu jalankan Monte Carlo untuk distribusi.",
                className="text-muted"
            ),
        ], width=10),
    ], className="mb-4 mt-4"),

    dbc.Row([
        # SIDEBAR
        dbc.Col([
            html.H5("⚙️ Parameter Simulasi", className="mb-3"),

            html.Label("Skenario Kurs:", className="fw-bold"),
            dcc.Dropdown(
                id='scenario-dropdown',
                options=[
                    {"label": name, "value": name}
                    for name in SCENARIOS.keys()
                ],
                value=DEFAULT_SCENARIO,
                clearable=False,
            ),
            html.Div(
                id='scenario-description',
                className="small text-muted mt-2 mb-3",
            ),

            html.Label("Kurs Awal (Rp/USD):", className="fw-bold mt-3"),
            dcc.Slider(
                id='initial-rate-slider',
                min=14_000,
                max=18_000,
                step=100,
                value=DEFAULT_INITIAL_RATE,
                marks={14_000: '14k', 16_000: '16k', 18_000: '18k'},
                tooltip={"placement": "bottom", "always_visible": True},
            ),

            html.Label("Durasi Simulasi (hari):", className="fw-bold mt-3"),
            dcc.Slider(
                id='days-slider',
                min=30,
                max=90,
                step=10,
                value=60,
                marks={30: '30', 60: '60', 90: '90'},
                tooltip={"placement": "bottom", "always_visible": True},
            ),

            html.Label("Jumlah Monte Carlo Runs:", className="fw-bold mt-3"),
            dcc.Slider(
                id='n-runs-slider',
                min=100,
                max=1000,
                step=100,
                value=500,
                marks={100: '100', 500: '500', 1000: '1000'},
                tooltip={"placement": "bottom", "always_visible": True},
            ),

            html.Label("Volatilitas Logistik:", className="fw-bold mt-3"),
            dcc.Slider(
                id='logistics-sigma-slider',
                min=0.001,
                max=0.010,
                step=0.001,
                value=DEFAULT_LOGISTICS_SIGMA,
                marks={0.001: '0.001', 0.005: '0.005', 0.010: '0.010'},
                tooltip={"placement": "bottom", "always_visible": True},
            ),

            # Sensitivity controls
            html.Hr(),
            html.Label("📊 Sensitivitas Paket (opsional):", className="fw-bold"),
            html.Div(id='sensitivity-sliders', className="mt-2"),

            html.Hr(),
            dbc.Button(
                "🎲 Jalankan Monte Carlo",
                id='run-mc-button',
                color="primary",
                size="lg",
                className="w-100 mb-3",
            ),

            html.Div(
                id='mc-status',
                className="small text-muted",
            ),

        ], width=3, className="bg-light p-4 rounded"),

        # MAIN CONTENT
        dbc.Col([
            # Summary Metrics
            html.Div(id='summary-metrics', className="mb-4"),

            # Tabs
            dcc.Tabs(
                id='tabs',
                value='tab-1',
                children=[
                    dcc.Tab(
                        label='📈 Simulasi Single-Run (Animasi)',
                        value='tab-1',
                        children=[
                            dbc.Row([
                                dbc.Col([
                                    dcc.Loading(
                                        dcc.Graph(id='animated-kurs-chart'),
                                        type='default',
                                    ),
                                ]),
                            ]),
                            dbc.Row([
                                dbc.Col([
                                    dcc.Loading(
                                        dcc.Graph(id='animated-price-chart'),
                                        type='default',
                                    ),
                                ]),
                            ]),
                        ]
                    ),
                    dcc.Tab(
                        label='📊 Monte Carlo: Paket Makan',
                        value='tab-2',
                        children=[
                            dbc.Row([
                                dbc.Col([
                                    html.Div(id='ensemble-paket-charts-container'),
                                ], width=12),
                            ]),
                        ]
                    ),
                    dcc.Tab(
                        label='🛒 Monte Carlo: Keranjang Belanja',
                        value='tab-3',
                        children=[
                            dbc.Row([
                                dbc.Col([
                                    dcc.Loading(
                                        dcc.Graph(id='ensemble-basket-chart'),
                                        type='default',
                                    ),
                                ]),
                            ]),
                        ]
                    ),
                    dcc.Tab(
                        label='📖 Statistik & Info',
                        value='tab-4',
                        children=[
                            dbc.Row([
                                dbc.Col([
                                    html.H5("📋 Statistik per Paket Makan"),
                                    html.Div(id='stats-table-paket'),
                                ]),
                            ]),
                            dbc.Row([
                                dbc.Col([
                                    html.Hr(),
                                    html.H5("🛒 Statistik Keranjang Belanja"),
                                    html.Div(id='stats-table-basket'),
                                ]),
                            ]),
                        ]
                    ),
                ],
            ),
        ], width=9),
    ], className="g-4"),

    # Hidden stores untuk cache hasil
    dcc.Store(id='simulation-single-run-store'),
    dcc.Store(id='simulation-mc-store'),

], fluid=True, className="py-4")


# ============================================================================
# CALLBACKS
# ============================================================================

# Callback untuk update scenario description
@callback(
    Output('scenario-description', 'children'),
    Input('scenario-dropdown', 'value'),
)
def update_scenario_description(scenario_name):
    sc = SCENARIOS.get(scenario_name, {})
    return sc.get('deskripsi', 'N/A')


# Callback untuk generate sensitivity sliders
@callback(
    Output('sensitivity-sliders', 'children'),
    Input('scenario-dropdown', 'value'),
)
def generate_sensitivity_sliders(_):
    return [
        html.Div([
            html.Label(f"{name}:", className="small fw-bold mt-2"),
            dcc.Slider(
                id={'type': 'sensitivity-slider', 'index': name},
                min=0.05,
                max=0.90,
                step=0.05,
                value=GOODS[name]['sensitivity'],
                marks={0.05: '0.05', 0.50: '0.50', 0.90: '0.90'},
                tooltip={"placement": "bottom", "always_visible": True},
            ),
        ])
        for name in GOODS.keys()
    ]


# Callback untuk run single-run simulasi (auto saat parameter berubah)
@callback(
    [
        Output('simulation-single-run-store', 'data'),
        Output('animated-kurs-chart', 'figure'),
        Output('animated-price-chart', 'figure'),
    ],
    [
        Input('scenario-dropdown', 'value'),
        Input('initial-rate-slider', 'value'),
        Input('days-slider', 'value'),
        Input('logistics-sigma-slider', 'value'),
    ],
    [
        State({'type': 'sensitivity-slider', 'index': ALL}, 'value'),
        State({'type': 'sensitivity-slider', 'index': ALL}, 'id'),
    ],
    prevent_initial_call=False,
)
def update_single_run(
    scenario_name, initial_rate, days, logistics_sigma,
    sensitivity_values, sensitivity_ids,
):
    """Run single simulasi (run pertama dari Monte Carlo)."""

    # Reconstruct sensitivities dict
    custom_sensitivity = {}
    if sensitivity_ids and sensitivity_values:
        for sid, sval in zip(sensitivity_ids, sensitivity_values):
            custom_sensitivity[sid['index']] = sval
    else:
        custom_sensitivity = {name: GOODS[name]['sensitivity'] for name in GOODS}

    # Prepare goods
    goods_runtime = {
        name: {**GOODS[name], 'sensitivity': custom_sensitivity.get(name, GOODS[name]['sensitivity'])}
        for name in GOODS
    }

    # Run simulasi (hanya 1 run, seed=0 untuk reproducible)
    sc = SCENARIOS[scenario_name]
    result = run_monte_carlo(
        mu=sc['mu'],
        sigma=sc['sigma'],
        goods=goods_runtime,
        initial_rate=initial_rate,
        logistics_sigma=logistics_sigma,
        days=days,
        n_runs=1,
        seed=0,
    )

    exchange_rates = result['exchange_rates']
    prices = result['prices']
    names = result['names']
    base_prices = np.array([GOODS[n]['base_price'] for n in names])

    # Create figures
    kurs_fig = create_animated_kurs_chart(exchange_rates, initial_rate, days)
    price_fig = create_animated_price_chart(prices, names, base_prices, days)

    # Store data untuk callback lain
    store_data = {
        'names': names,
        'base_prices': base_prices.tolist(),
        'quantities': [GOODS[n]['quantity'] for n in names],
        'scenario_name': scenario_name,
        'initial_rate': initial_rate,
        'days': days,
        'logistics_sigma': logistics_sigma,
        'sensitivities': custom_sensitivity,
    }

    return store_data, kurs_fig, price_fig


# Callback untuk run Monte Carlo (triggered by button OR parameter changes)
@callback(
    [
        Output('simulation-mc-store', 'data'),
        Output('mc-status', 'children'),
        Output('summary-metrics', 'children'),
        Output('ensemble-paket-charts-container', 'children'),
        Output('ensemble-basket-chart', 'figure'),
        Output('stats-table-paket', 'children'),
        Output('stats-table-basket', 'children'),
    ],
    [
        Input('run-mc-button', 'n_clicks'),
        Input('scenario-dropdown', 'value'),  # Auto-trigger saat scenario berubah
        Input('days-slider', 'value'),        # Auto-trigger saat durasi berubah
        Input('n-runs-slider', 'value'),      # Auto-trigger saat n_runs berubah
    ],
    [
        State('initial-rate-slider', 'value'),
        State('logistics-sigma-slider', 'value'),
        State({'type': 'sensitivity-slider', 'index': ALL}, 'value'),
        State({'type': 'sensitivity-slider', 'index': ALL}, 'id'),
    ],
    prevent_initial_call=False,
)
def run_monte_carlo_sim(
    n_clicks, scenario_name, days, n_runs,
    initial_rate, logistics_sigma,
    sensitivity_values, sensitivity_ids,
):
    """Run Monte Carlo simulasi saat button diklik ATAU scenario/days/n_runs berubah."""

    # Reconstruct sensitivities
    custom_sensitivity = {}
    if sensitivity_ids and sensitivity_values:
        for sid, sval in zip(sensitivity_ids, sensitivity_values):
            custom_sensitivity[sid['index']] = sval
    else:
        custom_sensitivity = {name: GOODS[name]['sensitivity'] for name in GOODS}

    # Prepare goods
    goods_runtime = {
        name: {**GOODS[name], 'sensitivity': custom_sensitivity.get(name, GOODS[name]['sensitivity'])}
        for name in GOODS
    }

    # Run Monte Carlo
    sc = SCENARIOS[scenario_name]
    result = run_monte_carlo(
        mu=sc['mu'],
        sigma=sc['sigma'],
        goods=goods_runtime,
        initial_rate=initial_rate,
        logistics_sigma=logistics_sigma,
        days=days,
        n_runs=n_runs,
        seed=42,
    )

    names = result['names']
    prices = result['prices']
    base_prices = np.array([GOODS[n]['base_price'] for n in names])
    quantities = np.array([GOODS[n]['quantity'] for n in names])
    summary = result['summary']
    final_increase = result['final_increase']

    # Metrics
    metrics = create_summary_metrics(summary, goods_runtime, days, initial_rate, scenario_name)

    # Status
    now = datetime.now().strftime("%H:%M:%S")
    status_text = f"✓ Monte Carlo selesai ({n_runs} runs) pada {now}"

    # Create figures - separate chart per paket
    ensemble_paket_figs_dict = create_ensemble_paths_chart_per_paket(prices, names, base_prices, days, n_runs)

    # Convert to list of dcc.Graph components (2x3 grid layout)
    ensemble_paket_charts = []
    for i in range(0, len(names), 2):
        row_cols = []
        for j in range(2):
            if i + j < len(names):
                paket_name = names[i + j]
                row_cols.append(
                    dbc.Col([
                        dcc.Loading(
                            dcc.Graph(figure=ensemble_paket_figs_dict[paket_name]),
                            type='default',
                        ),
                    ], width=6),
                )
        ensemble_paket_charts.append(dbc.Row(row_cols, className="g-3 mb-3"))

    ensemble_paket_charts_container = html.Div(ensemble_paket_charts)

    ensemble_basket_fig = create_ensemble_basket_chart(prices, quantities, base_prices, days, n_runs)

    # Create stats tables
    stat_rows_paket = []
    for i, name in enumerate(names):
        s = summary['per_good'][name]
        base = GOODS[name]['base_price']
        est_mean = base * (1 + s['mean'] / 100)
        stat_rows_paket.append(
            html.Tr([
                html.Td(name, className="fw-bold"),
                html.Td(f"Rp {base:,.0f}"),
                html.Td(f"Rp {est_mean:,.0f}"),
                html.Td(f"{s['mean']:+.1f}%", className="text-danger fw-bold" if s['mean'] > 5 else ""),
                html.Td(f"P5: {s['p10']:.1f}%"),
                html.Td(f"P95: {s['p90']:.1f}%"),
                html.Td(f"{s['prob_gt_5']:.0f}%"),
            ])
        )

    stats_table_paket = html.Table([
        html.Thead(
            html.Tr([
                html.Th("Paket Makan", className="text-start"),
                html.Th("Harga Awal"),
                html.Th("Rata-rata Akhir"),
                html.Th("Perubahan"),
                html.Th("P5"),
                html.Th("P95"),
                html.Th("P(>5%)"),
            ])
        ),
        html.Tbody(stat_rows_paket),
    ], className="table table-sm table-striped mt-3")

    # Basket stats
    basket_cost = (prices * quantities[np.newaxis, :, np.newaxis]).sum(axis=1)
    base_basket = (base_prices * quantities).sum()
    basket_increase = (basket_cost[:, -1] - base_basket) / base_basket * 100

    stat_rows_basket = [
        html.Tr([
            html.Td("Keranjang Belanja Mingguan", className="fw-bold"),
            html.Td(f"Rp {base_basket:,.0f}"),
            html.Td(f"Rp {np.mean(basket_cost[:, -1]):,.0f}"),
            html.Td(f"{np.mean(basket_increase):+.1f}%", className="text-danger fw-bold"),
            html.Td(f"P5: {np.percentile(basket_increase, 5):.1f}%"),
            html.Td(f"P95: {np.percentile(basket_increase, 95):.1f}%"),
            html.Td(f"{np.mean(basket_increase > 5)*100:.0f}%"),
        ])
    ]

    stats_table_basket = html.Table([
        html.Thead(
            html.Tr([
                html.Th("Item", className="text-start"),
                html.Th("Baseline"),
                html.Th("Rata-rata Akhir"),
                html.Th("Perubahan"),
                html.Th("P5"),
                html.Th("P95"),
                html.Th("P(>5%)"),
            ])
        ),
        html.Tbody(stat_rows_basket),
    ], className="table table-sm table-striped mt-3")

    return None, status_text, metrics, ensemble_paket_charts_container, ensemble_basket_fig, stats_table_paket, stats_table_basket


# ============================================================================
# RUN
# ============================================================================

if __name__ == '__main__':
    # Support for environment-based PORT (for deployment)
    port = int(os.environ.get('PORT', 8050))
    debug = os.environ.get('DEBUG', 'False').lower() == 'true'
    app.run(debug=debug, port=port, host='0.0.0.0')
