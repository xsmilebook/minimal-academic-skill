from __future__ import annotations

from pathlib import Path

import pytest
from minimal_academic_slides.paths import UnsafePathError, resolve_workspace_path


def test_rejects_workspace_escape(tmp_path: Path) -> None:
    with pytest.raises(UnsafePathError):
        resolve_workspace_path(tmp_path, "../outside.pdf", must_exist=False)


def test_accepts_relative_workspace_path(tmp_path: Path) -> None:
    target = tmp_path / "inputs" / "paper.pdf"
    target.parent.mkdir()
    target.write_bytes(b"pdf")
    assert resolve_workspace_path(tmp_path, "inputs/paper.pdf") == target.resolve()
