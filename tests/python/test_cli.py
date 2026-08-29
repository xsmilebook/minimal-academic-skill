from __future__ import annotations

from pathlib import Path

import yaml
from minimal_academic_slides.cli import _write_visual_requests, app
from minimal_academic_slides.models import Citations, DeckPlan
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


def test_visual_request_report_names_exact_figure_and_instruction(tmp_path: Path) -> None:
    slides = [
        {
            "slide_id": f"slide-{index:03d}",
            "layout": "text-only",
            "communicative_goal": "test",
            "title_mode": "descriptive",
            "title": f"Slide {index}",
            "target_seconds": 30,
            "visual_request": {
                "citation_id": "citation-background",
                "figure_ref": "Fig. 1A-B",
                "purpose": "Show within-scan fluctuation",
                "extraction_instruction": "Keep axes and panel labels.",
            }
            if index == 1
            else None,
        }
        for index in range(1, 5)
    ]
    deck = DeckPlan.model_validate(
        {
            "job_id": "visual-report",
            "language": "en-US",
            "audience": "lab",
            "primary_message": "test",
            "claims": [],
            "slides": slides,
        }
    )
    citations = Citations.model_validate(
        {
            "job_id": "visual-report",
            "citations": [
                {
                    "citation_id": "citation-background",
                    "source_kind": "external-literature",
                    "short_text": "Background paper",
                    "full_text": "Background paper full citation.",
                    "doi": "10.1000/example",
                    "status": "verified",
                }
            ],
        }
    )
    _write_visual_requests(tmp_path, deck, citations)
    report = (tmp_path / "visual-requests.md").read_text(encoding="utf-8")
    assert "Fig. 1A-B" in report
    assert "Keep axes and panel labels." in report
