"""Input validation used by the public plotting API."""

from __future__ import annotations

from collections.abc import Iterable

import numpy as np
import pandas as pd


def require_columns(frame: pd.DataFrame, columns: Iterable[str]) -> None:
    """Raise a clear error when required columns are missing."""
    required = set(columns)
    missing = sorted(required.difference(frame.columns))
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")


def require_finite(frame: pd.DataFrame, columns: Iterable[str]) -> None:
    """Require finite numeric values in selected columns."""
    require_columns(frame, columns)
    for column in columns:
        values = pd.to_numeric(frame[column], errors="coerce").to_numpy(dtype=float)
        if not np.isfinite(values).all():
            raise ValueError(f"Column '{column}' must contain finite numeric values")


def require_nonnegative(frame: pd.DataFrame, columns: Iterable[str]) -> None:
    """Require finite values greater than or equal to zero."""
    require_finite(frame, columns)
    for column in columns:
        if (frame[column].to_numpy(dtype=float) < 0).any():
            raise ValueError(f"Column '{column}' must be nonnegative")


def require_probability(frame: pd.DataFrame, columns: Iterable[str]) -> None:
    """Require values in the closed interval [0, 1]."""
    require_finite(frame, columns)
    for column in columns:
        values = frame[column].to_numpy(dtype=float)
        if ((values < 0) | (values > 1)).any():
            raise ValueError(f"Column '{column}' must be between 0 and 1")


def require_binary_matrix(frame: pd.DataFrame, id_column: str) -> pd.DataFrame:
    """Return the numeric portion of a validated binary presence-absence table."""
    require_columns(frame, [id_column])
    matrix = frame.drop(columns=id_column)
    if matrix.empty:
        raise ValueError("Presence-absence table must contain at least one sample column")
    values = matrix.to_numpy(dtype=float)
    if not np.isfinite(values).all() or not np.isin(values, [0, 1]).all():
        raise ValueError("Presence-absence values must be finite zeros and ones")
    return matrix
