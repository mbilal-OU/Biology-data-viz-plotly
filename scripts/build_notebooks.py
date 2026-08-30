"""Generate executable tutorial notebooks from small, reviewable cell definitions."""

from __future__ import annotations

from pathlib import Path

import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = ROOT / "notebooks"


def notebook(title: str, intro: str, sections: list[tuple[str, str]]) -> nbf.NotebookNode:
    cells = [
        nbf.v4.new_markdown_cell(f"# {title}\n\n{intro}"),
        nbf.v4.new_code_cell(
            "from pathlib import Path\n"
            "import pandas as pd\n"
            "from bioviz_plotly import *\n\n"
            "ROOT = Path.cwd().parent if Path.cwd().name == 'notebooks' else Path.cwd()\n"
            "DATA = ROOT / 'data'"
        ),
    ]
    for heading, code in sections:
        cells.append(nbf.v4.new_markdown_cell(f"## {heading}"))
        cells.append(nbf.v4.new_code_cell(code))
    cells.append(
        nbf.v4.new_markdown_cell(
            "## Interpretation checklist\n\n"
            "1. State what each mark, color, and interaction encodes.\n"
            "2. Separate exploratory patterns from confirmatory inference.\n"
            "3. Inspect missingness, transformations, and denominators.\n"
            "4. Export a static version when the result must remain auditable."
        )
    )
    return nbf.v4.new_notebook(
        cells=cells,
        metadata={"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}},
    )


def main() -> None:
    NOTEBOOKS.mkdir(parents=True, exist_ok=True)
    beginner = notebook(
        "Plotly for Biological Data: Interactive Foundations",
        "A tutorial-first progression from tidy tables to hover, selection, "
        "facets, animation, and HTML export.",
        [
            (
                "Differential expression",
                "de = pd.read_csv(DATA / 'differential_expression.csv')\n"
                "differential_expression_dashboard(de)",
            ),
            (
                "Subject-aware time courses",
                "timecourse = pd.read_csv(DATA / 'cytokine_timecourse.csv')\ncytokine_timecourse(timecourse)",
            ),
            (
                "Expression distributions",
                "expression = pd.read_csv(DATA / 'gene_expression.csv')\nexpression_violin(expression)",
            ),
            ("Animation", "growth = pd.read_csv(DATA / 'growth_curves.csv')\nanimated_growth_curve(growth)"),
        ],
    )
    advanced = notebook(
        "Interactive Omics Case Studies",
        "Advanced biological examples with explicit transformations, validation, and scientific guardrails.",
        [
            (
                "Microbiome composition",
                "microbiome = pd.read_csv(DATA / 'microbiome_long.csv')\nmicrobiome_composition(microbiome)",
            ),
            (
                "CLR heatmap",
                "microbiome_wide = pd.read_csv(DATA / 'microbiome_wide.csv')\n"
                "microbiome_clr_heatmap(microbiome_wide)",
            ),
            (
                "Pangenome PCA",
                "pangenome = pd.read_csv(DATA / 'pangenome_presence_absence.csv')\n"
                "pangenome_pca_3d(pangenome)",
            ),
            ("Sequencing QC", "qc = pd.read_csv(DATA / 'sequencing_qc.csv')\nsequencing_qc_dashboard(qc)"),
            (
                "Genome-wide association",
                "variants = pd.read_csv(DATA / 'variants.csv', "
                "dtype={'chromosome': str})\nvariant_manhattan(variants)",
            ),
            (
                "Pathway hierarchy",
                "pathways = pd.read_csv(DATA / 'pathways.csv')\npathway_sunburst(pathways)",
            ),
        ],
    )
    nbf.write(beginner, NOTEBOOKS / "plotly_biology_tutorial.ipynb")
    nbf.write(advanced, NOTEBOOKS / "interactive_omics_case_studies.ipynb")


if __name__ == "__main__":
    main()
