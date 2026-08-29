from __future__ import annotations

import re
from pathlib import Path

import pymupdf as fitz
from PIL import Image

from .models import (
    AssetsManifest,
    CitationRecord,
    Citations,
    FigureAsset,
    Job,
    PageRecord,
    ScientificIntegrity,
    SourceLocator,
    SourceRecord,
    TextBlock,
    write_json_model,
)
from .paths import relative_posix, resolve_workspace_path

DOI_PATTERN = re.compile(r"10\.\d{4,9}/[-._;()/:A-Z0-9]+", re.IGNORECASE)


def _page_record(page: fitz.Page) -> PageRecord:
    blocks = []
    for block in page.get_text("blocks"):
        text = " ".join(str(block[4]).split())
        if text:
            blocks.append(TextBlock(bbox=tuple(float(v) for v in block[:4]), text=text))
    return PageRecord(
        page=page.number + 1,
        width_pt=float(page.rect.width),
        height_pt=float(page.rect.height),
        text=page.get_text("text").strip(),
        text_blocks=blocks,
    )


def ingest_primary_pdf(job: Job, root: Path, out_dir: Path) -> tuple[AssetsManifest, Citations]:
    primary = [item for item in job.inputs if item.role == "primary-source"]
    if len(primary) != 1:
        raise ValueError("Paper Presentation MVP requires exactly one primary-source PDF")
    pdf_path = resolve_workspace_path(root, primary[0].path)
    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("primary-source must be a PDF")

    source_id = "source-001"
    renders_dir = out_dir / "renders" / source_id
    extracted_dir = out_dir / "extracted" / source_id
    renders_dir.mkdir(parents=True, exist_ok=True)
    extracted_dir.mkdir(parents=True, exist_ok=True)

    doc = fitz.open(pdf_path)
    if doc.needs_pass:
        source = SourceRecord(
            source_id=source_id,
            path=relative_posix(root, pdf_path),
            media_type="application/pdf",
            status="encrypted",
            pages=[],
        )
        return AssetsManifest(job_id=job.job_id, sources=[source], assets=[]), Citations(
            job_id=job.job_id, citations=[]
        )

    metadata = doc.metadata or {}
    pages: list[PageRecord] = []
    assets: list[FigureAsset] = []
    text_characters = 0
    image_number = 0
    seen_xrefs: set[int] = set()
    first_pages_text: list[str] = []

    for page in doc:
        record = _page_record(page)
        pages.append(record)
        text_characters += len(record.text)
        if page.number < 5:
            first_pages_text.append(record.text)

        pix = page.get_pixmap(matrix=fitz.Matrix(300 / 72, 300 / 72), alpha=False)
        page_path = renders_dir / f"page-{page.number + 1:03d}.png"
        pix.save(page_path)
        assets.append(
            FigureAsset(
                asset_id=f"{source_id}-page-{page.number + 1:03d}",
                source_id=source_id,
                path=relative_posix(root, page_path),
                kind="page-render",
                width_px=pix.width,
                height_px=pix.height,
                source_locator=SourceLocator(page=page.number + 1),
                operations=["render@300dpi"],
                scientific_integrity=ScientificIntegrity(reviewed=False),
            )
        )

        for image in page.get_images(full=True):
            xref = int(image[0])
            if xref in seen_xrefs:
                continue
            seen_xrefs.add(xref)
            extracted = doc.extract_image(xref)
            image_bytes = extracted.get("image")
            extension = str(extracted.get("ext", "bin"))
            if not image_bytes:
                continue
            image_number += 1
            image_path = extracted_dir / f"image-{image_number:03d}.{extension}"
            image_path.write_bytes(image_bytes)
            try:
                with Image.open(image_path) as opened:
                    width_px, height_px = opened.size
            except OSError:
                width_px = height_px = None
            assets.append(
                FigureAsset(
                    asset_id=f"{source_id}-image-{image_number:03d}",
                    source_id=source_id,
                    path=relative_posix(root, image_path),
                    kind="embedded-image",
                    width_px=width_px,
                    height_px=height_px,
                    source_locator=SourceLocator(page=page.number + 1),
                    operations=[f"extract-xref:{xref}"],
                    scientific_integrity=ScientificIntegrity(reviewed=False),
                )
            )

    joined = "\n".join(first_pages_text)
    doi_match = DOI_PATTERN.search(joined)
    doi = doi_match.group(0).rstrip(".,;)") if doi_match else None
    status = "needs-ocr" if pages and text_characters / len(pages) < 40 else "ok"
    title = metadata.get("title") or next(
        (line for line in joined.splitlines() if len(line) > 20), None
    )
    source = SourceRecord(
        source_id=source_id,
        source_role="primary-source",
        path=relative_posix(root, pdf_path),
        media_type="application/pdf",
        status=status,
        title=title,
        doi=doi,
        pages=pages,
    )
    sources = [source]
    short_text = title or pdf_path.stem
    citation_records = [
        CitationRecord(
            citation_id="citation-001",
            source_id=source_id,
            short_text=short_text,
            full_text=f"{short_text}. {doi or 'DOI unverified.'}",
            doi=doi,
            url=f"https://doi.org/{doi}" if doi else None,
            status="unverified",
        )
    ]

    generated_inputs = [item for item in job.inputs if item.role == "generated-figure"]
    for generated_index, item in enumerate(generated_inputs, start=1):
        generated_path = resolve_workspace_path(root, item.path)
        try:
            with Image.open(generated_path) as opened:
                width_px, height_px = opened.size
                media_type = Image.MIME.get(opened.format or "", "application/octet-stream")
        except OSError as exc:
            raise ValueError(
                f"generated-figure must be a readable raster image: {item.path}"
            ) from exc
        assert item.generation is not None
        generated_source_id = f"source-generated-{generated_index:03d}"
        generated_asset_id = f"generated-figure-{generated_index:03d}"
        sources.append(
            SourceRecord(
                source_id=generated_source_id,
                source_role="generated-figure",
                path=relative_posix(root, generated_path),
                media_type=media_type,
                status="ok",
                title=generated_path.stem,
                pages=[],
                generation=item.generation,
            )
        )
        assets.append(
            FigureAsset(
                asset_id=generated_asset_id,
                source_id=generated_source_id,
                path=relative_posix(root, generated_path),
                kind="generated-figure",
                width_px=width_px,
                height_px=height_px,
                source_locator=SourceLocator(),
                operations=["register-generated-figure"],
                scientific_integrity=ScientificIntegrity(
                    reviewed=True,
                    generated_content_disclosed=True,
                    represents_observed_data=False,
                ),
            )
        )
        generator = item.generation.tool
        if item.generation.model:
            generator = f"{generator} ({item.generation.model})"
        citation_records.append(
            CitationRecord(
                citation_id=f"citation-generated-{generated_index:03d}",
                source_id=generated_source_id,
                short_text=f"AI-generated figure · {generator}",
                full_text=(
                    f"AI-generated conceptual figure using {generator}; reviewed by the presenter; "
                    "does not represent observed data."
                ),
                status="user-provided",
            )
        )

    reference_figures = [item for item in job.inputs if item.role == "reference-figure"]
    for reference_index, item in enumerate(reference_figures, start=1):
        reference_path = resolve_workspace_path(root, item.path)
        try:
            with Image.open(reference_path) as opened:
                width_px, height_px = opened.size
                media_type = Image.MIME.get(opened.format or "", "application/octet-stream")
        except OSError as exc:
            raise ValueError(
                f"reference-figure must be a readable raster image: {item.path}"
            ) from exc
        reference_source_id = f"source-reference-{reference_index:03d}"
        reference_asset_id = f"reference-figure-{reference_index:03d}"
        sources.append(
            SourceRecord(
                source_id=reference_source_id,
                source_role="reference-source",
                path=relative_posix(root, reference_path),
                media_type=media_type,
                status="ok",
                title=item.source_title,
                doi=item.doi,
                pages=[],
            )
        )
        assets.append(
            FigureAsset(
                asset_id=reference_asset_id,
                source_id=reference_source_id,
                path=relative_posix(root, reference_path),
                kind="embedded-image",
                width_px=width_px,
                height_px=height_px,
                source_locator=SourceLocator(figure=item.figure_ref),
                operations=["register-publisher-figure"],
                license=item.license,
                scientific_integrity=ScientificIntegrity(reviewed=False),
            )
        )
        citation_records.append(
            CitationRecord(
                citation_id=item.citation_id or f"citation-reference-{reference_index:03d}",
                source_id=reference_source_id,
                short_text=f"{item.source_title} · {item.figure_ref}",
                full_text=f"{item.source_title}, {item.figure_ref}.",
                doi=item.doi,
                url=item.url or (f"https://doi.org/{item.doi}" if item.doi else None),
                status="user-provided",
            )
        )

    manifest = AssetsManifest(job_id=job.job_id, sources=sources, assets=assets)
    return manifest, Citations(job_id=job.job_id, citations=citation_records)


def write_ingest_outputs(out_dir: Path, manifest: AssetsManifest, citations: Citations) -> None:
    write_json_model(out_dir / "assets-manifest.json", manifest)
    write_json_model(out_dir / "citations.json", citations)
    assumptions = ["# Assumptions and unresolved items", ""]
    for source in manifest.sources:
        if source.status == "needs-ocr":
            assumptions.append(f"- `{source.path}` appears scanned and requires OCR review.")
        elif source.status in {"encrypted", "unreadable"}:
            assumptions.append(f"- `{source.path}` could not be read: `{source.status}`.")
        if not source.doi:
            assumptions.append(
                f"- DOI metadata for `{source.path}` is unverified; do not guess it."
            )
    if len(assumptions) == 2:
        assumptions.append("- No ingest-stage assumptions were recorded.")
    (out_dir / "assumptions.md").write_text("\n".join(assumptions) + "\n", encoding="utf-8")
