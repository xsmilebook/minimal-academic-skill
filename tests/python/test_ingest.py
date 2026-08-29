from __future__ import annotations

from pathlib import Path

import pymupdf
from minimal_academic_slides.ingest import ingest_primary_pdf
from minimal_academic_slides.models import Job
from PIL import Image
from reportlab.pdfgen import canvas

from scripts.dev.create_fixture import create_synthetic_paper


def test_ingest_preserves_page_provenance(tmp_path: Path) -> None:
    paper = tmp_path / "paper.pdf"
    create_synthetic_paper(paper)
    job = Job(
        job_id="fixture-job",
        duration_min=12,
        audience="lab",
        inputs=[{"path": "paper.pdf", "role": "primary-source"}],
    )
    manifest, citations = ingest_primary_pdf(job, tmp_path, tmp_path / "dist" / job.job_id)
    assert manifest.sources[0].status == "ok"
    assert len(manifest.sources[0].pages) == 4
    assert manifest.assets[0].source_locator.page == 1
    assert citations.citations[0].status == "unverified"


def test_blank_pdf_is_reported_as_needing_ocr(tmp_path: Path) -> None:
    paper = tmp_path / "blank.pdf"
    pdf = canvas.Canvas(str(paper))
    pdf.showPage()
    pdf.save()
    job = Job(
        job_id="blank-job",
        duration_min=10,
        audience="lab",
        inputs=[{"path": "blank.pdf", "role": "primary-source"}],
    )
    manifest, _ = ingest_primary_pdf(job, tmp_path, tmp_path / "dist" / job.job_id)
    assert manifest.sources[0].status == "needs-ocr"


def test_encrypted_pdf_is_reported_without_silent_skip(tmp_path: Path) -> None:
    paper = tmp_path / "encrypted.pdf"
    document = pymupdf.open()
    page = document.new_page()
    page.insert_text((72, 72), "Encrypted fixture")
    document.save(
        paper,
        encryption=pymupdf.PDF_ENCRYPT_AES_256,
        owner_pw="owner",
        user_pw="secret",
    )
    document.close()
    job = Job(
        job_id="encrypted-job",
        duration_min=10,
        audience="lab",
        inputs=[{"path": "encrypted.pdf", "role": "primary-source"}],
    )
    manifest, citations = ingest_primary_pdf(job, tmp_path, tmp_path / "dist" / job.job_id)
    assert manifest.sources[0].status == "encrypted"
    assert manifest.assets == []
    assert citations.citations == []


def test_generated_figure_is_registered_with_disclosure(tmp_path: Path) -> None:
    paper = tmp_path / "paper.pdf"
    generated = tmp_path / "concept.png"
    create_synthetic_paper(paper)
    Image.new("RGB", (1200, 700), "white").save(generated)
    job = Job(
        job_id="generated-job",
        language="en-US",
        duration_min=12,
        audience="lab",
        inputs=[
            {"path": "paper.pdf", "role": "primary-source"},
            {
                "path": "concept.png",
                "role": "generated-figure",
                "generation": {
                    "tool": "imagegen",
                    "prompt": "Conceptual overview without experimental values",
                    "model": "example-model",
                    "reviewed": True,
                    "represents_observed_data": False,
                },
            },
        ],
    )
    manifest, citations = ingest_primary_pdf(job, tmp_path, tmp_path / "dist" / job.job_id)
    asset = next(item for item in manifest.assets if item.kind == "generated-figure")
    source = next(item for item in manifest.sources if item.source_id == asset.source_id)
    assert source.generation is not None
    assert asset.scientific_integrity.generated_content_disclosed is True
    assert asset.scientific_integrity.represents_observed_data is False
    assert any(item.source_id == asset.source_id for item in citations.citations)


def test_reference_figure_is_registered_as_cited_paper_figure(tmp_path: Path) -> None:
    paper = tmp_path / "paper.pdf"
    reference = tmp_path / "reference-fig1.png"
    create_synthetic_paper(paper)
    Image.new("RGB", (1400, 900), "white").save(reference)
    job = Job(
        job_id="reference-job",
        language="en-US",
        duration_min=12,
        audience="lab",
        inputs=[
            {"path": "paper.pdf", "role": "primary-source"},
            {
                "path": "reference-fig1.png",
                "role": "reference-figure",
                "citation_id": "citation-prior-art",
                "figure_ref": "Fig. 1a-b",
                "source_title": "Prior-art paper",
                "doi": "10.1000/example",
                "url": "https://doi.org/10.1000/example",
            },
        ],
    )
    manifest, citations = ingest_primary_pdf(job, tmp_path, tmp_path / "dist" / job.job_id)
    asset = next(item for item in manifest.assets if item.asset_id == "reference-figure-001")
    source = next(item for item in manifest.sources if item.source_id == asset.source_id)
    assert source.source_role == "reference-source"
    assert asset.kind == "embedded-image"
    assert asset.source_locator.figure == "Fig. 1a-b"
    assert any(item.citation_id == "citation-prior-art" for item in citations.citations)
