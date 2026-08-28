from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw


class RenderUnavailableError(RuntimeError):
    pass


def run_pptx_builder(
    skill_root: Path,
    workspace_root: Path,
    plan_path: Path,
    manifest_path: Path,
    citations_path: Path,
    theme_path: Path,
    output_pptx: Path,
    layout_report: Path,
) -> None:
    npm = shutil.which("npm")
    if not npm:
        raise RenderUnavailableError("npm is required to run the PptxGenJS renderer")
    command = [
        npm,
        "exec",
        "--",
        "tsx",
        "scripts/pptx/render.ts",
        "--plan",
        str(plan_path),
        "--assets",
        str(manifest_path),
        "--citations",
        str(citations_path),
        "--theme",
        str(theme_path),
        "--output",
        str(output_pptx),
        "--layout-report",
        str(layout_report),
        "--workspace",
        str(workspace_root),
    ]
    result = subprocess.run(command, cwd=skill_root, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise RuntimeError(f"PPTX renderer failed:\n{result.stdout}\n{result.stderr}")


def export_with_powerpoint(skill_root: Path, pptx_path: Path, pdf_path: Path) -> None:
    powershell = shutil.which("powershell")
    script = skill_root / "scripts" / "render" / "powerpoint-export.ps1"
    if not powershell or not script.exists():
        raise RenderUnavailableError("PowerShell renderer is unavailable")
    command = [
        powershell,
        "-NoProfile",
        "-ExecutionPolicy",
        "Bypass",
        "-File",
        str(script),
        "-InputPptx",
        str(pptx_path.resolve()),
        "-OutputPdf",
        str(pdf_path.resolve()),
    ]
    result = subprocess.run(command, cwd=skill_root, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise RenderUnavailableError(f"PowerPoint export failed:\n{result.stdout}\n{result.stderr}")


def render_pdf_pages(pdf_path: Path, renders_dir: Path) -> list[Path]:
    pdftoppm = shutil.which("pdftoppm")
    if not pdftoppm:
        raise RenderUnavailableError("pdftoppm is required for PNG rendering")
    renders_dir.mkdir(parents=True, exist_ok=True)
    for stale_render in renders_dir.glob("slide-*.png"):
        stale_render.unlink()
    prefix = renders_dir / "slide"
    result = subprocess.run(
        [pdftoppm, "-png", "-r", "144", str(pdf_path), str(prefix)],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        raise RenderUnavailableError(f"PDF rasterization failed: {result.stderr}")
    pages = sorted(renders_dir.glob("slide-*.png"))
    if not pages:
        raise RenderUnavailableError("PDF rasterization produced no slide images")
    return pages


def create_contact_sheet(images: list[Path], output_path: Path, columns: int = 4) -> None:
    opened = [Image.open(path).convert("RGB") for path in images]
    try:
        thumb_width = 480
        thumb_height = round(thumb_width * 9 / 16)
        label_height = 28
        rows = (len(opened) + columns - 1) // columns
        sheet = Image.new(
            "RGB", (columns * thumb_width, rows * (thumb_height + label_height)), "white"
        )
        draw = ImageDraw.Draw(sheet)
        for index, image in enumerate(opened):
            copy = image.copy()
            copy.thumbnail((thumb_width, thumb_height))
            x = (index % columns) * thumb_width
            y = (index // columns) * (thumb_height + label_height)
            sheet.paste(copy, (x, y))
            draw.text((x + 8, y + thumb_height + 5), f"Slide {index + 1}", fill="#202124")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        sheet.save(output_path)
    finally:
        for image in opened:
            image.close()


def write_render_status(path: Path, status: str, **details: object) -> None:
    path.write_text(
        json.dumps({"schema_version": "1.0", "status": status, **details}, indent=2) + "\n",
        encoding="utf-8",
    )
