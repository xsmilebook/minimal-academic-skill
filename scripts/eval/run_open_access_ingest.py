from __future__ import annotations

import json
import urllib.request
from pathlib import Path

from minimal_academic_slides.ingest import ingest_primary_pdf
from minimal_academic_slides.models import Job, write_json_model

PAPERS = (
    (
        "computer-science",
        "https://arxiv.org/pdf/1706.03762",
    ),
    (
        "scientific-communication",
        "https://journals.plos.org/ploscompbiol/article/file?id=10.1371/journal.pcbi.1009554&type=printable",
    ),
    (
        "cognitive-psychology",
        "https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2012.00230/pdf",
    ),
)


def download(url: str, destination: Path) -> None:
    request = urllib.request.Request(url, headers={"User-Agent": "minimal-academic-slides/0.1"})
    with urllib.request.urlopen(request, timeout=60) as response:
        content = response.read()
    if not content.startswith(b"%PDF"):
        raise ValueError(f"URL did not return a PDF: {url}")
    destination.write_bytes(content)


def main() -> None:
    workspace = Path.cwd().resolve()
    eval_root = workspace / "dist" / "open-access-ingest"
    input_dir = eval_root / "inputs"
    input_dir.mkdir(parents=True, exist_ok=True)
    summary: list[dict[str, object]] = []
    for index, (discipline, url) in enumerate(PAPERS, start=1):
        paper_path = input_dir / f"paper-{index:02d}.pdf"
        if not paper_path.exists():
            download(url, paper_path)
        job = Job(
            job_id=f"oa-{index:02d}",
            duration_min=15,
            audience="cross-disciplinary research group",
            inputs=[
                {
                    "path": paper_path.relative_to(workspace).as_posix(),
                    "role": "primary-source",
                }
            ],
        )
        job_out = eval_root / job.job_id
        manifest, citations = ingest_primary_pdf(job, workspace, job_out)
        write_json_model(job_out / "assets-manifest.json", manifest)
        write_json_model(job_out / "citations.json", citations)
        source = manifest.sources[0]
        summary.append(
            {
                "discipline": discipline,
                "url": url,
                "status": source.status,
                "pages": len(source.pages),
                "assets": len(manifest.assets),
                "doi": source.doi,
            }
        )
    output = eval_root / "summary.json"
    output.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
