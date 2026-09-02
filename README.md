# Interactive Biological Data Visualization with Plotly

[![CI](https://github.com/mbilal-OU/Biology-data-viz-plotly/actions/workflows/ci.yml/badge.svg)](https://github.com/mbilal-OU/Biology-data-viz-plotly/actions/workflows/ci.yml)
[![Docs](https://github.com/mbilal-OU/Biology-data-viz-plotly/actions/workflows/docs.yml/badge.svg)](https://github.com/mbilal-OU/Biology-data-viz-plotly/actions/workflows/docs.yml)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB)](pyproject.toml)
[![Plotly](https://img.shields.io/badge/Plotly-interactive-3F4F75)](https://plotly.com/python/)
[![License: MIT](https://img.shields.io/badge/license-MIT-2E7D32)](LICENSE)

A **public, tutorial-first portfolio of interactive biological visualization**.
This repository goes beyond hovering over ordinary charts: it demonstrates
validated data pipelines, purposeful interaction, custom hover content,
subplots, animation, 3D projections, hierarchy, reproducible HTML export, and
scientifically defensible interpretation.

All datasets are deterministic simulations with documented structure. They
support learning and testing; they are not experimental evidence.

## Start here

| Goal | Start with |
|---|---|
| Learn Plotly from biological examples | [`plotly_biology_tutorial.ipynb`](notebooks/plotly_biology_tutorial.ipynb) |
| Study advanced omics interaction | [`interactive_omics_case_studies.ipynb`](notebooks/interactive_omics_case_studies.ipynb) |
| Explore every figure | The ten-example gallery below |
| Reuse tested figure functions | The `bioviz_plotly` package |
| Review scientific limitations | [`docs/scientific-practice.md`](docs/scientific-practice.md) |
| Browse the full documentation | [Documentation site](https://mbilal-ou.github.io/Biology-data-viz-plotly/) |

## Visual tutorial gallery

Each preview opens the live interactive version after GitHub Pages deploys.
Interactive HTML retains identifiers and exact values in hover and adds zoom,
selection, rotation, hierarchy, or animation where those interactions answer a
real analytical question.

| Interactive analysis | Interactive analysis |
|---|---|
| **Differential-expression dashboard**<br>[![Volcano and MA dashboard](figures/01_differential_expression.png)](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/01_differential_expression.html)<br>[Open interactive figure](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/01_differential_expression.html) · Volcano and MA views with explicit FDR and effect-size thresholds. | **Subject-aware time course**<br>[![Cytokine time course](figures/02_cytokine_timecourse.png)](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/02_cytokine_timecourse.html)<br>[Open interactive figure](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/02_cytokine_timecourse.html) · Individual trajectories remain visible beneath group means. |
| **Microbiome composition**<br>[![Microbiome composition](figures/03_microbiome_composition.png)](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/03_microbiome_composition.html)<br>[Open interactive figure](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/03_microbiome_composition.html) · Faceted, normalized composition with exact counts and percentages in hover. | **CLR microbiome heatmap**<br>[![CLR heatmap](figures/04_microbiome_clr_heatmap.png)](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/04_microbiome_clr_heatmap.html)<br>[Open interactive figure](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/04_microbiome_clr_heatmap.html) · Explicit zero replacement and centered-log-ratio transformation. |
| **Pangenome PCA in 3D**<br>[![Pangenome PCA](figures/05_pangenome_pca_3d.png)](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/05_pangenome_pca_3d.html)<br>[Open interactive figure](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/05_pangenome_pca_3d.html) · Rotatable projection computed from binary gene presence–absence. | **Sequencing-QC dashboard**<br>[![Sequencing QC](figures/06_sequencing_qc_dashboard.png)](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/06_sequencing_qc_dashboard.html)<br>[Open interactive figure](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/06_sequencing_qc_dashboard.html) · Coordinated read-depth, Q30, GC, and mapping panels. |
| **Genome-wide Manhattan plot**<br>[![Manhattan plot](figures/07_variant_manhattan.png)](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/07_variant_manhattan.html)<br>[Open interactive figure](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/07_variant_manhattan.html) · Cumulative genomic coordinates, identifiers in hover, and an explicit threshold. | **Expression distributions**<br>[![Expression violins](figures/08_expression_violin.png)](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/08_expression_violin.html)<br>[Open interactive figure](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/08_expression_violin.html) · Violin, box, and observed samples shown together. |
| **Animated growth response**<br>[![Growth curves](figures/09_animated_growth.png)](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/09_animated_growth.html)<br>[Open animated figure](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/09_animated_growth.html) · Stable-axis animation preserves experimental context across time. | **Pathway hierarchy**<br>[![Pathway hierarchy](figures/10_pathway_sunburst.png)](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/10_pathway_sunburst.html)<br>[Open interactive figure](https://mbilal-ou.github.io/Biology-data-viz-plotly/interactive/10_pathway_sunburst.html) · Drillable hierarchy of observed counts, clearly separated from enrichment. |

## What this repository demonstrates

| Skill | Evidence |
|---|---|
| Plotly Express | Scatter, line, bar, violin, heatmap, 3D, animation, and sunburst figures |
| Graph Objects | Explicit traces, custom hover templates, reference lines, and legends |
| Dashboard engineering | Multi-panel differential-expression and sequencing-QC layouts |
| Biological transformations | FDR thresholds, CLR coordinates, binary pangenome PCA, cumulative genome positions |
| Interaction design | Hover, zoom, selection, rotation, animation, and hierarchy used purposefully |
| Reproducibility | Seeded datasets, reusable functions, deterministic tests, HTML and static exports |
| Reliability | Schema validation, numerical sanity checks, CI matrices, coverage, and strict docs |

## Quick start

```bash
git clone https://github.com/mbilal-OU/Biology-data-viz-plotly.git
cd Biology-data-viz-plotly
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .[dev,notebooks]
jupyter lab
```

## Reusable API

```python
import pandas as pd
from bioviz_plotly import differential_expression_dashboard

results = pd.read_csv("data/differential_expression.csv")
fig = differential_expression_dashboard(
    results,
    fdr_threshold=0.05,
    effect_threshold=1.0,
)
fig.show()
fig.write_html("differential_expression.html")
```

Invalid schemas, impossible thresholds, non-binary pangenome matrices, invalid
probabilities, and negative abundances raise clear errors instead of producing
plausible but incorrect figures.

## Reproducible workflow

![Validated tables to interactive and static exports](figures/workflow_diagram.svg)

```bash
python scripts/generate_datasets.py
python scripts/build_notebooks.py
python scripts/build_gallery.py --html-only
MPLBACKEND=Agg python scripts/build_previews.py
python -m ruff check bioviz_plotly scripts tests
python -m pytest
python -m mkdocs build --strict
```

## Scientific guardrails

- Interactive exploration is not confirmatory inference.
- Differential-expression views require adjusted p-values and stated effect thresholds.
- Microbiome counts are transformed before Euclidean geometry is interpreted.
- PCA is an exploratory projection, not proof of discrete populations.
- Manhattan-plot peaks require population-structure, linkage, and multiple-testing review.
- Pathway counts are not called enrichment without a background universe and test.
- A static export accompanies interactive results for auditability and publication workflows.

## Repository map

```text
bioviz_plotly/   reusable Plotly figures, validation, and accessible theme
data/            deterministic teaching datasets
figures/         static previews for GitHub and presentations
docs/interactive live Plotly HTML artifacts published through GitHub Pages
notebooks/       foundational tutorial and advanced omics case studies
scripts/         dataset, notebook, interactive, and preview builders
tests/           schema, numerical, semantic, and reproducibility checks
docs/            documentation site and scientific-practice guide
```

## Visualization portfolio series

- [Seaborn](https://github.com/mbilal-OU/biology-data-viz-seaborn): statistical visual grammar and omics exploration.
- [Matplotlib](https://github.com/mbilal-OU/biology-data-viz-matplotlib): custom scientific figure engineering.
- **Plotly**: interactive exploration and shareable HTML artifacts.
- [ggplot2](https://github.com/mbilal-OU/Biology-data-viz-ggplot2): R grammar-of-graphics tutorials.
- [ggtree + ComplexHeatmap](https://github.com/mbilal-OU/Biology-data-viz-ggtree-complexheatmap): phylogenomics and aligned genomic matrices.
- [Shiny](https://github.com/mbilal-OU/Biology-data-viz-shiny): reactive biological applications.
- [Gnuplot](https://github.com/mbilal-OU/biology-data-viz-gnuplot): terminal-first, headless scientific graphics.

## Citation and license

Citation metadata are provided in [`CITATION.cff`](CITATION.cff). The code is
released under the [MIT License](LICENSE).
