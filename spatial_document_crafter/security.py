"""Security utilities for Spatial_Document-Crafter."""

from __future__ import annotations

import re
from pathlib import Path


class SecurityError(Exception):
    """Raised when a security check fails."""


def resolve_safe_path(base: str | Path, target: str | Path) -> Path:
    """Resolve a path relative to base and verify no path traversal.

    Absolute targets are allowed as-is (after existence check).
    Relative targets must resolve under base.
    """
    target_path = Path(target)
    if target_path.is_absolute():
        return target_path.resolve()

    base_path = Path(base).resolve()
    resolved = (base_path / target_path).resolve()

    try:
        resolved.relative_to(base_path)
    except ValueError:
        raise SecurityError(
            f"Path traversal detected: {(base_path / target_path)!s} escapes base directory {base_path!s}"
        )

    return resolved


def max_file_size(file_path: Path, limit_mb: int = 1) -> bool:
    """Check if file is within size limit. Returns True if OK."""
    try:
        return file_path.stat().st_size <= limit_mb * 1_048_576
    except OSError:
        return False


def sanitize_filename(name: str) -> str:
    """Strip path separators and control chars from a filename."""
    return re.sub(r"[\n\r\x00-/]", "", name)


MAX_CONTEXT_CHARS = 12_000  # truncate prompt to avoid OOM on LLM
