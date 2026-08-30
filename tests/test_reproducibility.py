from __future__ import annotations

import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_dataset_generation_is_deterministic() -> None:
    targets = sorted((ROOT / "data").glob("*.csv"))
    before = {path.name: digest(path) for path in targets}
    subprocess.run([sys.executable, "scripts/generate_datasets.py"], cwd=ROOT, check=True)
    after = {path.name: digest(path) for path in targets}
    assert before == after


def test_html_gallery_writes_every_interactive_figure(tmp_path: Path, monkeypatch) -> None:
    import scripts.build_gallery as gallery

    monkeypatch.setattr(gallery, "INTERACTIVE", tmp_path)
    for name, fig in gallery.build_figures():
        fig.write_html(tmp_path / f"{name}.html", include_plotlyjs="cdn")
    assert len(list(tmp_path.glob("*.html"))) == 10
