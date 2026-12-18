"""Smoke tests for repository integrity."""

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "Phishing_Websites_Detention_URL_Feature_Extraction.ipynb"


def test_notebook_is_valid_json_with_cells() -> None:
    notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    assert notebook["nbformat"] == 4
    assert notebook["cells"]


def test_dataset_has_header_and_rows() -> None:
    with (ROOT / "Phishing_URL_Feature_Dataset.csv").open(
        newline="", encoding="utf-8"
    ) as handle:
        rows = list(csv.reader(handle))
    assert len(rows) > 1
    assert all(rows[0])


def test_docs_and_requirements_exist() -> None:
    assert (ROOT / "README.md").is_file()
    assert (ROOT / "requirements.txt").is_file()
    assert "APA 7th" in (ROOT / "README.md").read_text(encoding="utf-8")
