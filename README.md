# Minimal Academic Slides

An evidence-grounded Codex skill for turning a single scientific paper PDF into a concise Chinese or English Journal Club presentation. The Paper Presentation MVP generates an editable 16:9 PPTX, speaker notes, citations, rendered previews, and machine-readable QA artifacts.

## Architecture

- Codex performs scientific interpretation, claim-evidence mapping, and storyboard decisions through `SKILL.md`.
- Python 3.12 extracts PDF content with PyMuPDF, prepares traceable image crops, validates contracts, and runs QA.
- TypeScript and PptxGenJS generate the editable deck.
- Windows PowerPoint exports the reference PDF; Poppler creates PNG previews and a contact sheet.

No external model API is called by repository code. Inputs remain local unless the user explicitly chooses another workflow.

## Quick start

```powershell
uv sync --extra dev
npm ci
uv run python scripts/dev/create_fixture.py
uv run mas init examples/my-paper/job.yaml --paper inputs/paper.pdf --language zh-CN
uv run mas preflight examples/paper-mvp/job.yaml
uv run mas ingest examples/paper-mvp/job.yaml
Copy-Item examples/paper-mvp/deck-plan.json dist/synthetic-paper/deck-plan.json
uv run mas validate examples/paper-mvp/job.yaml
uv run mas build examples/paper-mvp/job.yaml
uv run mas render examples/paper-mvp/job.yaml
uv run mas qa examples/paper-mvp/job.yaml
```

Generated files are written to `dist/<job-id>/`. A deck is not final until PowerPoint rendering succeeds and `qa-report.json` contains no errors.

Choose `--language zh-CN` or `--language en-US` when initializing a job. The selected language controls visible copy, notes, and the primary font family.

## Reference evaluation

Use `examples/lee-2026/job.yaml` for the primary local end-to-end visual evaluation when the Lee et al. (2026) paper PDF is available at the path declared by that job. The PDF is intentionally ignored by Git; do not commit or redistribute it. The synthetic `paper-mvp` fixture remains the reproducible CI test input.

## Visual-source policy

The renderer accepts only text and reviewed figure images. A displayed image must be either a paper-PDF crop with an explicit `figure_ref` (for example, `Fig. 3b`) or a generated conceptual figure with complete generation metadata and an explicit declaration that it does not represent observed data. Raw paper pages, stock images, icons, decorative shapes, PowerPoint diagrams, chart redraws, arrows, boxes, and SVG reconstructions are rejected by the contracts or QA.

## Contracts and guidance

Versioned JSON Schemas live in `schemas/`. Theme tokens live in `assets/themes/minimal-science.yaml`. The research basis, seven-scenario roadmap, and implementation decisions are maintained in `references/` with source-level citations.

## Current scope

The MVP supports one text-readable paper PDF. OCR, multi-paper synthesis, thesis/proposal workflows, full LibreOffice compatibility, and existing-slide redesign remain planned extensions.
