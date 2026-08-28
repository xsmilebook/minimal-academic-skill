from __future__ import annotations

from pathlib import Path

import yaml
from minimal_academic_slides.cli import app
from typer.testing import CliRunner

from scripts.dev.create_fixture import create_synthetic_paper


def test_init_creates_english_job_contract(tmp_path: Path, monkeypatch) -> None:
    paper = tmp_path / "paper.pdf"
    create_synthetic_paper(paper)
    monkeypatch.chdir(tmp_path)
    result = CliRunner().invoke(
        app,
        [
            "init",
            "job.yaml",
            "--paper",
            "paper.pdf",
            "--language",
            "en-US",
            "--job-id",
            "english-paper",
        ],
    )
    assert result.exit_code == 0, result.output
    payload = yaml.safe_load((tmp_path / "job.yaml").read_text(encoding="utf-8"))
    assert payload["language"] == "en-US"
    assert payload["desired_response"] == (
        "Understand the key evidence and discuss its limitations"
    )
