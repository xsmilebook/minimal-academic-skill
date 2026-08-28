from __future__ import annotations

import json
from pathlib import Path

from minimal_academic_slides.models import AssetsManifest, Citations, DeckPlan, Job
from minimal_academic_slides.qa import collect_issues


def test_unsupported_claim_is_hard_failure(tmp_path: Path) -> None:
    job = Job(
        job_id="qa-job",
        duration_min=10,
        audience="lab",
        inputs=[{"path": "paper.pdf", "role": "primary-source"}],
    )
    deck = DeckPlan(
        job_id="qa-job",
        language="zh-CN",
        audience="lab",
        primary_message="test",
        claims=[
            {
                "claim_id": "c1",
                "text": "invented",
                "origin": "unsupported",
                "status": "needs-review",
                "evidence_source_ids": [],
            }
        ],
        slides=[
            {
                "slide_id": f"s{i}",
                "layout": "text-only",
                "communicative_goal": "test",
                "title_mode": "descriptive",
                "title": f"Slide {i}",
                "body": [],
                "panels": [],
                "notes": [],
                "target_seconds": 100,
                "citation_ids": [],
                "status": "ready",
            }
            for i in range(1, 5)
        ],
    )
    issues = collect_issues(
        job,
        deck,
        AssetsManifest(job_id="qa-job", sources=[], assets=[]),
        Citations(job_id="qa-job", citations=[]),
        tmp_path,
    )
    assert any(
        issue.code == "UNSUPPORTED_CLAIM_INCLUDED" and issue.severity == "error" for issue in issues
    )


def test_comparison_requires_science_metadata(tmp_path: Path) -> None:
    job = Job(
        job_id="comparison-job",
        duration_min=10,
        audience="lab",
        inputs=[{"path": "paper.pdf", "role": "primary-source"}],
    )
    panel = {"asset_id": "missing", "alt_text": "panel"}
    slides = [
        {
            "slide_id": "comparison",
            "layout": "comparison",
            "communicative_goal": "compare",
            "title_mode": "assertion",
            "title": "Comparison",
            "body": [],
            "panels": [panel, panel],
            "notes": [],
            "target_seconds": 100,
            "citation_ids": [],
            "status": "ready",
        },
        *[
            {
                "slide_id": f"s{i}",
                "layout": "text-only",
                "communicative_goal": "test",
                "title_mode": "descriptive",
                "title": f"Slide {i}",
                "body": [],
                "panels": [],
                "notes": [],
                "target_seconds": 100,
                "citation_ids": [],
                "status": "ready",
            }
            for i in range(2, 5)
        ],
    ]
    deck = DeckPlan(
        job_id="comparison-job",
        language="zh-CN",
        audience="lab",
        primary_message="test",
        claims=[],
        slides=slides,
    )
    issues = collect_issues(
        job,
        deck,
        AssetsManifest(job_id="comparison-job", sources=[], assets=[]),
        Citations(job_id="comparison-job", citations=[]),
        tmp_path,
    )
    assert any(issue.code == "MISSING_SCIENCE_METADATA" for issue in issues)


def test_raw_pdf_page_cannot_be_used_as_slide_visual(tmp_path: Path) -> None:
    asset_path = tmp_path / "page.png"
    asset_path.write_bytes(b"not-read-by-qa")
    job = Job(
        job_id="visual-policy-job",
        duration_min=10,
        audience="lab",
        inputs=[{"path": "paper.pdf", "role": "primary-source"}],
    )
    slides = [
        {
            "slide_id": "evidence",
            "layout": "single-figure",
            "communicative_goal": "show evidence",
            "title_mode": "assertion",
            "title": "Evidence",
            "body": [],
            "panels": [{"asset_id": "raw-page", "alt_text": "raw page"}],
            "notes": [],
            "target_seconds": 150,
            "citation_ids": ["paper-citation"],
            "status": "ready",
        },
        *[
            {
                "slide_id": f"s{i}",
                "layout": "text-only",
                "communicative_goal": "explain",
                "title_mode": "descriptive",
                "title": f"Slide {i}",
                "body": [],
                "panels": [],
                "notes": [],
                "target_seconds": 150,
                "citation_ids": [],
                "status": "ready",
            }
            for i in range(2, 5)
        ],
    ]
    deck = DeckPlan(
        job_id=job.job_id,
        language="zh-CN",
        audience="lab",
        primary_message="test",
        claims=[],
        slides=slides,
    )
    manifest = AssetsManifest.model_validate(
        {
            "job_id": job.job_id,
            "sources": [
                {
                    "source_id": "paper-source",
                    "path": "paper.pdf",
                    "sha256": "0" * 64,
                    "media_type": "application/pdf",
                    "status": "ok",
                    "pages": [],
                }
            ],
            "assets": [
                {
                    "asset_id": "raw-page",
                    "source_id": "paper-source",
                    "path": "page.png",
                    "sha256": "0" * 64,
                    "kind": "page-render",
                    "width_px": 1600,
                    "height_px": 900,
                    "source_locator": {"page": 1},
                    "operations": ["render@300dpi"],
                    "scientific_integrity": {"reviewed": False},
                }
            ],
        }
    )
    citation_set = Citations.model_validate(
        {
            "job_id": job.job_id,
            "citations": [
                {
                    "citation_id": "paper-citation",
                    "source_id": "paper-source",
                    "short_text": "Paper",
                    "full_text": "Paper",
                    "status": "user-provided",
                }
            ],
        }
    )
    issues = collect_issues(job, deck, manifest, citation_set, tmp_path)
    assert any(issue.code == "FORBIDDEN_VISUAL_SOURCE" for issue in issues)


def test_renderer_report_rejects_non_text_or_image_elements(tmp_path: Path) -> None:
    job = Job(
        job_id="render-policy-job",
        duration_min=10,
        audience="lab",
        inputs=[{"path": "paper.pdf", "role": "primary-source"}],
    )
    deck = DeckPlan(
        job_id=job.job_id,
        language="zh-CN",
        audience="lab",
        primary_message="test",
        claims=[],
        slides=[
            {
                "slide_id": f"s{i}",
                "layout": "text-only",
                "communicative_goal": "explain",
                "title_mode": "descriptive",
                "title": f"Slide {i}",
                "body": [],
                "panels": [],
                "notes": [],
                "target_seconds": 150,
                "citation_ids": [],
                "status": "ready",
            }
            for i in range(1, 5)
        ],
    )
    report = tmp_path / "layout-report.json"
    report.write_text(
        json.dumps(
            {
                "slide_width": 13.333,
                "slide_height": 7.5,
                "slides": [
                    {
                        "slide_id": "s1",
                        "elements": [
                            {
                                "id": "forbidden-arrow",
                                "kind": "shape",
                                "box": {"x": 1, "y": 1, "w": 1, "h": 1},
                            }
                        ],
                    }
                ],
            }
        ),
        encoding="utf-8",
    )
    issues = collect_issues(
        job,
        deck,
        AssetsManifest(job_id=job.job_id, sources=[], assets=[]),
        Citations(job_id=job.job_id, citations=[]),
        tmp_path,
        report,
    )
    assert any(issue.code == "FORBIDDEN_RENDER_ELEMENT" for issue in issues)


def test_english_output_rejects_chinese_speaker_notes(tmp_path: Path) -> None:
    job = Job(
        job_id="english-qa-job",
        language="en-US",
        duration_min=10,
        audience="lab",
        inputs=[{"path": "paper.pdf", "role": "primary-source"}],
    )
    deck = DeckPlan(
        job_id=job.job_id,
        language="en-US",
        audience="lab",
        primary_message="test",
        claims=[],
        slides=[
            {
                "slide_id": f"s{i}",
                "layout": "text-only",
                "communicative_goal": "explain",
                "title_mode": "descriptive",
                "title": f"Slide {i}",
                "body": [],
                "panels": [],
                "notes": ["中文备注"] if i == 1 else [],
                "target_seconds": 150,
                "citation_ids": [],
                "status": "ready",
            }
            for i in range(1, 5)
        ],
    )
    issues = collect_issues(
        job,
        deck,
        AssetsManifest(job_id=job.job_id, sources=[], assets=[]),
        Citations(job_id=job.job_id, citations=[]),
        tmp_path,
    )
    assert any(issue.code == "LANGUAGE_CONTENT_MISMATCH" for issue in issues)
