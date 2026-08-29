---
name: minimal-academic-slides
description: Create a minimal, evidence-grounded Chinese or English Journal Club PowerPoint from a single scientific paper PDF. Use when the user asks for a paper presentation, paper sharing deck, journal club, or 论文汇报. Produces editable PPTX, speaker notes, citations, rendered previews, and QA artifacts; do not use for general business decks or unsupported multi-paper synthesis.
metadata:
  short-description: Build evidence-grounded paper presentation decks
---

# Minimal Academic Slides

Create a Paper Presentation from one scientific paper without inventing claims or altering scientific evidence.

## Workflow

1. Offer `zh-CN` and `en-US`, then use the selected language for all audience-facing slide text and speaker notes. Default to Chinese only when the user declines to choose. Confirm the audience, duration, and intended discussion outcome.
2. Read [report-scenario-methodology.md](references/report-scenario-methodology.md), focusing on Paper Presentation and the shared figure-reading protocol.
3. Read [minimal-scientific-slide-design.md](references/minimal-scientific-slide-design.md) before choosing slide layouts or cropping figures.
4. Create a relative-path job with `uv run mas init job.yaml --paper inputs/paper.pdf --language zh-CN` (or `en-US`), then run `uv run mas preflight job.yaml` and `uv run mas ingest job.yaml`.
5. Use `dist/<job-id>/assets-manifest.json` to build a critical evidence map before writing slides. Define the phenomenon and its relevant timescales, compare the paper with the strongest prior baseline, state the paper's actual increment, and list plausible alternative explanations. Mark unsupported or ambiguous interpretations `needs-review`; never infer missing values, methods, sample sizes, or citations.
6. Write DeckPlan 1.2 `deck-plan.json` and `citations.json` using the schemas in `schemas/`. For each included claim, record its scope and an assessment of **demonstrated / not demonstrated / alternative explanations / next discriminating test**. Assign every slide a `section_role`. Every `background` or `prior-art` slide must either use a reviewed figure extracted from a cited paper or include a `visual_request` naming the citation, exact Figure/panel, purpose, and extraction instructions. Never silently substitute a generic diagram.
7. Run a slide-economy pass. Adjacent slides that answer the same question or use the same figure group must be merged unless the later slide states a distinct `continuation_reason` (for example, a different reading task or a legibility-preserving panel split).
8. Run `uv run mas validate`, then `uv run mas build`, `uv run mas render`, and `uv run mas qa`. Fix all hard failures before calling the deck final.
9. Inspect every rendered slide at full size and inspect the contact sheet for pacing. Report unresolved scientific or rendering risks to the user.

## Non-negotiable constraints

- Keep one primary communicative goal per slide; multiple panels may form one evidence structure.
- Establish the report's evaluative questions near the beginning and return to them throughout; do not postpone all limits and alternative explanations to the final discussion.
- Describe methods at the level supported by the source. For example, an edge time series is an instantaneous cofluctuation measure; do not relabel it as stable functional connectivity without evidence.
- Use assertion titles by default only on evidence-bearing slides.
- Preserve axes, legends, scale bars, uncertainty encodings, units, and qualifiers when cropping; every crop must name its paper figure or panel in `figure_ref` (for example, `Fig. 3b`).
- Slide visuals may contain only text plus either a reviewed crop extracted from the paper or a disclosed generated conceptual figure. Never place raw page screenshots, stock media, icons, decorative graphics, or unrelated assets.
- Background figures follow the same evidence rule as result figures. Register an available publisher/paper figure as a `reference-figure` input with DOI/URL, exact `figure_ref`, and license when known. If the image is not locally available, keep the slide `needs-review` and provide an exact `visual_request` for the user; do not invent or redraw it.
- Never redraw a paper figure, chart, table, mechanism, or process with PowerPoint shapes, SVG, or renderer primitives. Do not add arrows, boxes, masks, highlights, or diagram elements. Explain reading order in adjacent text or speaker notes.
- A generated figure must include tool, prompt, model when known, review confirmation, and `represents_observed_data: false`. It may explain a concept but must never substitute for experimental evidence.
- Body text boxes must use deterministic content-height measurement plus resize-to-content behavior. Do not vertically center short copy inside a fixed-height body box, and do not shrink body text below 20 pt; split the slide instead.
- Put a `[Sources]` block in speaker notes for externally sourced claims and assets.
- Keep all inputs local. Do not upload unpublished or sensitive data without explicit authorization.
- Generated files belong in `dist/`; never overwrite the source PDF.

For implementation contracts, failure states, and CLI details, read [skill-architecture-and-implementation.md](references/skill-architecture-and-implementation.md).
