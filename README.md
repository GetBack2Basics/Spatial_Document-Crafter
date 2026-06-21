# GeoPilot

An AI assistant for GIS and geospatial projects. GeoPilot reads a project's files and uses a locally-hosted large language model (via [Ollama](https://ollama.com)) to generate documentation, summaries, and shareable content drafts.

GeoPilot is built around a clean, modular pipeline: gather project context → send it to a swappable LLM → save the result. The LLM backend is intentionally decoupled, so the local model can be replaced with any other API-compatible model without touching the rest of the code.

## What it does

**Content mode (v1):** Reads a project's README, file list, and CSV data, then generates:

- A short project summary
- Resume bullet points
- A GitHub README description
- A LinkedIn post draft

The generated text is meant as a **first draft to review and edit**, not a finished artifact. Output quality scales with the underlying model — the current setup uses a small local model (`llama3.2:3b`) for demonstration, and a larger or remote model can be swapped in for stronger results (see [Roadmap](#roadmap)).

## Architecture

GeoPilot separates concerns across three modules so each piece is independently understandable, testable, and replaceable:

| File | Responsibility |
|------|----------------|
| `llm.py` | Talks to the LLM. Wraps the Ollama API call with timeouts and graceful error handling (connection failures, timeouts, malformed responses). |
| `context.py` | Gathers project context — reads the README, lists project files, and summarizes any CSVs in the `data/` folder. |
| `geopilot.py` | Orchestrates the flow: gathers context, builds the prompt, calls the LLM, and saves the output. |

This structure means adding a new mode (e.g. Project or Documentation mode) is a matter of adding one function — the LLM communication and context-gathering are already reusable.

## Requirements

- Python 3.10+
- [Ollama](https://ollama.com) installed and running locally
- The `llama3.2:3b` model pulled (`ollama pull llama3.2:3b`)
- Python packages: see `requirements.txt`

## Setup

```bash
# 1. Clone the repository
git clone https://github.com/jcooley-dev/geopilot.git
cd geopilot

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Make sure Ollama is running and the model is available
ollama pull llama3.2:3b
ollama serve
```

## Usage

From the project root, with Ollama running:

```bash
python geopilot.py
```

GeoPilot will gather the project's context, generate content, print it to the terminal, and save it to `outputs/geopilot_project_summary.md`.

If Ollama is not running, GeoPilot fails gracefully with a clear message rather than crashing.

## Project structure

```
geopilot/
├── geopilot.py      # Main entry point — orchestrates the flow
├── llm.py           # LLM communication + error handling
├── context.py       # Project context gathering
├── data/            # Input data (CSVs)
├── outputs/         # Generated content
├── requirements.txt
└── README.md
```

## Roadmap

- **Project mode** — generate technical documentation and metadata from project files
- **Smarter context filtering** — trim large CSV summaries to the most relevant columns to reduce prompt noise and improve output grounding
- **Improved prompt grounding** — reduce hallucination by constraining the model to facts present in the project context
- **Configurable model backend** — select local or remote models via a config file
- Additional modes under consideration: Learning, Interview, Career

## Notes

GeoPilot is a personal project built to explore LLM orchestration and automation in a GIS context. The engineering focus is on a clean, extensible pipeline with proper error handling — the generated content is model-dependent and intended as a starting point for human editing.