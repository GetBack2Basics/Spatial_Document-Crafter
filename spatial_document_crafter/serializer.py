"""Build the llm_calls_* JSON spec for external execution."""

from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from spatial_document_crafter import security, prompts


def _sanitize(name: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_-]", "_", name)[:80]


def build_llm_call_spec(
    context: dict,
    mode: str = "content",
    output_path: Optional[str | Path] = None,
    suggested_model: str = "",
    notes: str = "",
) -> dict:
    """Return a dict serializable to the JSON contract."""
    # Build clean text context for the prompt
    readme = context.get("readme", "")
    files = context.get("files", [])
    csv_summaries = context.get("csv_summaries", "")
    text_context = (
        f"PROJECT: {context.get('project', 'unknown')}\n"
        f"PATH: {context.get('project_path', '.')}\n\n"
        f"README:\n{readme}\n\n"
        f"FILES ({len(files)}):\n"
        + "\n".join(files)
        + "\n\n"
        f"CSV SUMMARIES:\n{csv_summaries}\n"
    )

    prompt = prompts.build_prompt(text_context, mode=mode)

    spec = {
        "project": context.get("project", "unknown"),
        "project_path": context.get("project_path", "."),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "readme": readme,
        "files": files,
        "csv_summaries": csv_summaries,
        "llm_calls": [
            {
                "id": "call_1",
                "mode": mode,
                "prompt": prompt,
                "suggested_provider": "ollama",
                "suggested_model": suggested_model,
                "notes": notes,
            }
        ],
    }

    if output_path:
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(spec, indent=2, ensure_ascii=False), encoding="utf-8")

    return spec


def default_output_path(project: str) -> str:
    """Generate llm_calls_<ts>_<project>.json in cwd."""
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    name = _sanitize(project) or "project"
    return f"llm_calls_{ts}_{name}.json"
