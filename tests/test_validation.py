from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from bioviz_plotly.validation import (
    require_binary_matrix,
    require_columns,
    require_finite,
    require_nonnegative,
    require_probability,
)


def test_require_columns_accepts_complete_frame() -> None:
    require_columns(pd.DataFrame({"a": [1], "b": [2]}), ["a", "b"])


def test_require_columns_reports_all_missing_columns() -> None:
    with pytest.raises(ValueError, match="b, c"):
        require_columns(pd.DataFrame({"a": [1]}), ["a", "b", "c"])


@pytest.mark.parametrize("value", [np.nan, np.inf, -np.inf, "bad"])
def test_require_finite_rejects_invalid_values(value: object) -> None:
    with pytest.raises(ValueError, match="finite numeric"):
        require_finite(pd.DataFrame({"value": [value]}), ["value"])


def test_require_nonnegative_rejects_negative_values() -> None:
    with pytest.raises(ValueError, match="nonnegative"):
        require_nonnegative(pd.DataFrame({"value": [-0.1]}), ["value"])


@pytest.mark.parametrize("value", [-0.01, 1.01])
def test_require_probability_rejects_out_of_range_values(value: float) -> None:
    with pytest.raises(ValueError, match="between 0 and 1"):
        require_probability(pd.DataFrame({"value": [value]}), ["value"])


def test_binary_matrix_requires_sample_columns() -> None:
    with pytest.raises(ValueError, match="sample column"):
        require_binary_matrix(pd.DataFrame({"gene": ["a"]}), "gene")


def test_binary_matrix_rejects_nonbinary_values() -> None:
    frame = pd.DataFrame({"gene": ["a", "b"], "sample": [0, 2]})
    with pytest.raises(ValueError, match="zeros and ones"):
        require_binary_matrix(frame, "gene")
