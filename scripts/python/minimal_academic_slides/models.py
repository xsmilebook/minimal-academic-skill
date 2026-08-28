from __future__ import annotations

import json
from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict, Field, model_validator

SCHEMA_VERSION = "1.0"


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid")


class GenerationRecord(StrictModel):
    tool: str = Field(min_length=1)
    prompt: str = Field(min_length=1)
    model: str | None = None
    reviewed: Literal[True]
    represents_observed_data: Literal[False]


class JobInput(StrictModel):
    path: str
    role: Literal["primary-source", "author-notes", "generated-figure"]
    generation: GenerationRecord | None = None

    @model_validator(mode="after")
    def validate_generation_record(self) -> JobInput:
        if self.role == "generated-figure" and self.generation is None:
            raise ValueError("generated-figure inputs require generation metadata")
        if self.role != "generated-figure" and self.generation is not None:
            raise ValueError("generation metadata is only valid for generated-figure inputs")
        return self


class JobConstraints(StrictModel):
    preserve_original_figure_colors: bool = True
    max_main_slides: int = Field(default=20, ge=4, le=60)


class Job(StrictModel):
    schema_version: Literal["1.0"] = SCHEMA_VERSION
    job_id: str = Field(pattern=r"^[a-z0-9][a-z0-9-]{1,63}$")
    scenario: Literal["paper-presentation"] = "paper-presentation"
    language: Literal["zh-CN", "en-US"] = "zh-CN"
    duration_min: int = Field(ge=5, le=60)
    audience: str = Field(min_length=1)
    primary_message: str | None = None
    desired_response: str | None = None
    theme: str = "assets/themes/minimal-science.yaml"
    inputs: list[JobInput] = Field(min_length=1)
    constraints: JobConstraints = Field(default_factory=JobConstraints)

    @model_validator(mode="after")
    def apply_language_defaults(self) -> Job:
        if self.desired_response is None:
            self.desired_response = (
                "Understand the key evidence and discuss its limitations"
                if self.language == "en-US"
                else "理解关键证据并讨论局限"
            )
        return self


class TextBlock(StrictModel):
    bbox: tuple[float, float, float, float]
    text: str


class PageRecord(StrictModel):
    page: int = Field(ge=1)
    width_pt: float
    height_pt: float
    text: str
    text_blocks: list[TextBlock]


class SourceRecord(StrictModel):
    source_id: str
    path: str
    sha256: str = Field(pattern=r"^[a-f0-9]{64}$")
    media_type: str
    status: Literal["ok", "needs-ocr", "encrypted", "unreadable"]
    title: str | None = None
    doi: str | None = None
    pages: list[PageRecord]
    generation: GenerationRecord | None = None


class SourceLocator(StrictModel):
    page: int | None = Field(default=None, ge=1)
    bbox: tuple[float, float, float, float] | None = None
    figure: str | None = None


class ScientificIntegrity(StrictModel):
    axes_kept: bool | None = None
    legend_kept: bool | None = None
    scale_bar_kept: bool | None = None
    reviewed: bool = False
    generated_content_disclosed: bool | None = None
    represents_observed_data: bool | None = None


class FigureAsset(StrictModel):
    asset_id: str
    source_id: str
    path: str
    sha256: str = Field(pattern=r"^[a-f0-9]{64}$")
    kind: Literal["page-render", "embedded-image", "paper-figure-crop", "generated-figure"]
    width_px: int | None = None
    height_px: int | None = None
    source_locator: SourceLocator
    operations: list[str] = Field(default_factory=list)
    license: str | None = None
    scientific_integrity: ScientificIntegrity = Field(default_factory=ScientificIntegrity)


class AssetsManifest(StrictModel):
    schema_version: Literal["1.0"] = SCHEMA_VERSION
    job_id: str
    sources: list[SourceRecord]
    assets: list[FigureAsset]


class CitationRecord(StrictModel):
    citation_id: str
    source_id: str
    short_text: str
    full_text: str
    doi: str | None = None
    url: str | None = None
    status: Literal["verified", "unverified", "user-provided"]


class Citations(StrictModel):
    schema_version: Literal["1.0"] = SCHEMA_VERSION
    job_id: str
    citations: list[CitationRecord]


class Claim(StrictModel):
    claim_id: str
    text: str
    origin: Literal[
        "source-explicit", "source-supported", "user-provided", "skill-inference", "unsupported"
    ]
    status: Literal["supported", "needs-review", "excluded"]
    confidence: float | None = Field(default=None, ge=0, le=1)
    evidence_source_ids: list[str]


class CropSpec(StrictModel):
    figure_ref: str = Field(min_length=1)
    x: float = Field(ge=0, le=1)
    y: float = Field(ge=0, le=1)
    w: float = Field(gt=0, le=1)
    h: float = Field(gt=0, le=1)
    integrity_reviewed: Literal[True]
    preserves: list[Literal["axes", "legend", "scale-bar", "uncertainty", "panel-label"]] = Field(
        default_factory=list
    )

    @model_validator(mode="after")
    def validate_bounds(self) -> CropSpec:
        if self.x + self.w > 1.000001 or self.y + self.h > 1.000001:
            raise ValueError("crop rectangle must remain inside normalized image bounds")
        return self


class PanelPlan(StrictModel):
    asset_id: str
    alt_text: str = Field(min_length=1)
    label: str | None = None
    caption: str | None = None
    crop: CropSpec | None = None


class ScienceMetadata(StrictModel):
    comparison_task: (
        Literal["locate", "compare", "rank", "estimate", "distribution", "trace"] | None
    ) = None
    shared_scale: bool | None = None
    sample_size: str | None = None
    uncertainty_definition: str | None = None
    units: str | None = None


class SlidePlan(StrictModel):
    slide_id: str
    layout: Literal["cover", "single-figure", "comparison", "figure-text", "text-only"]
    communicative_goal: str = Field(min_length=1)
    title_mode: Literal["assertion", "question", "descriptive"]
    title: str = Field(min_length=1)
    assertion: str | None = None
    body: list[str] = Field(default_factory=list, max_length=6)
    panels: list[PanelPlan] = Field(default_factory=list, max_length=2)
    science: ScienceMetadata | None = None
    takeaway: str | None = None
    notes: list[str] = Field(default_factory=list)
    target_seconds: int = Field(ge=10, le=600)
    citation_ids: list[str] = Field(default_factory=list)
    status: Literal["ready", "needs-review", "backup"] = "ready"

    @model_validator(mode="after")
    def validate_layout_capacity(self) -> SlidePlan:
        expected = {"single-figure": 1, "comparison": 2}
        if self.layout in expected and len(self.panels) != expected[self.layout]:
            raise ValueError(f"{self.layout} requires exactly {expected[self.layout]} panel(s)")
        if self.layout == "cover" and self.panels:
            raise ValueError("cover cannot contain figure panels")
        if self.layout == "text-only" and self.panels:
            raise ValueError("text-only cannot contain figure panels")
        if self.title_mode == "assertion" and not (self.assertion or self.title):
            raise ValueError("assertion title requires an assertion or title")
        return self


class DeckPlan(StrictModel):
    schema_version: Literal["1.0"] = SCHEMA_VERSION
    job_id: str
    scenario: Literal["paper-presentation"] = "paper-presentation"
    language: Literal["zh-CN", "en-US"]
    audience: str
    primary_message: str = Field(min_length=1)
    claims: list[Claim]
    slides: list[SlidePlan] = Field(min_length=4)


def load_yaml_model(path: Path, model_type: type[StrictModel]) -> StrictModel:
    return model_type.model_validate(yaml.safe_load(path.read_text(encoding="utf-8")))


def load_json_model(path: Path, model_type: type[StrictModel]) -> StrictModel:
    return model_type.model_validate_json(path.read_text(encoding="utf-8"))


def write_json_model(path: Path, model: StrictModel) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(model.model_dump(mode="json"), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
