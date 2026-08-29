from __future__ import annotations

import html
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

from .models import AssetsManifest, Citations, DeckPlan, Job
from .paths import resolve_workspace_path


@dataclass(frozen=True)
class Issue:
    severity: str
    code: str
    message: str
    slide_id: str | None = None


def _box_overlap(a: dict[str, float], b: dict[str, float]) -> bool:
    return not (
        a["x"] + a["w"] <= b["x"]
        or b["x"] + b["w"] <= a["x"]
        or a["y"] + a["h"] <= b["y"]
        or b["y"] + b["h"] <= a["y"]
    )


def collect_issues(
    job: Job,
    deck: DeckPlan,
    manifest: AssetsManifest,
    citations: Citations,
    root: Path,
    layout_report_path: Path | None = None,
) -> list[Issue]:
    issues: list[Issue] = []
    source_map = {source.source_id: source for source in manifest.sources}
    source_ids = set(source_map)
    asset_map = {asset.asset_id: asset for asset in manifest.assets}
    citation_map = {citation.citation_id: citation for citation in citations.citations}
    claim_ids: set[str] = set()

    if deck.job_id != job.job_id or manifest.job_id != job.job_id or citations.job_id != job.job_id:
        issues.append(Issue("error", "JOB_ID_MISMATCH", "Contract job_id values do not match"))
    if deck.language != job.language:
        issues.append(
            Issue(
                "error",
                "LANGUAGE_MISMATCH",
                "DeckPlan language must match the selected job language",
            )
        )
    if deck.schema_version == "1.0":
        issues.append(
            Issue(
                "warning",
                "LEGACY_DECK_PLAN",
                "DeckPlan 1.0 is accepted for compatibility but lacks the critical-analysis contract",
            )
        )

    for source in manifest.sources:
        if source.status != "ok":
            severity = "error" if source.status in {"encrypted", "unreadable"} else "warning"
            issues.append(
                Issue(severity, f"SOURCE_{source.status.upper().replace('-', '_')}", source.path)
            )

    for citation in citations.citations:
        if citation.source_kind == "input" and citation.source_id not in source_ids:
            issues.append(Issue("error", "UNKNOWN_CITATION_SOURCE", citation.citation_id))
        if citation.source_kind == "external-literature" and not (citation.doi or citation.url):
            issues.append(Issue("error", "EXTERNAL_CITATION_NO_LOCATOR", citation.citation_id))
        if citation.status == "unverified":
            issues.append(Issue("warning", "UNVERIFIED_CITATION", citation.citation_id))

    for claim in deck.claims:
        if claim.claim_id in claim_ids:
            issues.append(Issue("error", "DUPLICATE_CLAIM_ID", claim.claim_id))
        claim_ids.add(claim.claim_id)
        for source_id in claim.evidence_source_ids:
            if source_id not in source_ids:
                issues.append(
                    Issue("error", "UNKNOWN_CLAIM_SOURCE", f"{claim.claim_id}: {source_id}")
                )
        for citation_id in claim.evidence_citation_ids:
            if citation_id not in citation_map:
                issues.append(
                    Issue("error", "UNKNOWN_CLAIM_CITATION", f"{claim.claim_id}: {citation_id}")
                )
        if claim.origin == "unsupported" and claim.status != "excluded":
            issues.append(Issue("error", "UNSUPPORTED_CLAIM_INCLUDED", claim.claim_id))

    if deck.critical_frame is not None:
        critical_citation_ids = set(deck.critical_frame.phenomenon.citation_ids)
        for comparison in deck.critical_frame.prior_art:
            critical_citation_ids.update(comparison.citation_ids)
        for guardrail in deck.critical_frame.terminology_guardrails:
            critical_citation_ids.update(guardrail.citation_ids)
        for citation_id in critical_citation_ids:
            if citation_id not in citation_map:
                issues.append(Issue("error", "UNKNOWN_CRITICAL_FRAME_CITATION", citation_id))

    seen_slide_ids: set[str] = set()
    total_seconds = 0
    previous_content_group: str | None = None
    for slide in deck.slides:
        total_seconds += slide.target_seconds
        if slide.slide_id in seen_slide_ids:
            issues.append(Issue("error", "DUPLICATE_SLIDE_ID", slide.slide_id, slide.slide_id))
        seen_slide_ids.add(slide.slide_id)
        if len(slide.title) > 80:
            issues.append(Issue("error", "TITLE_TOO_LONG", "Title risks wrapping", slide.slide_id))
        if deck.language == "en-US":
            audience_text = " ".join([slide.title, *slide.body, slide.takeaway or "", *slide.notes])
            if re.search(r"[\u3400-\u9fff]", audience_text):
                issues.append(
                    Issue(
                        "error",
                        "LANGUAGE_CONTENT_MISMATCH",
                        "English output contains Chinese audience-facing text",
                        slide.slide_id,
                    )
                )
        if sum(len(item) for item in slide.body) > 360:
            issues.append(
                Issue("error", "BODY_OVER_CAPACITY", "Split or shorten body copy", slide.slide_id)
            )
        if (
            deck.schema_version in {"1.1", "1.2"}
            and slide.layout != "cover"
            and not slide.claim_ids
        ):
            issues.append(
                Issue(
                    "error",
                    "MISSING_SLIDE_CLAIM",
                    "DeckPlan 1.1 content slides must reference at least one claim",
                    slide.slide_id,
                )
            )
        if slide.visual_request is not None:
            request = slide.visual_request
            if request.citation_id not in citation_map:
                issues.append(
                    Issue(
                        "error",
                        "UNKNOWN_VISUAL_REQUEST_CITATION",
                        request.citation_id,
                        slide.slide_id,
                    )
                )
            if request.citation_id not in slide.citation_ids:
                issues.append(
                    Issue(
                        "error",
                        "UNCITED_VISUAL_REQUEST",
                        "The requested reference figure must also appear in slide citation_ids",
                        slide.slide_id,
                    )
                )
            issues.append(
                Issue(
                    "warning",
                    "VISUAL_EXTRACTION_PENDING",
                    f"Extract {request.figure_ref}: {request.extraction_instruction}",
                    slide.slide_id,
                )
            )
        if (
            deck.schema_version == "1.2"
            and slide.section_role in {"background", "prior-art"}
            and not slide.panels
            and slide.visual_request is None
        ):
            issues.append(
                Issue(
                    "error",
                    "BACKGROUND_VISUAL_MISSING",
                    "Background/prior-art slides require a cited paper figure or an exact extraction request",
                    slide.slide_id,
                )
            )
        for claim_id in slide.claim_ids:
            if claim_id not in claim_ids:
                issues.append(Issue("error", "UNKNOWN_SLIDE_CLAIM", claim_id, slide.slide_id))
        if slide.content_group and slide.content_group == previous_content_group:
            if not slide.continuation_reason:
                issues.append(
                    Issue(
                        "error",
                        "REDUNDANT_ADJACENT_SLIDE",
                        "Adjacent slides in the same content group require a distinct continuation reason",
                        slide.slide_id,
                    )
                )
        elif slide.continuation_reason:
            issues.append(
                Issue(
                    "warning",
                    "ORPHAN_CONTINUATION_REASON",
                    "continuation_reason is only meaningful after the same content_group",
                    slide.slide_id,
                )
            )
        previous_content_group = slide.content_group
        if slide.layout != "cover" and not slide.citation_ids and (slide.panels or slide.assertion):
            issues.append(
                Issue(
                    "error",
                    "MISSING_SLIDE_CITATION",
                    "Evidence slide needs citations",
                    slide.slide_id,
                )
            )
        for citation_id in slide.citation_ids:
            if citation_id not in citation_map:
                issues.append(Issue("error", "UNKNOWN_CITATION", citation_id, slide.slide_id))
        cited_source_ids = {
            citation_map[citation_id].source_id
            for citation_id in slide.citation_ids
            if citation_id in citation_map and citation_map[citation_id].source_id is not None
        }
        for panel in slide.panels:
            asset = asset_map.get(panel.asset_id)
            if not asset:
                issues.append(Issue("error", "UNKNOWN_ASSET", panel.asset_id, slide.slide_id))
                continue
            try:
                resolve_workspace_path(root, asset.path)
            except (FileNotFoundError, ValueError) as exc:
                issues.append(Issue("error", "INVALID_ASSET_PATH", str(exc), slide.slide_id))
            if (asset.width_px or 0) < 1000 or (asset.height_px or 0) < 500:
                issues.append(
                    Issue("warning", "LOW_RESOLUTION_ASSET", panel.asset_id, slide.slide_id)
                )
            is_reviewed_crop_request = (
                asset.kind in {"page-render", "embedded-image"}
                and panel.crop is not None
                and panel.crop.integrity_reviewed
            )
            if panel.crop is not None and asset.kind not in {"page-render", "embedded-image"}:
                issues.append(
                    Issue(
                        "error",
                        "INVALID_CROP_SOURCE",
                        "Only paper-extracted images may receive a crop operation",
                        slide.slide_id,
                    )
                )
            if asset.kind not in {"paper-figure-crop", "generated-figure"} and not (
                is_reviewed_crop_request
            ):
                issues.append(
                    Issue(
                        "error",
                        "FORBIDDEN_VISUAL_SOURCE",
                        (
                            f"{panel.asset_id} is {asset.kind}; slides may only show reviewed paper "
                            "figure crops or disclosed generated figures"
                        ),
                        slide.slide_id,
                    )
                )
            if asset.source_id not in cited_source_ids:
                issues.append(
                    Issue(
                        "error",
                        "MISSING_ASSET_SOURCE_CITATION",
                        f"{panel.asset_id} requires a citation for source {asset.source_id}",
                        slide.slide_id,
                    )
                )
            if asset.kind == "paper-figure-crop" and not asset.scientific_integrity.reviewed:
                issues.append(Issue("error", "UNREVIEWED_CROP", panel.asset_id, slide.slide_id))
            if asset.kind == "paper-figure-crop" and not asset.source_locator.figure:
                issues.append(
                    Issue(
                        "error",
                        "MISSING_FIGURE_REFERENCE",
                        panel.asset_id,
                        slide.slide_id,
                    )
                )
            if asset.kind == "generated-figure":
                integrity = asset.scientific_integrity
                generated_source = source_map.get(asset.source_id)
                if generated_source is None or generated_source.generation is None:
                    issues.append(
                        Issue(
                            "error",
                            "MISSING_GENERATION_RECORD",
                            panel.asset_id,
                            slide.slide_id,
                        )
                    )
                if integrity.generated_content_disclosed is not True:
                    issues.append(
                        Issue(
                            "error",
                            "UNDISCLOSED_GENERATED_FIGURE",
                            panel.asset_id,
                            slide.slide_id,
                        )
                    )
                if integrity.represents_observed_data is not False:
                    issues.append(
                        Issue(
                            "error",
                            "GENERATED_FIGURE_AS_DATA",
                            "Generated figures may be conceptual only",
                            slide.slide_id,
                        )
                    )
        if slide.layout == "comparison":
            if slide.science is None:
                issues.append(
                    Issue(
                        "error",
                        "MISSING_SCIENCE_METADATA",
                        "Comparison slides require scale, sample, uncertainty, and unit metadata",
                        slide.slide_id,
                    )
                )
            else:
                if slide.science.shared_scale is not True and not slide.science.scale_note:
                    issues.append(
                        Issue(
                            "error",
                            "COMPARISON_SCALE_UNVERIFIED",
                            "Confirm a shared scale or explain the scale difference",
                            slide.slide_id,
                        )
                    )
                for field_name, code in (
                    ("sample_size", "MISSING_SAMPLE_SIZE"),
                    ("uncertainty_definition", "MISSING_UNCERTAINTY_DEFINITION"),
                    ("units", "MISSING_UNITS"),
                ):
                    if not getattr(slide.science, field_name):
                        issues.append(Issue("error", code, field_name, slide.slide_id))
        if slide.status == "needs-review":
            issues.append(Issue("warning", "SLIDE_NEEDS_REVIEW", slide.title, slide.slide_id))

    target_seconds = job.duration_min * 60
    if total_seconds > target_seconds * 1.05:
        issues.append(
            Issue("warning", "TIMING_OVER", f"{total_seconds}s exceeds {target_seconds}s target")
        )
    if total_seconds < target_seconds * 0.75:
        issues.append(
            Issue("warning", "TIMING_UNDER", f"{total_seconds}s is below {target_seconds}s target")
        )

    if layout_report_path and layout_report_path.exists():
        layout = json.loads(layout_report_path.read_text(encoding="utf-8"))
        slide_width = float(layout["slide_width"])
        slide_height = float(layout["slide_height"])
        for slide in layout["slides"]:
            elements = slide["elements"]
            for element in elements:
                if element["kind"] not in {
                    "title",
                    "body",
                    "image",
                    "figure-label",
                    "caption",
                    "takeaway",
                    "citation",
                    "page-number",
                    "deck-title",
                    "subtitle",
                }:
                    issues.append(
                        Issue(
                            "error",
                            "FORBIDDEN_RENDER_ELEMENT",
                            element["kind"],
                            slide["slide_id"],
                        )
                    )
                box = element["box"]
                if (
                    min(box.values()) < 0
                    or box["x"] + box["w"] > slide_width + 0.001
                    or box["y"] + box["h"] > slide_height + 0.001
                ):
                    issues.append(Issue("error", "OUT_OF_BOUNDS", element["id"], slide["slide_id"]))
                if element["kind"] == "body":
                    text_layout = element.get("text_layout", {})
                    if text_layout.get("fit_mode") != "resize":
                        issues.append(
                            Issue(
                                "error",
                                "BODY_NOT_RESIZE_TO_CONTENT",
                                element["id"],
                                slide["slide_id"],
                            )
                        )
                    measured_height = float(text_layout.get("measured_height", box["h"]))
                    max_height = float(text_layout.get("max_height", box["h"]))
                    measured_lines = int(text_layout.get("measured_lines", 0))
                    if measured_height > max_height + 0.001:
                        issues.append(
                            Issue(
                                "error",
                                "BODY_OVER_CAPACITY",
                                f"{element['id']} needs {measured_height:.2f}in, max {max_height:.2f}in",
                                slide["slide_id"],
                            )
                        )
                    if measured_lines <= 4 and box["h"] >= max_height * 0.8:
                        issues.append(
                            Issue(
                                "error",
                                "FIXED_OVERSIZED_BODY",
                                element["id"],
                                slide["slide_id"],
                            )
                        )
            for index, first in enumerate(elements):
                if first.get("allow_overlap"):
                    continue
                for second in elements[index + 1 :]:
                    if second.get("allow_overlap"):
                        continue
                    if _box_overlap(first["box"], second["box"]):
                        issues.append(
                            Issue(
                                "error",
                                "ELEMENT_OVERLAP",
                                f"{first['id']} / {second['id']}",
                                slide["slide_id"],
                            )
                        )

    absolute_pattern = re.compile(r"(?:[A-Za-z]:\\\\|/Users/|/home/)")
    for artifact in (deck, manifest, citations):
        serialized = json.dumps(artifact.model_dump(mode="json"), ensure_ascii=False)
        if absolute_pattern.search(serialized):
            issues.append(Issue("error", "ABSOLUTE_PATH_LEAK", artifact.__class__.__name__))
    return issues


def write_qa_report(out_dir: Path, issues: list[Issue]) -> dict[str, object]:
    errors = sum(issue.severity == "error" for issue in issues)
    warnings = sum(issue.severity == "warning" for issue in issues)
    status = "failed" if errors else "needs-review" if warnings else "passed"
    payload = {
        "schema_version": "1.0",
        "status": status,
        "summary": {"errors": errors, "warnings": warnings},
        "issues": [asdict(issue) for issue in issues],
    }
    (out_dir / "qa-report.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    rows = "\n".join(
        f"<tr><td>{html.escape(issue.severity)}</td><td>{html.escape(issue.code)}</td>"
        f"<td>{html.escape(issue.slide_id or '')}</td><td>{html.escape(issue.message)}</td></tr>"
        for issue in issues
    )
    document = f"""<!doctype html>
<html lang=\"en\"><head><meta charset=\"utf-8\"><title>MAS QA Report</title>
<style>body{{font:16px Arial,sans-serif;margin:40px;color:#202124}}table{{border-collapse:collapse;width:100%}}th,td{{border-bottom:1px solid #ddd;padding:8px;text-align:left}}.failed{{color:#b91c1c}}.passed{{color:#15803d}}</style></head>
<body><h1>QA Report: <span class=\"{status}\">{status}</span></h1>
<p>{errors} error(s), {warnings} warning(s)</p>
<table><thead><tr><th>Severity</th><th>Code</th><th>Slide</th><th>Message</th></tr></thead><tbody>{rows}</tbody></table>
</body></html>"""
    (out_dir / "qa-report.html").write_text(document, encoding="utf-8")
    return payload
