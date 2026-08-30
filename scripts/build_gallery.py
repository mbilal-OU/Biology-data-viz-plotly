"""Build interactive HTML and optional static previews for the complete gallery."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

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

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FIGURES = ROOT / "figures"
INTERACTIVE = ROOT / "docs" / "interactive"


def build_figures() -> list[tuple[str, object]]:
    """Return ordered gallery figures."""
    return [
        (
            "01_differential_expression",
            differential_expression_dashboard(pd.read_csv(DATA / "differential_expression.csv")),
        ),
        ("02_cytokine_timecourse", cytokine_timecourse(pd.read_csv(DATA / "cytokine_timecourse.csv"))),
        ("03_microbiome_composition", microbiome_composition(pd.read_csv(DATA / "microbiome_long.csv"))),
        ("04_microbiome_clr_heatmap", microbiome_clr_heatmap(pd.read_csv(DATA / "microbiome_wide.csv"))),
        ("05_pangenome_pca_3d", pangenome_pca_3d(pd.read_csv(DATA / "pangenome_presence_absence.csv"))),
        ("06_sequencing_qc_dashboard", sequencing_qc_dashboard(pd.read_csv(DATA / "sequencing_qc.csv"))),
        (
            "07_variant_manhattan",
            variant_manhattan(pd.read_csv(DATA / "variants.csv", dtype={"chromosome": str})),
        ),
        ("08_expression_violin", expression_violin(pd.read_csv(DATA / "gene_expression.csv"))),
        ("09_animated_growth", animated_growth_curve(pd.read_csv(DATA / "growth_curves.csv"))),
        ("10_pathway_sunburst", pathway_sunburst(pd.read_csv(DATA / "pathways.csv"))),
    ]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--html-only", action="store_true", help="Skip PNG export when Chrome/Kaleido is unavailable"
    )
    args = parser.parse_args()
    FIGURES.mkdir(parents=True, exist_ok=True)
    INTERACTIVE.mkdir(parents=True, exist_ok=True)
    for name, fig in build_figures():
        fig.write_html(INTERACTIVE / f"{name}.html", include_plotlyjs="cdn", full_html=True)
        if not args.html_only:
            fig.write_image(FIGURES / f"{name}.png", width=1200, height=760, scale=1.5)


if __name__ == "__main__":
    main()
