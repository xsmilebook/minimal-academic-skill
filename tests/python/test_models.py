from __future__ import annotations

import pytest
from minimal_academic_slides.models import CropSpec, Job, SlidePlan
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
