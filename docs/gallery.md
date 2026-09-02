# Visual gallery

Each static preview links conceptually to an interactive HTML file in the
`figures/` directory. Download or clone the repository and open an HTML file in
a browser to use hover, zoom, selection, animation, and 3D rotation.

## Differential expression

![Volcano and MA dashboard](https://raw.githubusercontent.com/mbilal-OU/plotly-interactive-omics/main/figures/01_differential_expression.png)

Use the two views together: the volcano plot emphasizes statistical evidence
and effect size; the MA plot reveals abundance-dependent behavior.

## Subject-aware time course

![Cytokine time course](https://raw.githubusercontent.com/mbilal-OU/plotly-interactive-omics/main/figures/02_cytokine_timecourse.png)

Individual subject trajectories stay visible beneath treatment means.

## Microbiome composition

![Microbiome composition](https://raw.githubusercontent.com/mbilal-OU/plotly-interactive-omics/main/figures/03_microbiome_composition.png)

The stacked chart is descriptive. Composition-aware inference requires an
explicit model and cannot be replaced by visual percentage comparison.

## CLR heatmap

![CLR heatmap](https://raw.githubusercontent.com/mbilal-OU/plotly-interactive-omics/main/figures/04_microbiome_clr_heatmap.png)

Counts receive a stated pseudocount before centered-log-ratio transformation.

## Pangenome PCA

![Pangenome PCA](https://raw.githubusercontent.com/mbilal-OU/plotly-interactive-omics/main/figures/05_pangenome_pca_3d.png)

The interactive 3D projection is exploratory and retains sample identifiers in hover.

## Sequencing QC

![Sequencing QC dashboard](https://raw.githubusercontent.com/mbilal-OU/plotly-interactive-omics/main/figures/06_sequencing_qc_dashboard.png)

Four coordinated panels expose read depth, base quality, GC content, and mapping rate.

## Manhattan plot

![Manhattan plot](https://raw.githubusercontent.com/mbilal-OU/plotly-interactive-omics/main/figures/07_variant_manhattan.png)

Chromosome coordinates are cumulative and the threshold is explicitly annotated.

## Expression distributions

![Expression violins](https://raw.githubusercontent.com/mbilal-OU/plotly-interactive-omics/main/figures/08_expression_violin.png)

Violin, box, and observed-point layers prevent a summary-only interpretation.

## Animated growth response

![Growth response snapshot](https://raw.githubusercontent.com/mbilal-OU/plotly-interactive-omics/main/figures/09_animated_growth.png)

The interactive HTML contains a stable-axis animation through experimental time.

## Pathway hierarchy

![Pathway sunburst](https://raw.githubusercontent.com/mbilal-OU/plotly-interactive-omics/main/figures/10_pathway_sunburst.png)

This is a hierarchy of observed counts, not a statistical enrichment analysis.
