from pathlib import Path


FIGURES = [
    "01_differential_expression.png",
    "02_cytokine_timecourse.png",
    "03_microbiome_composition.png",
    "04_microbiome_clr_heatmap.png",
    "05_pangenome_pca_3d.png",
    "06_sequencing_qc_dashboard.png",
    "07_variant_manhattan.png",
    "08_expression_violin.png",
    "09_animated_growth.png",
    "10_pathway_sunburst.png",
]


def test_every_preview_links_to_its_tutorial() -> None:
    readme = Path("README.md").read_text(encoding="utf-8")
    guide = Path("docs/figure-tutorials.md").read_text(encoding="utf-8")

    for figure in FIGURES:
        assert f"figures/{figure})](docs/figure-tutorials.md#" in readme

    assert guide.count("**Use when:**") == len(FIGURES)
    assert guide.count("**Data and code:**") == len(FIGURES)
    assert guide.count("**Use your own data:**") == len(FIGURES)
    assert guide.count("**Interpret:**") == len(FIGURES)
    assert guide.count("**Explore:**") == len(FIGURES)
