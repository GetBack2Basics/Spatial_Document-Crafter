"""Context gathering for Spatial_Document-Crafter."""

from __future__ import annotations

from pathlib import Path
from typing import Optional

from spatial_document_crafter import security

MAX_CSV_FILES = 20
MAX_CSV_ROWS = 500
MAX_CSV_COLS = 50
SKIP_DIRS = {
    ".git",
    "__pycache__",
    "node_modules",
    ".venv",
    "venv",
    ".tox",
    ".mypy_cache",
    ".pytest_cache",
}


def read_readme(project_path: Path) -> str:
    """Read README.md safely."""
    readme = project_path / "README.md"
    if not readme.exists():
        return "(No README.md found)"
    try:
        return readme.read_text(encoding="utf-8", errors="replace")[:50_000]
    except Exception as exc:
        return f"(Error reading README: {exc})"


def summarize_csvs(project_path: Path) -> str:
    """Summarize CSV files under data/ with strict limits."""
    data_folder = project_path / "data"
    if not data_folder.is_dir():
        return "(No data folder found.)"

    summaries = []
    for entry in sorted(data_folder.iterdir()):
        if len(summaries) >= MAX_CSV_FILES:
            summaries.append(f"... (limit reached: {MAX_CSV_FILES} files)")
            break
        if not entry.is_file() or entry.suffix.lower() != ".csv":
            continue
        try:
            import pandas as pd  # type: ignore[import-not-found]

            df = pd.read_csv(entry, nrows=MAX_CSV_ROWS)
            if len(df.columns) > MAX_CSV_COLS:
                df = df.iloc[:, :MAX_CSV_COLS]
            summary = (
                f"CSV File: {entry.name}\n"
                f"Rows: {len(df)}\n"
                f"Columns: {list(df.columns)}\n"
                f"Preview:\n{df.head().to_string()}\n"
            )
            summaries.append(summary)
        except Exception as exc:
            summaries.append(f"CSV File: {entry.name} - could not read ({exc})")

    if not summaries:
        return "(No CSV files found in data/.)"
    return "\n".join(summaries)


def list_project_files(project_path: Path) -> list[str]:
    """Return a sanitized file list, skipping noise."""
    files = []
    for entry in sorted(project_path.iterdir()):
        if entry.name in SKIP_DIRS or entry.name.startswith("."):
            continue
        if entry.is_file():
            files.append(entry.name)
        elif entry.is_dir():
            files.append(entry.name + "/")
    return files[:200]


def gather_context(project_path: str = ".") -> dict:
    """Collect project metadata into a structured dict."""
    base = security.resolve_safe_path(".", project_path)
    if not base.is_dir():
        return {"error": f"Project path {base!s} is not a directory."}

    return {
        "project": base.name,
        "project_path": str(base),
        "readme": read_readme(base),
        "files": list_project_files(base),
        "csv_summaries": summarize_csvs(base),
    }
