from __future__ import annotations

import pytest
from minimal_academic_slides.models import CitationRecord, CropSpec, DeckPlan, Job, SlidePlan
from pydantic import ValidationError


def test_crop_must_remain_inside_source() -> None:
    with pytest.raises(ValidationError):
        CropSpec(
            figure_ref="Fig. 1A",
            x=0.8,
            y=0.1,
            w=0.4,
            h=0.5,
            integrity_reviewed=True,
        )


def test_crop_requires_paper_figure_reference() -> None:
    with pytest.raises(ValidationError):
        CropSpec(x=0.1, y=0.1, w=0.4, h=0.5, integrity_reviewed=True)


def test_comparison_requires_two_panels() -> None:
    with pytest.raises(ValidationError):
        SlidePlan(
            slide_id="slide-001",
            layout="comparison",
            communicative_goal="compare",
            title_mode="assertion",
            title="Result",
            body=[],
            panels=[],
            notes=[],
            target_seconds=60,
            citation_ids=[],
            status="ready",
        )


def test_incompatible_schema_version_is_rejected() -> None:
    with pytest.raises(ValidationError):
        Job.model_validate(
            {
                "schema_version": "2.0",
                "job_id": "future-job",
                "duration_min": 10,
                "audience": "lab",
                "inputs": [{"path": "paper.pdf", "role": "primary-source"}],
            }
        )


def test_language_choice_accepts_english_and_rejects_bilingual() -> None:
    job = Job.model_validate(
        {
            "job_id": "english-job",
            "language": "en-US",
            "duration_min": 10,
            "audience": "lab",
            "inputs": [{"path": "paper.pdf", "role": "primary-source"}],
        }
    )
    assert job.desired_response == "Understand the key evidence and discuss its limitations"
    with pytest.raises(ValidationError):
        Job.model_validate(
            {
                "job_id": "bilingual-job",
                "language": "bilingual",
                "duration_min": 10,
                "audience": "lab",
                "inputs": [{"path": "paper.pdf", "role": "primary-source"}],
            }
        )


def test_generated_figure_requires_reviewed_non_data_generation_record() -> None:
    with pytest.raises(ValidationError):
        Job.model_validate(
            {
                "job_id": "generated-job",
                "duration_min": 10,
                "audience": "lab",
                "inputs": [{"path": "figure.png", "role": "generated-figure"}],
            }
        )
    job = Job.model_validate(
        {
            "job_id": "generated-job",
            "duration_min": 10,
            "audience": "lab",
            "inputs": [
                {"path": "paper.pdf", "role": "primary-source"},
                {
                    "path": "figure.png",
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
        }
    )
    assert job.inputs[1].generation is not None
    assert job.inputs[1].generation.represents_observed_data is False


def test_reference_figure_requires_exact_source_metadata() -> None:
    with pytest.raises(ValidationError, match="reference-figure inputs require"):
        Job.model_validate(
            {
                "job_id": "reference-job",
                "duration_min": 10,
                "audience": "lab",
                "inputs": [
                    {"path": "paper.pdf", "role": "primary-source"},
                    {"path": "figure.png", "role": "reference-figure"},
                ],
            }
        )


def test_deck_plan_12_requires_background_visual_or_exact_request() -> None:
    base_slide = {
        "layout": "text-only",
        "communicative_goal": "frame the paper",
        "title_mode": "descriptive",
        "title": "Background",
        "target_seconds": 30,
        "claim_ids": ["c1"],
    }
    with pytest.raises(ValidationError, match="paper figure or visual_request"):
        DeckPlan.model_validate(
            {
                "schema_version": "1.2",
                "job_id": "visual-contract",
                "language": "en-US",
                "audience": "lab",
                "primary_message": "test",
                "critical_frame": {
                    "phenomenon": {
                        "construct": "pain",
                        "temporal_scales": ["seconds"],
                        "observability": "rating",
                        "short_timescale_rationale": "ratings vary",
                        "citation_ids": ["c-ref"],
                    },
                    "prior_art": [
                        {
                            "approach": "group model",
                            "training_unit": "people",
                            "evaluation_unit": "people",
                            "strength": "shared signal",
                            "limitation": "individual fit",
                            "paper_increment": "within-person model",
                            "citation_ids": ["c-ref"],
                        }
                    ],
                    "evaluation_questions": ["q1", "q2", "q3"],
                    "terminology_guardrails": [],
                },
                "claims": [
                    {
                        "claim_id": "c1",
                        "text": "claim",
                        "origin": "source-supported",
                        "status": "supported",
                        "scope": "observation",
                        "assessment": {
                            "demonstrated": "yes",
                            "not_demonstrated": "no",
                            "alternative_explanations": [],
                            "next_test": "test",
                        },
                        "evidence_source_ids": [],
                    }
                ],
                "slides": [
                    {**base_slide, "slide_id": f"s{i}", "section_role": "background"}
                    for i in range(4)
                ],
            }
        )


def test_deck_plan_11_requires_critical_frame_and_claim_assessment() -> None:
    with pytest.raises(ValidationError, match="critical_frame"):
        DeckPlan.model_validate(
            {
                "schema_version": "1.1",
                "job_id": "critical-job",
                "language": "zh-CN",
                "audience": "lab",
                "primary_message": "test",
                "claims": [],
                "slides": [
                    {
                        "slide_id": f"s{i}",
                        "layout": "text-only",
                        "communicative_goal": "test",
                        "title_mode": "descriptive",
                        "title": f"Slide {i}",
                        "target_seconds": 30,
                    }
                    for i in range(4)
                ],
            }
        )


def test_external_literature_citation_requires_locator_not_input_source() -> None:
    citation = CitationRecord.model_validate(
        {
            "citation_id": "prior-art",
            "source_kind": "external-literature",
            "short_text": "Prior art",
            "full_text": "Prior art citation",
            "doi": "10.1000/example",
            "status": "verified",
        }
    )
    assert citation.source_id is None
    with pytest.raises(ValidationError, match="DOI or URL"):
        CitationRecord.model_validate(
            {
                "citation_id": "missing",
                "source_kind": "external-literature",
                "short_text": "Missing",
                "full_text": "Missing locator",
                "status": "verified",
            }
        )
