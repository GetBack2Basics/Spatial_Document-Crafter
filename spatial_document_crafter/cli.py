"""CLI entry point — emits llm_calls_* JSON."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from spatial_document_crafter import context, serializer


def parse_args(argv: list[str] | None = None):
    parser = argparse.ArgumentParser(
        description="Spatial_Document-Crafter — GIS documentation JSON spec generator"
    )
    parser.add_argument(
        "project",
        nargs="?",
        default=".",
        help="Path to project directory (default: cwd)",
    )
    parser.add_argument(
        "--mode",
        choices=["content", "readme", "summary"],
        default="content",
    )
    parser.add_argument(
        "--output",
        default="",
        help="Path to write JSON (default: auto-generated llm_calls_<ts>_<project>.json)",
    )
    parser.add_argument(
        "--model",
        default="",
        help="Suggested model name to store in JSON",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    project_path = Path(args.project)

    ctx = context.gather_context(str(project_path))
    if "error" in ctx:
        print(f"Error: {ctx['error']}", file=sys.stderr)
        return 2

    out = args.output or serializer.default_output_path(ctx.get("project", "project"))

    spec = serializer.build_llm_call_spec(
        ctx,
        mode=args.mode,
        output_path=out,
        suggested_model=args.model,
    )

    if Path(out).exists():
        print(f"JSON written to {out}", file=sys.stderr)

    print(json.dumps(spec, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
