from __future__ import annotations

import hashlib
from pathlib import Path


class UnsafePathError(ValueError):
    pass


def repository_root() -> Path:
    return Path(__file__).resolve().parents[3]


def resolve_workspace_path(root: Path, relative_path: str, *, must_exist: bool = True) -> Path:
    candidate = Path(relative_path)
    if candidate.is_absolute():
        raise UnsafePathError(f"absolute paths are not allowed in contracts: {relative_path}")
    resolved_root = root.resolve()
    resolved = (resolved_root / candidate).resolve()
    if resolved != resolved_root and resolved_root not in resolved.parents:
        raise UnsafePathError(f"path escapes the repository workspace: {relative_path}")
    if must_exist and not resolved.exists():
        raise FileNotFoundError(resolved)
    return resolved


def relative_posix(root: Path, path: Path) -> str:
    return path.resolve().relative_to(root.resolve()).as_posix()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def output_dir(root: Path, job_id: str) -> Path:
    path = root / "dist" / job_id
    path.mkdir(parents=True, exist_ok=True)
    return path
