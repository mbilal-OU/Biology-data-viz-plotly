"""Generate deterministic, documented teaching datasets for the gallery."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
SEED = 20260830


def differential_expression(rng: np.random.Generator) -> pd.DataFrame:
    n = 420
    fold_change = rng.normal(0, 0.85, n)
    signal = rng.choice(n, 42, replace=False)
    fold_change[signal] += rng.choice([-2.3, 2.3], len(signal))
    raw_p = np.clip(np.exp(-np.abs(fold_change) * 2.3) * rng.uniform(0.002, 0.8, n), 1e-8, 1)
    order = np.argsort(raw_p)
    ranked = raw_p[order] * n / np.arange(1, n + 1)
    adjusted = np.minimum.accumulate(ranked[::-1])[::-1]
    fdr = np.empty_like(adjusted)
    fdr[order] = np.clip(adjusted, 1e-8, 1)
    return pd.DataFrame(
        {
            "gene": [f"gene_{index:04d}" for index in range(n)],
            "log2_fold_change": fold_change,
            "fdr": fdr,
            "mean_expression": rng.lognormal(5.2, 1.0, n),
        }
    )


def cytokines(rng: np.random.Generator) -> pd.DataFrame:
    rows = []
    for treatment, amplitude in [("control", 14), ("compound A", 38), ("compound B", 25)]:
        for subject in range(1, 9):
            baseline = rng.normal(7, 1.2)
            for time in [0, 2, 4, 8, 12, 24]:
                response = amplitude * (1 - np.exp(-time / 4.5)) * np.exp(-time / 30)
                rows.append(
                    {
                        "subject": f"S{subject:02d}",
                        "time_hours": time,
                        "treatment": treatment,
                        "value": max(0, baseline + response + rng.normal(0, 2.0)),
                    }
                )
    return pd.DataFrame(rows)


def microbiome(rng: np.random.Generator) -> tuple[pd.DataFrame, pd.DataFrame]:
    taxa = ["Bacteroides", "Faecalibacterium", "Prevotella", "Roseburia", "Akkermansia", "Other"]
    long_rows = []
    wide_rows = []
    for group_index, group in enumerate(["healthy", "treated", "disease"]):
        for sample_index in range(1, 7):
            alpha = np.array([3.2, 2.4, 1.8, 1.6, 1.0, 2.0])
            alpha[group_index] += 2.2
            counts = rng.multinomial(20_000, rng.dirichlet(alpha))
            sample = f"{group[:1].upper()}{sample_index:02d}"
            wide = {"sample": sample}
            for taxon, count in zip(taxa, counts, strict=True):
                long_rows.append({"sample": sample, "group": group, "taxon": taxon, "abundance": int(count)})
                wide[taxon] = int(count)
            wide_rows.append(wide)
    return pd.DataFrame(long_rows), pd.DataFrame(wide_rows)


def pangenome(rng: np.random.Generator) -> pd.DataFrame:
    samples = [f"genome_{index:02d}" for index in range(1, 19)]
    rows = []
    for gene_index in range(240):
        prevalence = rng.beta(0.75, 0.75)
        values = rng.binomial(1, prevalence, len(samples))
        if values.sum() in {0, len(samples)} and gene_index % 5:
            values[rng.integers(0, len(samples))] = 1 - values[0]
        rows.append({"gene_family": f"GF_{gene_index:04d}", **dict(zip(samples, values, strict=True))})
    return pd.DataFrame(rows)


def sequencing_qc(rng: np.random.Generator) -> pd.DataFrame:
    rows = []
    for index in range(24):
        group = ["control", "treatment", "follow-up"][index // 8]
        rows.append(
            {
                "sample": f"sample_{index + 1:02d}",
                "group": group,
                "reads_millions": rng.normal(31, 6),
                "q30_percent": rng.normal(91, 2.2),
                "gc_percent": rng.normal(48 + (index % 3), 1.5),
                "mapping_percent": rng.normal(88, 3.5),
            }
        )
    return pd.DataFrame(rows)


def variants(rng: np.random.Generator) -> pd.DataFrame:
    rows = []
    for chromosome in range(1, 9):
        positions = np.sort(rng.integers(1, 12_000_000, 90))
        p_values = rng.uniform(1e-6, 1, len(positions))
        if chromosome in {3, 7}:
            p_values[rng.integers(0, len(positions))] = rng.uniform(1e-11, 1e-9)
        for index, (position, p_value) in enumerate(zip(positions, p_values, strict=True)):
            rows.append(
                {
                    "variant": f"chr{chromosome}_v{index:03d}",
                    "chromosome": str(chromosome),
                    "position": int(position),
                    "p_value": float(p_value),
                }
            )
    return pd.DataFrame(rows)


def expression(rng: np.random.Generator) -> pd.DataFrame:
    rows = []
    for gene_index, gene in enumerate(["IL6", "TNF", "CXCL8", "IFNG"]):
        for condition_index, condition in enumerate(["control", "stimulated", "treated"]):
            for replicate in range(18):
                mean = 5 + gene_index * 1.2 + condition_index * (2.4 if gene_index != 3 else 1.2)
                rows.append(
                    {
                        "gene": gene,
                        "condition": condition,
                        "replicate": f"R{replicate + 1:02d}",
                        "expression": float(rng.lognormal(np.log(mean), 0.22)),
                    }
                )
    return pd.DataFrame(rows)


def growth(rng: np.random.Generator) -> pd.DataFrame:
    rows = []
    for strain_index, strain in enumerate(["wild type", "mutant A", "mutant B"]):
        carrying = [1.15, 0.78, 0.96][strain_index]
        rate = [0.75, 0.5, 0.62][strain_index]
        for replicate in range(1, 7):
            lag = rng.normal(4.5 + strain_index, 0.35)
            for time in np.arange(0, 25, 2):
                od = carrying / (1 + np.exp(-rate * (time - lag))) + rng.normal(0, 0.018)
                rows.append(
                    {
                        "strain": strain,
                        "replicate": f"R{replicate}",
                        "time_hours": int(time),
                        "optical_density": float(max(0.02, od)),
                    }
                )
    return pd.DataFrame(rows)


def pathways() -> pd.DataFrame:
    return pd.DataFrame(
        [
            ("Metabolism", "Carbon", "Glycolysis", 42),
            ("Metabolism", "Carbon", "TCA cycle", 31),
            ("Metabolism", "Nitrogen", "Assimilation", 18),
            ("Information", "Replication", "DNA replication", 27),
            ("Information", "Translation", "Ribosome", 54),
            ("Cellular", "Transport", "ABC transporters", 46),
            ("Cellular", "Stress", "Oxidative stress", 22),
            ("Cellular", "Motility", "Flagellum", 29),
        ],
        columns=["domain", "pathway", "category", "count"],
    )


def main() -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(SEED)
    microbiome_long, microbiome_wide = microbiome(rng)
    datasets = {
        "differential_expression.csv": differential_expression(rng),
        "cytokine_timecourse.csv": cytokines(rng),
        "microbiome_long.csv": microbiome_long,
        "microbiome_wide.csv": microbiome_wide,
        "pangenome_presence_absence.csv": pangenome(rng),
        "sequencing_qc.csv": sequencing_qc(rng),
        "variants.csv": variants(rng),
        "gene_expression.csv": expression(rng),
        "growth_curves.csv": growth(rng),
        "pathways.csv": pathways(),
    }
    for name, frame in datasets.items():
        frame.to_csv(DATA / name, index=False, float_format="%.8g")


if __name__ == "__main__":
    main()
