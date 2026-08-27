# Repository Guidelines

## Project Structure & Module Organization

This repository is an early skill scaffold; implementation code, tests, and build configuration have not yet been added. Keep the root limited to project-wide files such as `SKILL.md`, `README.md`, license information, and tool configuration. Use this layout as the slide system develops:

- `scripts/` for ingestion, planning, figure processing, PPTX generation, and QA tools.
- `assets/` for themes, icons, diagrams, and other reusable media.
- `references/` for scenario methods, design rules, implementation specifications, and their source catalog.
- `schemas/` for versioned job and deck-plan contracts.
- `tests/` for unit, fixture, golden-render, and evaluation suites.
- `examples/` for small, renderable demonstration decks.

Do not commit generated presentations or build output; place them in `dist/` and add that directory to `.gitignore`.

## Build, Test, and Development Commands

No package manager or build tool is configured yet. Before introducing one, document its required version and add reproducible scripts rather than relying on global commands. At present, contributors should run:

- `git status --short` — confirm only intended files are staged or modified.
- `git diff --check` — detect trailing whitespace and malformed conflict markers.

When a toolchain is added, expose standard commands such as `npm run dev`, `npm test`, and `npm run build` through the project manifest and update this guide and `README.md` in the same change.

## Coding Style & Naming Conventions

Use UTF-8 text, two-space indentation for Markdown, YAML, JSON, CSS, and JavaScript/TypeScript, and ensure files end with a newline. Prefer `kebab-case` filenames (`title-slide.ts`, `citation-list.css`), `PascalCase` for components, and `camelCase` for functions and variables. Keep slide content separate from reusable layout and theme logic. Commit formatter and linter configuration alongside the first source files.

## Testing Guidelines

Every new feature should include an automated test once a test framework exists. Name tests after the unit under test, for example `tests/layouts/title-slide.test.ts`. For visual changes, render an example deck and inspect text overflow, image scaling, citations, and common aspect ratios. Include before-and-after screenshots in the pull request when appearance changes.

## Commit & Pull Request Guidelines

There is no existing commit history to establish a local convention. Use concise, imperative subjects, optionally with Conventional Commit prefixes, such as `feat: add citation layout` or `docs: explain theme tokens`. Pull requests should explain the motivation and scope, list verification performed, link related issues, and call out generated-file or dependency changes. Keep each pull request focused and avoid unrelated formatting churn.
