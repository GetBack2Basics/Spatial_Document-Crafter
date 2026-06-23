# Spatial_Document-Crafter
GIS-aware documentation generator for Hermes and other agents.
Reads a project's files and emits a `llm_calls_*.json` spec that the agent's LLM layer executes.

## Source
Adapted from [GeoPilot](https://github.com/jcooley-dev/GeoPilot) by [jcooley-dev](https://github.com/jcooley-dev).

Repo: https://github.com/GetBack2Basics/Spatial_Document-Crafter

## Usage
```bash
python spatial_doc.py . --mode content --output llm_calls.json
python spatial_doc.py /path/to/project --mode readme --output README.draft.json
python spatial_doc.py /path/to/project --mode summary --output summary.json
```

## Modes
- `content` — summary, resume bullets, README description, LinkedIn draft
- `readme` — polished README.md draft
- `summary` — concise executive summary

## Output JSON
```json
{
  "project": "my-project",
  "project_path": "/abs/path",
  "generated_at": "2026-06-23T20:30:00Z",
  "readme": "...",
  "files": ["a.gpkg", "script.py"],
  "csv_summaries": ["..."],
  "llm_calls": [
    {
      "id": "call_1",
      "mode": "readme",
      "prompt": "You are Spatial_Document-Crafter...",
      "suggested_provider": "ollama",
      "suggested_model": "llama3.2:3b",
      "notes": ""
    }
  ]
}
```

## Hermes Integration

### Install for a profile
```bash
# GIS profile skill
cp Spatial_Document-Crafter/SKILL.md ~/.hermes/profiles/<profile>/skills/gis/geospatial-documentation.md

# Or all existing profiles at once
for p in ~/.hermes/profiles/*/; do
  mkdir -p "$p/skills/gis"
  cp Spatial_Document-Crafter/SKILL.md "$p/skills/gis/geospatial-documentation.md"
done

# Or all profiles (global)
cp Spatial_Document-Crafter/SKILL.md ~/.hermes/skills/gis/geospatial-documentation.md
```

### Install directly from GitHub (no clone needed)
```bash
# Single profile
mkdir -p ~/.hermes/profiles/<profile>/skills/gis
curl -fsSL https://raw.githubusercontent.com/GetBack2Basics/Spatial_Document-Crafter/main/SKILL.md \
  -o ~/.hermes/profiles/<profile>/skills/gis/geospatial-documentation.md

# All profiles
for p in ~/.hermes/profiles/*/; do
  mkdir -p "$p/skills/gis"
  curl -fsSL https://raw.githubusercontent.com/GetBack2Basics/Spatial_Document-Crafter/main/SKILL.md \
    -o "$p/skills/gis/geospatial-documentation.md"
done
```

### Use in a Hermes session
1. Reload skills
```
/reload-skills
```
2. Load skill
```
/skills load geospatial-documentation
```
3. Generate docs
```
Use geospatial-documentation to generate a README draft for this project.
```

Hermes runs the script, writes `llm_calls_<ts>_<project>.json`, then executes the LLM prompt inside that JSON to produce the final markdown document.

## Usage (CLI)
```bash
python spatial_doc.py /path/to/project --mode readme
python spatial_doc.py /path/to/project --mode summary --output summary.json
```

## Security
- Path traversal blocked
- README capped at 50k chars
- CSV capped at 20 files / 500 rows / 50 cols
- Skip list: .git, .venv, node_modules, etc.
- Context truncated to ~12k chars in JSON

## License
MIT
