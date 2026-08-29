# Repository Guidelines

## Project Structure & Module Organization

This repository contains a Codex skill plus a deterministic Python/TypeScript toolchain. Keep the root limited to project-wide files such as `SKILL.md`, manifests, and tool configuration.

- `scripts/python/minimal_academic_slides/` for the `mas` CLI, ingestion, asset preparation, rendering, and QA.
- `scripts/pptx/` for TypeScript/PptxGenJS composition; `scripts/render/` for PowerPoint export.
- `assets/` for theme tokens only; slide figures must come from a job's paper crops or disclosed generated figures.
- `references/` for scenario methods, design rules, implementation specifications, and their source catalog.
- `schemas/` for versioned job and deck-plan contracts.
- `tests/` for unit, fixture, golden-render, and evaluation suites.
- `examples/` for small, renderable demonstration decks.

Do not commit generated presentations or build output; place them in `dist/` and add that directory to `.gitignore`.

## Build, Test, and Development Commands

Use Python 3.12 with `uv` and Node 22 with npm:

- `uv sync --extra dev` and `npm ci` — install locked dependencies.
- `uv run pytest` / `npm test` — run Python and TypeScript tests.
- `uv run ruff check .` / `npm run typecheck` — lint Python and type-check TypeScript.
- `uv run mas ingest examples/paper-mvp/job.yaml` — extract the synthetic paper fixture.
- `uv run mas build ...`, `render ...`, then `qa ...` — exercise the end-to-end pipeline.

## Coding Style & Naming Conventions

Use UTF-8 and two-space indentation for Markdown, YAML, JSON, and TypeScript; Python follows Ruff formatting. Prefer `kebab-case` filenames, `PascalCase` types/components, and `camelCase` TypeScript identifiers. Keep scientific content in contracts, never in reusable renderer components.

## Testing Guidelines

Add pytest or Vitest coverage for every behavior change. Use `test_*.py` and `*.test.ts`. Use `examples/lee-2026/job.yaml` as the primary local end-to-end visual benchmark when its ignored source PDF is available; keep the synthetic example for CI. Visual changes require PowerPoint rendering, `mas qa`, and full-size inspection of every slide plus the contact sheet. Never accept an unreviewed crop or an overflow error.

## Commit & Pull Request Guidelines

Use concise Conventional Commit subjects, such as `feat: add citation layout` or `docs: explain theme tokens`. Pull requests should explain motivation and scope, list verification performed, link related issues, and include rendered before/after images for visual changes. Do not commit `dist/`, unpublished papers, or generated presentations.
