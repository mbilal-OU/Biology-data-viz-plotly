"""Accessible defaults shared by all interactive figures."""

from __future__ import annotations

import plotly.graph_objects as go
import plotly.io as pio

BIOLOGY_COLORS = [
    "#0072B2",
    "#D55E00",
    "#009E73",
    "#CC79A7",
    "#E69F00",
    "#56B4E9",
    "#F0E442",
    "#000000",
]


def register_template(name: str = "biology") -> str:
    """Register and return the name of the repository's Plotly template."""
    pio.templates[name] = go.layout.Template(
        layout=go.Layout(
            colorway=BIOLOGY_COLORS,
            font={"family": "Arial, sans-serif", "size": 14, "color": "#1F2933"},
            paper_bgcolor="white",
            plot_bgcolor="white",
            hoverlabel={"font_size": 13},
            margin={"l": 70, "r": 35, "t": 80, "b": 65},
            legend={"title_font_size": 13, "font_size": 12},
            xaxis={"showgrid": True, "gridcolor": "#E5E7EB", "zeroline": False},
            yaxis={"showgrid": True, "gridcolor": "#E5E7EB", "zeroline": False},
        )
    )
    return name


def apply_theme(fig: go.Figure, *, title: str | None = None) -> go.Figure:
    """Apply consistent layout and optional title to a figure."""
    template = register_template()
    fig.update_layout(template=template, title={"text": title, "x": 0.02} if title else None)
    return fig
