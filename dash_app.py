"""
Simulasi Dampak Pelemahan Rupiah terhadap Harga Makan Sehari-hari
Aplikasi interaktif berbasis Dash dengan animasi step-by-step.

Cara menjalankan:
    python dash_app.py

Kemudian buka browser di http://localhost:8050
"""

import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from dash import Dash, dcc, html, Input, Output, State, callback, ALL
import dash_bootstrap_components as dbc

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
    """
    Create animated kurs chart dengan frame per hari.

    Args:
        exchange_rates: (n_runs, days+1) array
        initial_rate: initial kurs
        days: jumlah hari simulasi

    Returns:
        go.Figure dengan animation frames
    """
    # Ambil run pertama untuk animasi
    run_0 = exchange_rates[0, :]  # (days+1,)
    days_array = np.arange(len(run_0))

    # Create frames untuk setiap hari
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

    # Create initial figure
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
            # Add hline untuk initial rate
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


def create_animated_price_chart(prices, names, exchange_rates, initial_rate, base_prices, days):
    """
    Create animated price chart untuk semua paket.
    Prices bergerak bersamaan dengan kurs (dengan lag).

    Args:
        prices: (n_runs, n_goods, days+1) array
        names: list nama paket
        exchange_rates: (n_runs, days+1)
        initial_rate: initial kurs
        base_prices: (n_goods,) initial prices
        days: jumlah hari

    Returns:
        go.Figure dengan animation frames
    """
    # Ambil run pertama
    run_0_prices = prices[0, :, :]  # (n_goods, days+1)
    days_array = np.arange(days + 1)

    # Tentukan warna untuk setiap paket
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

    # Initial figure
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


def create_mc_histogram(final_increase, names):
    """
    Create histogram distribusi kenaikan harga Monte Carlo.
    """
    fig = go.Figure()

    colors = px.colors.qualitative.Set1
    for i, name in enumerate(names):
        fig.add_trace(
            go.Histogram(
                x=final_increase[:, i],
                name=name,
                opacity=0.7,
                nbinsx=20,
                marker=dict(color=colors[i % len(colors)]),
                hovertemplate=f'{name}<br>Kenaikan: %{{x:.1f}}%<br>Frekuensi: %{{y}}<extra></extra>',
            )
        )

    fig.update_layout(
        title="📊 Distribusi Kenaikan Harga (Monte Carlo)",
        xaxis_title="Kenaikan Harga (%)",
        yaxis_title="Frekuensi",
        height=500,
        barmode='overlay',
        hovermode='x unified',
        template='plotly_white',
    )

    return fig


def create_fan_chart(exchange_rates, initial_rate, days):
    """
    Create fan chart dengan percentile bands.
    """
    percentiles = [10, 25, 50, 75, 90]
    days_array = np.arange(days + 1)

    fig = go.Figure()

    # Compute percentile per hari
    median = np.percentile(exchange_rates, 50, axis=0)
    p90 = np.percentile(exchange_rates, 90, axis=0)
    p10 = np.percentile(exchange_rates, 10, axis=0)
    p75 = np.percentile(exchange_rates, 75, axis=0)
    p25 = np.percentile(exchange_rates, 25, axis=0)

    # Add bands
    fig.add_trace(
        go.Scatter(
            x=days_array, y=p90,
            fill=None,
            mode='lines',
            line_color='rgba(0,0,0,0)',
            showlegend=False,
            hoverinfo='skip',
        )
    )

    fig.add_trace(
        go.Scatter(
            x=days_array, y=p10,
            fillcolor='rgba(31, 119, 180, 0.3)',
            fill='tonexty',
            mode='lines',
            line_color='rgba(0,0,0,0)',
            name='10-90 percentile',
            hoverinfo='skip',
        )
    )

    fig.add_trace(
        go.Scatter(
            x=days_array, y=p75,
            fill=None,
            mode='lines',
            line_color='rgba(0,0,0,0)',
            showlegend=False,
            hoverinfo='skip',
        )
    )

    fig.add_trace(
        go.Scatter(
            x=days_array, y=p25,
            fillcolor='rgba(31, 119, 180, 0.5)',
            fill='tonexty',
            mode='lines',
            line_color='rgba(0,0,0,0)',
            name='25-75 percentile',
            hoverinfo='skip',
        )
    )

    # Add median
    fig.add_trace(
        go.Scatter(
            x=days_array, y=median,
            mode='lines',
            name='Median',
            line=dict(color='#1f77b4', width=3),
            hovertemplate='Hari %{x}: Rp %{y:,.0f}<extra></extra>',
        )
    )

    # Add initial line
    fig.add_hline(
        y=initial_rate,
        line_dash="dash",
        line_color="gray",
        annotation_text="Kurs Awal",
        annotation_position="right",
    )

    fig.update_layout(
        title="📈 Fan Chart: Rentang Prediksi Kurs",
        xaxis_title="Hari",
        yaxis_title="Kurs (Rp/USD)",
        height=500,
        hovermode='x unified',
        template='plotly_white',
    )

    fig.update_xaxes(range=[0, days])

    return fig


def create_summary_metrics(summary, goods, days, initial_rate, scenario_name):
    """
    Create summary metrics cards.
    """
    basket = summary['basket']

    return dbc.Container(
        dbc.Row([
            dbc.Col(
                dbc.Card([
                    dbc.CardBody([
                        html.H6("Kenaikan Keranjang", className="card-title"),
                        html.H3(f"+{basket['mean']:.1f}%", className="text-primary"),
                        html.Small(f"P10: {basket['p10']:.1f}%, P90: {basket['p90']:.1f}%"),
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
                "Ubah parameter di sidebar untuk melihat efeknya secara real-time.",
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
            html.Div(
                id='last-update-time',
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
                        label='📈 Simulasi Animasi',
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
                        label='📊 Distribusi Monte Carlo',
                        value='tab-2',
                        children=[
                            dbc.Row([
                                dbc.Col([
                                    dcc.Loading(
                                        dcc.Graph(id='fan-chart'),
                                        type='default',
                                    ),
                                ]),
                            ]),
                            dbc.Row([
                                dbc.Col([
                                    dcc.Loading(
                                        dcc.Graph(id='mc-histogram'),
                                        type='default',
                                    ),
                                ]),
                            ]),
                        ]
                    ),
                    dcc.Tab(
                        label='📖 Info & Hasil',
                        value='tab-3',
                        children=[
                            dbc.Row([
                                dbc.Col([
                                    html.H5("📋 Statistik per Paket Makan"),
                                    html.Div(id='stats-table'),
                                ]),
                            ]),
                        ]
                    ),
                ],
            ),
        ], width=9),
    ], className="g-4"),

    # Hidden store untuk cache simulation result
    dcc.Store(id='simulation-result-store'),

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
    Input('scenario-dropdown', 'value'),  # Dummy input untuk trigger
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


# Main callback untuk run simulasi dan update semua charts
@callback(
    [
        Output('simulation-result-store', 'data'),
        Output('last-update-time', 'children'),
        Output('summary-metrics', 'children'),
        Output('animated-kurs-chart', 'figure'),
        Output('animated-price-chart', 'figure'),
        Output('fan-chart', 'figure'),
        Output('mc-histogram', 'figure'),
        Output('stats-table', 'children'),
    ],
    [
        Input('scenario-dropdown', 'value'),
        Input('initial-rate-slider', 'value'),
        Input('days-slider', 'value'),
        Input('n-runs-slider', 'value'),
        Input('logistics-sigma-slider', 'value'),
    ],
    [
        State({'type': 'sensitivity-slider', 'index': ALL}, 'value'),
        State({'type': 'sensitivity-slider', 'index': ALL}, 'id'),
    ],
    prevent_initial_call=False,
)
def update_all(
    scenario_name, initial_rate, days, n_runs, logistics_sigma,
    sensitivity_values, sensitivity_ids,
):
    """
    Main callback yang run simulasi dan update semua charts.
    Called whenever parameter berubah.
    """
    from datetime import datetime

    # Reconstruct sensitivities dict
    custom_sensitivity = {}
    if sensitivity_ids and sensitivity_values:
        for sid, sval in zip(sensitivity_ids, sensitivity_values):
            custom_sensitivity[sid['index']] = sval
    else:
        # Default
        custom_sensitivity = {name: GOODS[name]['sensitivity'] for name in GOODS}

    # Prepare goods dengan custom sensitivity
    goods_runtime = {
        name: {**GOODS[name], 'sensitivity': custom_sensitivity.get(name, GOODS[name]['sensitivity'])}
        for name in GOODS
    }

    # Run simulasi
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

    exchange_rates = result['exchange_rates']
    prices = result['prices']
    names = result['names']
    base_prices = np.array([GOODS[n]['base_price'] for n in names])
    summary = result['summary']
    final_increase = result['final_increase']

    # Update timestamp
    now = datetime.now().strftime("%H:%M:%S")
    update_text = f"✓ Update terakhir: {now}"

    # Create metrics
    metrics = create_summary_metrics(summary, goods_runtime, days, initial_rate, scenario_name)

    # Create figures
    kurs_fig = create_animated_kurs_chart(exchange_rates, initial_rate, days)
    price_fig = create_animated_price_chart(prices, names, exchange_rates, initial_rate, base_prices, days)
    fan_fig = create_fan_chart(exchange_rates, initial_rate, days)
    hist_fig = create_mc_histogram(final_increase, names)

    # Create stats table
    stat_rows = []
    for name in names:
        s = summary['per_good'][name]
        base = GOODS[name]['base_price']
        est_mean = base * (1 + s['mean'] / 100)
        stat_rows.append(
            html.Tr([
                html.Td(name, className="fw-bold"),
                html.Td(f"Rp {base:,.0f}"),
                html.Td(f"Rp {est_mean:,.0f}"),
                html.Td(f"{s['mean']:+.1f}%", className="text-danger fw-bold" if s['mean'] > 5 else ""),
                html.Td(f"P10: {s['p10']:.1f}%"),
                html.Td(f"P90: {s['p90']:.1f}%"),
                html.Td(f"{s['prob_gt_5']:.0f}%"),
            ])
        )

    stats_table = html.Table([
        html.Thead(
            html.Tr([
                html.Th("Paket Makan", className="text-start"),
                html.Th("Harga Awal"),
                html.Th("Rata-rata Akhir"),
                html.Th("Perubahan"),
                html.Th("P10"),
                html.Th("P90"),
                html.Th("P(>5%)"),
            ])
        ),
        html.Tbody(stat_rows),
    ], className="table table-sm table-striped mt-3")

    return (
        None,  # simulation-result-store
        update_text,
        metrics,
        kurs_fig,
        price_fig,
        fan_fig,
        hist_fig,
        stats_table,
    )


# ============================================================================
# RUN
# ============================================================================

if __name__ == '__main__':
    app.run(debug=True, port=8050)
