from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path

from .models import Job
from .paths import resolve_workspace_path


def _command_info(name: str) -> dict[str, str | bool | None]:
    executable = shutil.which(name)
    if not executable:
        return {"available": False, "path": None, "version": None}
    version = None
    try:
        version_args = {
            "pdftoppm": ["-v"],
            "powershell": ["-NoProfile", "-Command", "$PSVersionTable.PSVersion.ToString()"],
        }.get(name, ["--version"])
        result = subprocess.run(
            [executable, *version_args], capture_output=True, text=True, timeout=10, check=False
        )
        version = (result.stdout or result.stderr).strip().splitlines()[0]
    except (OSError, subprocess.SubprocessError, IndexError):
        pass
    return {"available": True, "path": executable, "version": version}


def _powerpoint_registered() -> bool:
    if os.name != "nt":
        return False
    result = subprocess.run(
        [
            "powershell",
            "-NoProfile",
            "-Command",
            "Test-Path 'Registry::HKEY_CLASSES_ROOT\\PowerPoint.Application\\CLSID'",
        ],
        capture_output=True,
        text=True,
        timeout=15,
        check=False,
    )
    return result.stdout.strip().lower() == "true"


def _font_available(font_name: str) -> bool:
    if os.name == "nt":
        import winreg

        normalized = font_name.lower().replace(" ", "")
        try:
            with winreg.OpenKey(
                winreg.HKEY_LOCAL_MACHINE,
                r"SOFTWARE\Microsoft\Windows NT\CurrentVersion\Fonts",
            ) as key:
                for index in range(winreg.QueryInfoKey(key)[1]):
                    display_name, _, _ = winreg.EnumValue(key, index)
                    if normalized in display_name.lower().replace(" ", ""):
                        return True
        except OSError:
            pass
        font_dir = Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts"
        return any(normalized in path.stem.lower().replace(" ", "") for path in font_dir.glob("*"))
    result = subprocess.run(
        ["fc-match", font_name], capture_output=True, text=True, timeout=10, check=False
    )
    return result.returncode == 0 and bool(result.stdout.strip())


def run_preflight(job: Job, root: Path) -> dict[str, object]:
    inputs = []
    for item in job.inputs:
        try:
            path = resolve_workspace_path(root, item.path)
            inputs.append({"path": item.path, "readable": path.is_file(), "error": None})
        except (FileNotFoundError, ValueError) as exc:
            inputs.append({"path": item.path, "readable": False, "error": str(exc)})

    tools = {name: _command_info(name) for name in ("node", "npm", "pdftoppm", "powershell")}
    powerpoint_available = _powerpoint_registered()
    tools["powerpoint"] = {
        "available": powerpoint_available,
        "path": "PowerPoint.Application COM" if powerpoint_available else None,
        "version": None,
    }
    fonts = {name: _font_available(name) for name in ("Microsoft YaHei", "Arial")}
    hard_failures = [entry["path"] for entry in inputs if not entry["readable"]]
    if not tools["node"]["available"]:
        hard_failures.append("node")
    warnings = []
    if not powerpoint_available:
        warnings.append("render-not-run: PowerPoint unavailable")
    warnings.extend(
        f"font fallback required: {name}" for name, available in fonts.items() if not available
    )
    return {
        "schema_version": "1.0",
        "job_id": job.job_id,
        "status": "failed" if hard_failures else "ready",
        "inputs": inputs,
        "tools": tools,
        "fonts": fonts,
        "hard_failures": hard_failures,
        "warnings": warnings,
    }
