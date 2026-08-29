from __future__ import annotations

import json
from enum import StrEnum
from pathlib import Path

import typer
import yaml

from .assets import prepare_assets
from .ingest import ingest_primary_pdf, write_ingest_outputs
from .models import (
    AssetsManifest,
    Citations,
    DeckPlan,
    Job,
    load_json_model,
    load_yaml_model,
    write_json_model,
)
from .paths import output_dir, relative_posix, repository_root, resolve_workspace_path
from .preflight import run_preflight
from .qa import collect_issues, write_qa_report
from .render import (
    RenderUnavailableError,
    create_contact_sheet,
    export_with_powerpoint,
    render_pdf_pages,
    run_pptx_builder,
    write_render_status,
)

app = typer.Typer(no_args_is_help=True, help="Minimal Academic Slides deterministic toolchain")


class LanguageOption(StrEnum):
    chinese = "zh-CN"
    english = "en-US"


def _job(path: Path) -> tuple[Job, Path, Path]:
    workspace_root = Path.cwd().resolve()
    job_path = path if path.is_absolute() else workspace_root / path
    job = load_yaml_model(job_path, Job)
    assert isinstance(job, Job)
    return job, workspace_root, output_dir(workspace_root, job.job_id)


def _artifact_paths(
    out_dir: Path, plan: Path | None, assets: Path | None, citations: Path | None
) -> tuple[Path, Path, Path]:
    return (
        plan or out_dir / "deck-plan.json",
        assets or out_dir / "assets-manifest.json",
        citations or out_dir / "citations.json",
    )


def _write_visual_requests(out_dir: Path, deck: DeckPlan, citations: Citations) -> None:
    citation_map = {item.citation_id: item for item in citations.citations}
    requests = [slide for slide in deck.slides if slide.visual_request is not None]
    lines = ["# Visual extraction requests", ""]
    if not requests:
        lines.append("No user-supplied reference figures are pending.")
    for slide in requests:
        request = slide.visual_request
        assert request is not None
        citation = citation_map.get(request.citation_id)
        lines.extend(
            [
                f"## {slide.slide_id}: {slide.title}",
                "",
                f"- Source: {citation.full_text if citation else request.citation_id}",
                f"- Figure/panel: `{request.figure_ref}`",
                f"- Purpose: {request.purpose}",
                f"- Extraction: {request.extraction_instruction}",
                f"- Status: `{request.status}`",
                "",
            ]
        )
    (out_dir / "visual-requests.md").write_text("\n".join(lines), encoding="utf-8")


@app.command("init")
def initialize_job(
    job_file: Path = typer.Argument(..., help="Relative path for the new job.yaml"),
    paper: Path = typer.Option(..., exists=True, readable=True, help="Paper PDF in the workspace"),
    language: LanguageOption = typer.Option(
        LanguageOption.chinese, help="Output language: zh-CN or en-US"
    ),
    job_id: str = typer.Option("paper-presentation"),
    audience: str = typer.Option("Cross-disciplinary research group"),
    duration_min: int = typer.Option(20, min=5, max=60),
) -> None:
    """Create a Chinese or English Paper Presentation job contract."""
    root = Path.cwd().resolve()
    output_path = resolve_workspace_path(root, str(job_file), must_exist=False)
    if output_path.exists():
        raise typer.BadParameter(f"refusing to overwrite existing job file: {job_file}")
    paper_path = paper.resolve()
    if root != paper_path and root not in paper_path.parents:
        raise typer.BadParameter("paper must be inside the current workspace")
    job = Job(
        job_id=job_id,
        language=language.value,
        duration_min=duration_min,
        audience=audience,
        inputs=[{"path": relative_posix(root, paper_path), "role": "primary-source"}],
    )
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        yaml.safe_dump(job.model_dump(mode="json"), allow_unicode=True, sort_keys=False),
        encoding="utf-8",
    )
    typer.echo(f"created {language.value} job: {output_path}")


@app.command()
def preflight(job_file: Path = typer.Argument(..., exists=True, readable=True)) -> None:
    """Check inputs, runtimes, fonts, and the Windows PowerPoint renderer."""
    job, root, out_dir = _job(job_file)
    report = run_preflight(job, root)
    report_path = out_dir / "preflight.json"
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    typer.echo(f"{report['status']}: {report_path}")
    if report["status"] == "failed":
        raise typer.Exit(code=2)


@app.command()
def ingest(job_file: Path = typer.Argument(..., exists=True, readable=True)) -> None:
    """Extract paper text, page renders, embedded images, and provenance."""
    job, root, out_dir = _job(job_file)
    manifest, citations = ingest_primary_pdf(job, root, out_dir)
    write_ingest_outputs(out_dir, manifest, citations)
    typer.echo(f"ingested {len(manifest.sources)} source(s), {len(manifest.assets)} asset(s)")
    if any(source.status != "ok" for source in manifest.sources):
        raise typer.Exit(code=3)


@app.command("validate")
def validate_contracts(
    job_file: Path = typer.Argument(..., exists=True, readable=True),
    plan: Path | None = typer.Option(None),
    assets: Path | None = typer.Option(None),
    citations: Path | None = typer.Option(None),
) -> None:
    """Validate schemas and cross-contract references."""
    job, root, out_dir = _job(job_file)
    plan_path, assets_path, citations_path = _artifact_paths(out_dir, plan, assets, citations)
    deck = load_json_model(plan_path, DeckPlan)
    manifest = load_json_model(assets_path, AssetsManifest)
    citation_set = load_json_model(citations_path, Citations)
    assert (
        isinstance(deck, DeckPlan)
        and isinstance(manifest, AssetsManifest)
        and isinstance(citation_set, Citations)
    )
    _write_visual_requests(out_dir, deck, citation_set)
    issues = collect_issues(job, deck, manifest, citation_set, root)
    errors = [issue for issue in issues if issue.severity == "error"]
    if errors:
        for issue in errors:
            typer.echo(f"ERROR {issue.code}: {issue.message}")
        raise typer.Exit(code=4)
    typer.echo(f"valid: {len(deck.slides)} slides, {len(issues)} warning(s)")


@app.command()
def build(
    job_file: Path = typer.Argument(..., exists=True, readable=True),
    plan: Path | None = typer.Option(None),
    assets: Path | None = typer.Option(None),
    citations: Path | None = typer.Option(None),
) -> None:
    """Prepare scientific assets and generate an editable PPTX."""
    job, root, out_dir = _job(job_file)
    plan_path, assets_path, citations_path = _artifact_paths(out_dir, plan, assets, citations)
    deck = load_json_model(plan_path, DeckPlan)
    manifest = load_json_model(assets_path, AssetsManifest)
    citation_set = load_json_model(citations_path, Citations)
    assert (
        isinstance(deck, DeckPlan)
        and isinstance(manifest, AssetsManifest)
        and isinstance(citation_set, Citations)
    )
    _write_visual_requests(out_dir, deck, citation_set)
    errors = [
        issue
        for issue in collect_issues(job, deck, manifest, citation_set, root)
        if issue.severity == "error"
    ]
    if errors:
        raise typer.BadParameter(f"contracts have {len(errors)} hard QA error(s); run mas validate")
    build_dir = out_dir / ".build"
    resolved_deck, resolved_manifest = prepare_assets(deck, manifest, root, build_dir)
    resolved_plan_path = build_dir / "deck-plan.resolved.json"
    resolved_manifest_path = build_dir / "assets-manifest.resolved.json"
    write_json_model(resolved_plan_path, resolved_deck)
    write_json_model(resolved_manifest_path, resolved_manifest)
    write_json_model(out_dir / "deck-plan.json", deck)
    write_json_model(out_dir / "assets-manifest.json", resolved_manifest)
    write_json_model(out_dir / "citations.json", citation_set)
    try:
        theme_path = resolve_workspace_path(root, job.theme)
    except FileNotFoundError:
        theme_path = resolve_workspace_path(repository_root(), job.theme)
    output_pptx = out_dir / "presentation.pptx"
    layout_report = out_dir / "layout-report.json"
    run_pptx_builder(
        repository_root(),
        root,
        resolved_plan_path,
        resolved_manifest_path,
        citations_path,
        theme_path,
        output_pptx,
        layout_report,
    )
    typer.echo(f"built: {output_pptx}")


@app.command()
def render(job_file: Path = typer.Argument(..., exists=True, readable=True)) -> None:
    """Render PPTX through Windows PowerPoint, then create PNG previews."""
    job, root, out_dir = _job(job_file)
    pptx_path = out_dir / "presentation.pptx"
    pdf_path = out_dir / "presentation.pdf"
    status_path = out_dir / "render-status.json"
    try:
        export_with_powerpoint(repository_root(), pptx_path, pdf_path)
        renders = render_pdf_pages(pdf_path, out_dir / "renders" / "slides")
        create_contact_sheet(renders, out_dir / "renders" / "contact-sheet.png")
        write_render_status(
            status_path, "rendered", pdf=str(pdf_path.relative_to(root)), pages=len(renders)
        )
        typer.echo(f"rendered {len(renders)} slide(s): {pdf_path}")
    except RenderUnavailableError as exc:
        write_render_status(status_path, "render-not-run", reason=str(exc))
        typer.echo(f"render-not-run: {exc}")
        raise typer.Exit(code=5) from exc


@app.command()
def qa(
    job_file: Path = typer.Argument(..., exists=True, readable=True),
    plan: Path | None = typer.Option(None),
    assets: Path | None = typer.Option(None),
    citations: Path | None = typer.Option(None),
) -> None:
    """Run scientific, provenance, timing, geometry, and packaging checks."""
    job, root, out_dir = _job(job_file)
    plan_path, assets_path, citations_path = _artifact_paths(out_dir, plan, assets, citations)
    deck = load_json_model(plan_path, DeckPlan)
    manifest_path = out_dir / ".build" / "assets-manifest.resolved.json"
    if not manifest_path.exists():
        manifest_path = assets_path
    manifest = load_json_model(manifest_path, AssetsManifest)
    citation_set = load_json_model(citations_path, Citations)
    assert (
        isinstance(deck, DeckPlan)
        and isinstance(manifest, AssetsManifest)
        and isinstance(citation_set, Citations)
    )
    issues = collect_issues(job, deck, manifest, citation_set, root, out_dir / "layout-report.json")
    render_status = out_dir / "render-status.json"
    if (
        not render_status.exists()
        or json.loads(render_status.read_text(encoding="utf-8")).get("status") != "rendered"
    ):
        from .qa import Issue

        issues.append(
            Issue(
                "error", "RENDER_NOT_VERIFIED", "PowerPoint render must pass before final delivery"
            )
        )
    report = write_qa_report(out_dir, issues)
    typer.echo(f"{report['status']}: {out_dir / 'qa-report.html'}")
    if report["status"] == "failed":
        raise typer.Exit(code=6)


if __name__ == "__main__":
    app()
