from __future__ import annotations

from pathlib import Path

import nbformat
import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize(
    "name",
    ["plotly_biology_tutorial.ipynb", "interactive_omics_case_studies.ipynb"],
)
def test_notebook_code_executes_in_process(name: str, monkeypatch) -> None:
    """Validate tutorial code without requiring a networked Jupyter kernel."""
    monkeypatch.chdir(ROOT)
    notebook = nbformat.read(ROOT / "notebooks" / name, as_version=4)
    namespace: dict[str, object] = {"__name__": "__notebook_test__"}
    for cell in notebook.cells:
        if cell.cell_type == "code":
            exec(compile(cell.source, name, "exec"), namespace)
