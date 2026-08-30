from __future__ import annotations

from pathlib import Path

import pandas as pd
import plotly.graph_objects as go
import pytest

from bioviz_plotly import (
    animated_growth_curve,
    cytokine_timecourse,
    differential_expression_dashboard,
    expression_violin,
    microbiome_clr_heatmap,
    microbiome_composition,
    pangenome_pca_3d,
    pathway_sunburst,
    sequencing_qc_dashboard,
    variant_manhattan,
)
from scripts.build_gallery import build_figures

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def test_differential_expression_has_two_linked_views(differential_expression: pd.DataFrame) -> None:
    fig = differential_expression_dashboard(differential_expression)
    assert isinstance(fig, go.Figure)
    assert len(fig.data) == 6
    assert {trace.legendgroup for trace in fig.data} == {"up", "down", "not significant"}


@pytest.mark.parametrize(
    ("kwargs", "message"),
    [
        ({"fdr_threshold": 0}, "between 0 and 1"),
        ({"fdr_threshold": 1}, "between 0 and 1"),
        ({"effect_threshold": 0}, "positive"),
    ],
)
def test_differential_expression_validates_thresholds(
    differential_expression: pd.DataFrame, kwargs: dict[str, float], message: str
) -> None:
    with pytest.raises(ValueError, match=message):
        differential_expression_dashboard(differential_expression, **kwargs)


def test_cytokine_timecourse_preserves_subject_traces() -> None:
    data = pd.read_csv(DATA / "cytokine_timecourse.csv")
    fig = cytokine_timecourse(data)
    assert len(fig.data) > data["treatment"].nunique()
    assert any(str(trace.name).endswith("mean") for trace in fig.data)


def test_microbiome_composition_is_normalized() -> None:
    data = pd.read_csv(DATA / "microbiome_long.csv")
    fig = microbiome_composition(data)
    assert all(trace.type == "bar" for trace in fig.data)
    assert fig.layout.barmode == "stack"


def test_microbiome_composition_rejects_empty_sample() -> None:
    data = pd.DataFrame({"sample": ["S1"], "group": ["g"], "taxon": ["t"], "abundance": [0]})
    with pytest.raises(ValueError, match="positive total"):
        microbiome_composition(data)


def test_clr_heatmap_is_centered_per_sample() -> None:
    data = pd.read_csv(DATA / "microbiome_wide.csv")
    fig = microbiome_clr_heatmap(data)
    matrix = fig.data[0].z
    assert matrix.shape[0] == len(data)
    assert abs(matrix.mean(axis=1)).max() < 1e-10


def test_pangenome_pca_returns_three_dimensional_scatter(pangenome: pd.DataFrame) -> None:
    fig = pangenome_pca_3d(pangenome)
    assert all(trace.type == "scatter3d" for trace in fig.data)
    assert sum(len(trace.x) for trace in fig.data) == pangenome.shape[1] - 1


def test_qc_dashboard_contains_four_panels() -> None:
    fig = sequencing_qc_dashboard(pd.read_csv(DATA / "sequencing_qc.csv"))
    assert len(fig.data) == 4
    assert fig.layout.height == 700


def test_manhattan_plot_contains_genome_wide_threshold() -> None:
    fig = variant_manhattan(pd.read_csv(DATA / "variants.csv", dtype={"chromosome": str}))
    assert len(fig.layout.shapes) == 1
    assert fig.layout.showlegend is False


def test_manhattan_rejects_zero_p_value() -> None:
    data = pd.DataFrame({"variant": ["v"], "chromosome": ["1"], "position": [1], "p_value": [0.0]})
    with pytest.raises(ValueError, match="greater than zero"):
        variant_manhattan(data)


def test_expression_violin_contains_observed_points() -> None:
    fig = expression_violin(pd.read_csv(DATA / "gene_expression.csv"))
    assert all(trace.type == "violin" for trace in fig.data)
    assert all(trace.points == "all" for trace in fig.data)


def test_growth_curve_has_animation_frames() -> None:
    fig = animated_growth_curve(pd.read_csv(DATA / "growth_curves.csv"))
    assert len(fig.frames) > 5


def test_pathway_sunburst_uses_hierarchy() -> None:
    fig = pathway_sunburst(pd.read_csv(DATA / "pathways.csv"))
    assert len(fig.data) == 1
    assert fig.data[0].type == "sunburst"


def test_gallery_builds_ten_figures() -> None:
    gallery = build_figures()
    assert len(gallery) == 10
    assert len({name for name, _ in gallery}) == 10


def test_all_gallery_figures_have_titles() -> None:
    assert all(fig.layout.title.text for _, fig in build_figures())
