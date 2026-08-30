from __future__ import annotations

from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


@pytest.fixture(scope="session")
def differential_expression() -> pd.DataFrame:
    return pd.read_csv(DATA / "differential_expression.csv")


@pytest.fixture(scope="session")
def pangenome() -> pd.DataFrame:
    return pd.read_csv(DATA / "pangenome_presence_absence.csv")
