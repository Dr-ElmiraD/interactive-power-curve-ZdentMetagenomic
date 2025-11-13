# -*- coding: utf-8 -*-

import numpy as np
from statsmodels.stats.power import TTestIndPower
import plotly.graph_objects as go

analysis = TTestIndPower()
alpha = 0.05
n_per_group = 20

for d in [0.5, 0.8]:
    power = analysis.power(effect_size=d, nobs1=n_per_group, alpha=alpha, ratio=1.0)
    print("Effect size d=", d, ", n=", n_per_group, " per group -> Achieved power =", round(power, 3))

sample_sizes = np.arange(10, 60, 2)

powers_medium = analysis.power(effect_size=0.5, nobs1=sample_sizes, alpha=alpha, ratio=1.0)
powers_large  = analysis.power(effect_size=0.8, nobs1=sample_sizes, alpha=alpha, ratio=1.0)

fig = go.Figure()

fig.add_trace(
    go.Scatter(
        x=sample_sizes,
        y=powers_medium,
        mode="lines+markers",
        name="Effect size d=0.5 (medium)",
        hovertemplate="n = %{x}<br>Power = %{y:.3f}<br>d = 0.5<extra></extra>"
    )
)

fig.add_trace(
    go.Scatter(
        x=sample_sizes,
        y=powers_large,
        mode="lines+markers",
        name="Effect size d=0.8 (large)",
        hovertemplate="n = %{x}<br>Power = %{y:.3f}<br>d = 0.8<extra></extra>"
    )
)

fig.add_hline(y=0.8, line_dash="dash")

fig.update_layout(
    title="Power Curve",
    xaxis_title="Sample size per group",
    yaxis_title="Power",
    yaxis=dict(range=[0, 1]),
    template="plotly_white"
)

fig.add_annotation(
    text="drelmira-bioinformatic.com",
    xref="paper",
    yref="paper",
    x=0.5,
    y=0.5,
    showarrow=False,
    font=dict(size=40, color="rgba(120,120,120,0.35)"),
    opacity=0.4
)

fig.add_annotation(
    text="github.com/Dr-ElmiraD/interactive-power-curve-ZdentMetagenomic",
    xref="paper",
    yref="paper",
    x=0.99,
    y=0.01,
    showarrow=False,
    xanchor="right",
    yanchor="bottom",
    font=dict(size=12, color="rgba(120,120,120,0.7)"),
    opacity=0.8
)

fig.write_html(
    "power_curve_interactive.html",
    include_plotlyjs="cdn",
    full_html=True
)

fig.show()


