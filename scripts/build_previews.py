"""Render static README previews from the same deterministic teaching tables.

The interactive artifacts are authored with Plotly. This small Matplotlib
renderer exists because static README previews must also build in restricted
environments where Chrome/Kaleido cannot run.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
FIGURES = ROOT / "figures"
BLUE = "#0072B2"
ORANGE = "#D55E00"
GREEN = "#009E73"
PURPLE = "#CC79A7"
GREY = "#9CA3AF"


def save(fig: plt.Figure, name: str) -> None:
    fig.savefig(FIGURES / f"{name}.png", dpi=170, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def differential_expression() -> None:
    data = pd.read_csv(DATA / "differential_expression.csv")
    status = np.where(
        (data.fdr <= 0.05) & (data.log2_fold_change >= 1),
        "up",
        np.where((data.fdr <= 0.05) & (data.log2_fold_change <= -1), "down", "other"),
    )
    colors = pd.Series(status).map({"up": ORANGE, "down": BLUE, "other": GREY})
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.7))
    axes[0].scatter(data.log2_fold_change, -np.log10(data.fdr), c=colors, s=18, alpha=0.7)
    axes[0].axvline(-1, ls="--", color="#4B5563")
    axes[0].axvline(1, ls="--", color="#4B5563")
    axes[0].axhline(-np.log10(0.05), ls="--", color="#4B5563")
    axes[0].set(xlabel="log2 fold change", ylabel="-log10(FDR)", title="Volcano")
    axes[1].scatter(data.mean_expression, data.log2_fold_change, c=colors, s=18, alpha=0.7)
    axes[1].set_xscale("log")
    axes[1].axhline(0, ls="--", color="#4B5563")
    axes[1].set(xlabel="Mean expression", ylabel="log2 fold change", title="MA")
    fig.suptitle("Interactive differential-expression dashboard", fontweight="bold")
    save(fig, "01_differential_expression")


def cytokine_timecourse() -> None:
    data = pd.read_csv(DATA / "cytokine_timecourse.csv")
    fig, ax = plt.subplots(figsize=(9.5, 5.2))
    palette = {"control": BLUE, "compound A": ORANGE, "compound B": GREEN}
    for (treatment, _subject), group in data.groupby(["treatment", "subject"]):
        ax.plot(group.time_hours, group.value, color=palette[treatment], alpha=0.18, lw=1)
    for treatment, group in data.groupby("treatment"):
        summary = group.groupby("time_hours").value.mean()
        ax.plot(summary.index, summary.values, marker="o", lw=3, color=palette[treatment], label=treatment)
    ax.set(xlabel="Time (hours)", ylabel="Cytokine concentration", title="Subject-aware cytokine time course")
    ax.legend(frameon=False)
    save(fig, "02_cytokine_timecourse")


def microbiome_composition() -> None:
    data = pd.read_csv(DATA / "microbiome_long.csv")
    matrix = data.pivot(index="sample", columns="taxon", values="abundance")
    matrix = matrix.div(matrix.sum(axis=1), axis=0)
    fig, ax = plt.subplots(figsize=(10.5, 5.3))
    bottom = np.zeros(len(matrix))
    colors = [BLUE, ORANGE, GREEN, PURPLE, "#E69F00", "#56B4E9"]
    for color, taxon in zip(colors, matrix.columns, strict=True):
        ax.bar(matrix.index, matrix[taxon], bottom=bottom, label=taxon, color=color)
        bottom += matrix[taxon].to_numpy()
    ax.set(xlabel="Sample", ylabel="Relative abundance", title="Interactive microbiome composition")
    ax.legend(ncol=3, frameon=False, bbox_to_anchor=(0.5, -0.2), loc="upper center")
    save(fig, "03_microbiome_composition")


def microbiome_clr() -> None:
    data = pd.read_csv(DATA / "microbiome_wide.csv").set_index("sample")
    logged = np.log(data.to_numpy() + 0.5)
    clr = logged - logged.mean(axis=1, keepdims=True)
    fig, ax = plt.subplots(figsize=(9.7, 6.2))
    image = ax.imshow(clr, cmap="RdBu_r", aspect="auto", vmin=-abs(clr).max(), vmax=abs(clr).max())
    ax.set_xticks(range(len(data.columns)), data.columns, rotation=35, ha="right")
    ax.set_yticks(range(len(data.index)), data.index)
    ax.set(title="CLR-transformed microbiome heatmap", xlabel="Taxon", ylabel="Sample")
    fig.colorbar(image, ax=ax, label="CLR")
    save(fig, "04_microbiome_clr_heatmap")


def pangenome_pca() -> None:
    data = pd.read_csv(DATA / "pangenome_presence_absence.csv").set_index("gene_family").T
    centered = data.to_numpy() - data.to_numpy().mean(axis=0)
    u, singular, _ = np.linalg.svd(centered, full_matrices=False)
    scores = u[:, :3] * singular[:3]
    fig = plt.figure(figsize=(8.3, 6.8))
    ax = fig.add_subplot(111, projection="3d")
    ax.scatter(scores[:, 0], scores[:, 1], scores[:, 2], c=np.arange(len(scores)), cmap="viridis", s=52)
    for label, xyz in zip(data.index, scores, strict=True):
        ax.text(*xyz, label, fontsize=7)
    ax.set(xlabel="PC1", ylabel="PC2", zlabel="PC3", title="Interactive pangenome PCA")
    save(fig, "05_pangenome_pca_3d")


def qc_dashboard() -> None:
    data = pd.read_csv(DATA / "sequencing_qc.csv")
    specs = [
        ("reads_millions", "Reads (millions)"),
        ("q30_percent", "Q30 (%)"),
        ("gc_percent", "GC (%)"),
        ("mapping_percent", "Mapped (%)"),
    ]
    fig, axes = plt.subplots(2, 2, figsize=(11.2, 7.1), sharex=True)
    for ax, (column, label) in zip(axes.flat, specs, strict=True):
        ax.bar(data["sample"], data[column], color=BLUE)
        ax.set(ylabel=label, title=label)
        ax.tick_params(axis="x", rotation=90, labelsize=6)
    fig.suptitle("Sequencing QC dashboard", fontweight="bold")
    fig.tight_layout()
    save(fig, "06_sequencing_qc_dashboard")


def manhattan() -> None:
    data = pd.read_csv(DATA / "variants.csv", dtype={"chromosome": str}).sort_values(
        ["chromosome", "position"]
    )
    cursor = 0
    xs = []
    ticks = []
    for chromosome, group in data.groupby("chromosome", sort=False):
        xs.extend(group.position + cursor)
        ticks.append((cursor + group.position.max() / 2, chromosome))
        cursor += int(group.position.max()) + 1_000_000
    fig, ax = plt.subplots(figsize=(11.4, 4.8))
    ax.scatter(
        xs,
        -np.log10(data.p_value),
        c=[BLUE if int(c) % 2 else ORANGE for c in data.chromosome],
        s=12,
        alpha=0.75,
    )
    ax.axhline(-np.log10(5e-8), ls="--", color="#B91C1C")
    ax.set_xticks([x for x, _ in ticks], [label for _, label in ticks])
    ax.set(xlabel="Chromosome", ylabel="-log10(p-value)", title="Interactive Manhattan plot")
    save(fig, "07_variant_manhattan")


def expression_violin() -> None:
    data = pd.read_csv(DATA / "gene_expression.csv")
    genes = list(dict.fromkeys(data.gene))
    conditions = list(dict.fromkeys(data.condition))
    fig, axes = plt.subplots(1, len(genes), figsize=(12.2, 4.8), sharey=True)
    rng = np.random.default_rng(42)
    for ax, gene in zip(axes, genes, strict=True):
        groups = [
            data[(data.gene == gene) & (data.condition == condition)].expression for condition in conditions
        ]
        parts = ax.violinplot(groups, showmedians=True)
        for body in parts["bodies"]:
            body.set_facecolor(BLUE)
            body.set_alpha(0.45)
        for idx, values in enumerate(groups, 1):
            ax.scatter(rng.normal(idx, 0.035, len(values)), values, s=8, alpha=0.55, color=ORANGE)
        ax.set_xticks(range(1, 4), conditions, rotation=35, ha="right")
        ax.set_title(gene)
    axes[0].set_ylabel("Expression")
    fig.suptitle("Expression distributions with observed samples", fontweight="bold")
    save(fig, "08_expression_violin")


def growth() -> None:
    data = pd.read_csv(DATA / "growth_curves.csv")
    fig, ax = plt.subplots(figsize=(9.6, 5.2))
    palette = {"wild type": BLUE, "mutant A": ORANGE, "mutant B": GREEN}
    for strain, group in data.groupby("strain"):
        summary = group.groupby("time_hours").optical_density.agg(["mean", "std"])
        ax.plot(summary.index, summary["mean"], lw=3, color=palette[strain], label=strain)
        ax.fill_between(
            summary.index,
            summary["mean"] - summary["std"],
            summary["mean"] + summary["std"],
            alpha=0.16,
            color=palette[strain],
        )
    ax.set(
        xlabel="Time (hours)",
        ylabel="Optical density",
        title="Animated microbial growth response — static overview",
    )
    ax.legend(frameon=False)
    save(fig, "09_animated_growth")


def pathway() -> None:
    data = pd.read_csv(DATA / "pathways.csv")
    domains = data.groupby("domain")["count"].sum()
    fig, ax = plt.subplots(figsize=(8.2, 7.0))
    colors = [BLUE, ORANGE, GREEN]
    ax.pie(
        domains,
        labels=domains.index,
        autopct="%1.0f%%",
        colors=colors,
        wedgeprops={"width": 0.38, "edgecolor": "white"},
    )
    ax.set_title("Pathway hierarchy and observed feature counts")
    save(fig, "10_pathway_sunburst")


def main() -> None:
    FIGURES.mkdir(parents=True, exist_ok=True)
    for function in [
        differential_expression,
        cytokine_timecourse,
        microbiome_composition,
        microbiome_clr,
        pangenome_pca,
        qc_dashboard,
        manhattan,
        expression_violin,
        growth,
        pathway,
    ]:
        function()


if __name__ == "__main__":
    main()
