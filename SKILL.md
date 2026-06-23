---
name: spatial-document-crafter
description: "AI-assisted GIS documentation generator. Reads project files and emits a llm_calls_* JSON spec that Hermes executes using its own LLM endpoint. Modes: content, readme, summary. Usage: python <path>/spatial_doc.py <project_dir> --mode <mode> --output llm_calls.json"
version: 2.0.0
author: jcooley-dev (adapted for Hermes)
---

# Spatial_Document-Crafter

Generate documentation from a project's README, file tree, and CSV summaries.
Instead of calling an LLM directly, this tool produces a `llm_calls_*` JSON file.
Hermes (or any agent) reads that JSON and executes the LLM call using its own configured model/endpoint.

## Setup
```bash
pip install requests pandas
```

## Commands
```bash
# Full content pack
python /abs/path/spatial_doc.py /abs/path/to/project --mode content --output llm_calls.json

# README draft
python /abs/path/spatial_doc.py /abs/path/to/project --mode readme --output README.draft.json

# Executive summary
python /abs/path/spatial_doc.py /abs/path/to/project --mode summary --output summary.json
```

## JSON Contract
Fields:
- `project`: basename of target project
- `project_path`: absolute project path
- `generated_at`: ISO timestamp
- `readme`: README text (capped at 50k chars)
- `files`: list of file/dir names (skip .git, .venv, etc., cap 200)
- `csv_summaries`: per-CSV metadata (cap 20 files, 500 rows, 50 cols)
- `llm_calls[0]`: the prompt + suggested provider/model

## Execution Pattern (Hermes)
1. Read `llm_calls.json`
2. Use Hermes LLM tool with `llm_calls[0].prompt`
3. Save result as markdown into the project's doc/ or outputs/

## Security
- Path traversal blocked
- Context truncated to ~12k chars (in JSON dump)
- No arbitrary shell execution
