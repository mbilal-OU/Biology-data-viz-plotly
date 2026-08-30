"""Interactive biological visualization patterns built with Plotly."""

from __future__ import annotations

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from .theme import apply_theme
from .validation import (
    require_binary_matrix,
    require_columns,
    require_finite,
    require_nonnegative,
    require_probability,
)


def differential_expression_dashboard(
    frame: pd.DataFrame,
    *,
    fdr_threshold: float = 0.05,
    effect_threshold: float = 1.0,
) -> go.Figure:
    """Create linked volcano and MA views from an analysis-ready results table."""
    required = ["gene", "log2_fold_change", "fdr", "mean_expression"]
    require_columns(frame, required)
    require_finite(frame, ["log2_fold_change", "fdr", "mean_expression"])
    require_probability(frame, ["fdr"])
    require_nonnegative(frame, ["mean_expression"])
    if not 0 < fdr_threshold < 1:
        raise ValueError("fdr_threshold must be between 0 and 1")
    if effect_threshold <= 0:
        raise ValueError("effect_threshold must be positive")

    data = frame.copy()
    data["minus_log10_fdr"] = -np.log10(np.clip(data["fdr"], 1e-300, 1))
    data["status"] = "not significant"
    sig = (data["fdr"] <= fdr_threshold) & (data["log2_fold_change"].abs() >= effect_threshold)
    data.loc[sig & (data["log2_fold_change"] > 0), "status"] = "up"
    data.loc[sig & (data["log2_fold_change"] < 0), "status"] = "down"

    colors = {"up": "#D55E00", "down": "#0072B2", "not significant": "#9CA3AF"}
    fig = make_subplots(rows=1, cols=2, subplot_titles=("Volcano", "MA"))
    for status in ["not significant", "down", "up"]:
        subset = data[data["status"] == status]
        custom = np.column_stack([subset["gene"], subset["fdr"]])
        fig.add_trace(
            go.Scattergl(
                x=subset["log2_fold_change"],
                y=subset["minus_log10_fdr"],
                mode="markers",
                name=status,
                legendgroup=status,
                marker={"color": colors[status], "size": 7, "opacity": 0.75},
                customdata=custom,
                hovertemplate="gene=%{customdata[0]}<br>log2FC=%{x:.2f}<br>FDR=%{customdata[1]:.3g}<extra></extra>",
            ),
            row=1,
            col=1,
        )
        fig.add_trace(
            go.Scattergl(
                x=subset["mean_expression"],
                y=subset["log2_fold_change"],
                mode="markers",
                name=status,
                legendgroup=status,
                showlegend=False,
                marker={"color": colors[status], "size": 7, "opacity": 0.75},
                customdata=custom,
                hovertemplate="gene=%{customdata[0]}<br>mean=%{x:.1f}<br>log2FC=%{y:.2f}<extra></extra>",
            ),
            row=1,
            col=2,
        )
    fig.add_vline(x=-effect_threshold, line_dash="dash", line_color="#4B5563", row=1, col=1)
    fig.add_vline(x=effect_threshold, line_dash="dash", line_color="#4B5563", row=1, col=1)
    fig.add_hline(y=-np.log10(fdr_threshold), line_dash="dash", line_color="#4B5563", row=1, col=1)
    fig.add_hline(y=0, line_dash="dash", line_color="#4B5563", row=1, col=2)
    fig.update_xaxes(title_text="log2 fold change", row=1, col=1)
    fig.update_yaxes(title_text="-log10(FDR)", row=1, col=1)
    fig.update_xaxes(title_text="mean expression", type="log", row=1, col=2)
    fig.update_yaxes(title_text="log2 fold change", row=1, col=2)
    return apply_theme(fig, title="Interactive differential-expression dashboard")


def cytokine_timecourse(frame: pd.DataFrame) -> go.Figure:
    """Show subject trajectories and treatment-level mean responses."""
    required = ["subject", "time_hours", "treatment", "value"]
    require_columns(frame, required)
    require_finite(frame, ["time_hours", "value"])
    fig = px.line(
        frame,
        x="time_hours",
        y="value",
        color="treatment",
        line_group="subject",
        markers=True,
        hover_data=["subject"],
        labels={"time_hours": "Time (hours)", "value": "Cytokine concentration"},
    )
    fig.update_traces(opacity=0.32, line={"width": 1.4}, marker={"size": 5})
    summary = frame.groupby(["treatment", "time_hours"], as_index=False)["value"].mean()
    for treatment, group in summary.groupby("treatment"):
        fig.add_trace(
            go.Scatter(
                x=group["time_hours"],
                y=group["value"],
                name=f"{treatment} mean",
                mode="lines+markers",
                line={"width": 4},
            )
        )
    return apply_theme(fig, title="Subject-aware cytokine time course")


def microbiome_composition(frame: pd.DataFrame) -> go.Figure:
    """Create an interactive stacked composition chart after row normalization."""
    require_columns(frame, ["sample", "group", "taxon", "abundance"])
    require_nonnegative(frame, ["abundance"])
    data = frame.copy()
    totals = data.groupby("sample")["abundance"].transform("sum")
    if (totals <= 0).any():
        raise ValueError("Every sample must have positive total abundance")
    data["relative_abundance"] = data["abundance"] / totals
    fig = px.bar(
        data,
        x="sample",
        y="relative_abundance",
        color="taxon",
        facet_row="group",
        labels={"relative_abundance": "Relative abundance", "sample": "Sample"},
        hover_data={"abundance": ":.1f", "relative_abundance": ":.1%"},
    )
    fig.update_layout(barmode="stack")
    fig.for_each_annotation(lambda annotation: annotation.update(text=annotation.text.split("=")[-1]))
    return apply_theme(fig, title="Interactive microbiome composition")


def microbiome_clr_heatmap(frame: pd.DataFrame, *, pseudocount: float = 0.5) -> go.Figure:
    """Create a CLR-transformed heatmap from a sample-by-taxon table."""
    require_columns(frame, ["sample"])
    if pseudocount <= 0:
        raise ValueError("pseudocount must be positive")
    matrix = frame.set_index("sample")
    if matrix.empty:
        raise ValueError("Microbiome table must contain taxon columns")
    values = matrix.to_numpy(dtype=float)
    if not np.isfinite(values).all() or (values < 0).any():
        raise ValueError("Microbiome abundances must be finite and nonnegative")
    logged = np.log(values + pseudocount)
    clr = logged - logged.mean(axis=1, keepdims=True)
    fig = px.imshow(
        clr,
        x=matrix.columns,
        y=matrix.index,
        color_continuous_scale="RdBu_r",
        color_continuous_midpoint=0,
        aspect="auto",
        labels={"x": "Taxon", "y": "Sample", "color": "CLR"},
    )
    return apply_theme(fig, title="CLR-transformed microbiome heatmap")


def pangenome_pca_3d(frame: pd.DataFrame) -> go.Figure:
    """Project binary gene content into three principal components."""
    matrix = require_binary_matrix(frame, "gene_family")
    sample_by_gene = matrix.to_numpy(dtype=float).T
    centered = sample_by_gene - sample_by_gene.mean(axis=0, keepdims=True)
    u, singular, _ = np.linalg.svd(centered, full_matrices=False)
    scores = u[:, :3] * singular[:3]
    variance = singular**2
    explained = variance / variance.sum() if variance.sum() else variance
    data = pd.DataFrame(scores, columns=["PC1", "PC2", "PC3"])
    data["sample"] = matrix.columns
    fig = px.scatter_3d(
        data,
        x="PC1",
        y="PC2",
        z="PC3",
        color="sample",
        hover_name="sample",
    )
    fig.update_scenes(
        xaxis_title=f"PC1 ({explained[0]:.1%})",
        yaxis_title=f"PC2 ({explained[1]:.1%})",
        zaxis_title=f"PC3 ({explained[2]:.1%})",
    )
    return apply_theme(fig, title="Interactive pangenome PCA")


def sequencing_qc_dashboard(frame: pd.DataFrame) -> go.Figure:
    """Build a four-panel sequencing quality-control dashboard."""
    required = ["sample", "group", "reads_millions", "q30_percent", "gc_percent", "mapping_percent"]
    require_columns(frame, required)
    require_nonnegative(frame, ["reads_millions", "q30_percent", "gc_percent", "mapping_percent"])
    fig = make_subplots(rows=2, cols=2, subplot_titles=("Read depth", "Q30", "GC content", "Mapping rate"))
    specs = [
        ("reads_millions", "Reads (millions)"),
        ("q30_percent", "Q30 (%)"),
        ("gc_percent", "GC (%)"),
        ("mapping_percent", "Mapped (%)"),
    ]
    for index, (column, label) in enumerate(specs):
        row, col = divmod(index, 2)
        fig.add_trace(
            go.Bar(
                x=frame["sample"],
                y=frame[column],
                name=label,
                showlegend=False,
                customdata=np.column_stack([frame["group"]]),
                hovertemplate="sample=%{x}<br>group=%{customdata[0]}<br>value=%{y:.1f}<extra></extra>",
            ),
            row=row + 1,
            col=col + 1,
        )
        fig.update_yaxes(title_text=label, row=row + 1, col=col + 1)
    fig.update_layout(height=700)
    return apply_theme(fig, title="Sequencing QC dashboard")


def variant_manhattan(frame: pd.DataFrame) -> go.Figure:
    """Create a genome-wide association Manhattan plot with cumulative coordinates."""
    require_columns(frame, ["variant", "chromosome", "position", "p_value"])
    require_finite(frame, ["position", "p_value"])
    require_probability(frame, ["p_value"])
    if (frame["p_value"] <= 0).any():
        raise ValueError("p_value must be greater than zero")
    data = frame.copy().sort_values(["chromosome", "position"])
    offsets: dict[str, float] = {}
    cursor = 0.0
    ticks = []
    for chromosome, group in data.groupby("chromosome", sort=False):
        offsets[str(chromosome)] = cursor
        span = float(group["position"].max())
        ticks.append((cursor + span / 2, str(chromosome)))
        cursor += span + 1_000_000
    data["genome_position"] = [
        position + offsets[str(chromosome)]
        for chromosome, position in zip(data["chromosome"], data["position"], strict=True)
    ]
    data["minus_log10_p"] = -np.log10(data["p_value"])
    data["chromosome_group"] = (
        data["chromosome"]
        .astype(str)
        .map(
            {
                chromosome: str(index % 2)
                for index, chromosome in enumerate(dict.fromkeys(data["chromosome"].astype(str)))
            }
        )
    )
    fig = px.scatter(
        data,
        x="genome_position",
        y="minus_log10_p",
        color="chromosome_group",
        hover_name="variant",
        hover_data={"chromosome": True, "position": True, "p_value": ":.3g", "chromosome_group": False},
    )
    fig.update_traces(marker={"size": 7, "opacity": 0.75})
    fig.update_layout(showlegend=False)
    fig.update_xaxes(
        tickmode="array",
        tickvals=[tick[0] for tick in ticks],
        ticktext=[tick[1] for tick in ticks],
        title="Chromosome",
    )
    fig.update_yaxes(title="-log10(p-value)")
    fig.add_hline(y=-np.log10(5e-8), line_dash="dash", line_color="#D55E00", annotation_text="5e-8")
    return apply_theme(fig, title="Interactive Manhattan plot")


def expression_violin(frame: pd.DataFrame) -> go.Figure:
    """Combine violin, box, and observed-point layers for expression data."""
    require_columns(frame, ["gene", "condition", "expression"])
    require_nonnegative(frame, ["expression"])
    fig = px.violin(
        frame,
        x="condition",
        y="expression",
        color="condition",
        facet_col="gene",
        box=True,
        points="all",
        hover_data=frame.columns,
    )
    fig.for_each_annotation(lambda annotation: annotation.update(text=annotation.text.split("=")[-1]))
    return apply_theme(fig, title="Expression distributions with observed samples")


def animated_growth_curve(frame: pd.DataFrame) -> go.Figure:
    """Animate growth measurements through time while preserving stable axes."""
    require_columns(frame, ["strain", "replicate", "time_hours", "optical_density"])
    require_nonnegative(frame, ["time_hours", "optical_density"])
    data = frame.sort_values("time_hours")
    fig = px.scatter(
        data,
        x="strain",
        y="optical_density",
        color="strain",
        animation_frame="time_hours",
        animation_group="replicate",
        hover_data=["replicate"],
        range_y=[0, float(data["optical_density"].max()) * 1.1],
        labels={"optical_density": "Optical density", "time_hours": "Time (hours)"},
    )
    return apply_theme(fig, title="Animated microbial growth response")


def pathway_sunburst(frame: pd.DataFrame) -> go.Figure:
    """Show pathway hierarchy and feature counts without implying enrichment."""
    require_columns(frame, ["domain", "pathway", "category", "count"])
    require_nonnegative(frame, ["count"])
    fig = px.sunburst(
        frame,
        path=["domain", "pathway", "category"],
        values="count",
        color="count",
        color_continuous_scale="Viridis",
        hover_data={"count": True},
    )
    return apply_theme(fig, title="Pathway hierarchy and observed feature counts")
