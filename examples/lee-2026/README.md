# Lee 2026 English benchmark

This local benchmark produces a 14-slide English Journal Club deck. Source PDFs and publisher figures are intentionally ignored by Git.

Required local files:

- `examples/Lee 等 - 2026 - Personalized brain decoding of spontaneous pain in individuals with chronic pain.pdf` — the user-supplied primary paper.
- `examples/Lee et al - 2021 - Figure 1.png` — download the publisher's Figure 1 from `https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41591-020-1142-7/MediaObjects/41591_2020_1142_Fig1_HTML.png`. The deck crops panel b for the prior-art comparison. Check the article-level license before redistribution.

Slide 3 deliberately remains `needs-review`. Extract Baliki et al. (2006) Fig. 1A–B from the cited article, retaining the rating trace, axes, panel labels, and sustained/increasing phase definitions. The build also writes this request to `dist/lee-2026-pain-decoding/visual-requests.md`.

Run:

```powershell
uv run mas ingest examples/lee-2026/job.yaml
uv run mas validate examples/lee-2026/job.yaml --plan examples/lee-2026/deck-plan.json --citations examples/lee-2026/citations.json
uv run mas build examples/lee-2026/job.yaml --plan examples/lee-2026/deck-plan.json --citations examples/lee-2026/citations.json
uv run mas render examples/lee-2026/job.yaml
uv run mas qa examples/lee-2026/job.yaml
```
