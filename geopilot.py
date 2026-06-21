"""GeoPilot — an AI assistant for GIS and geospatial projects.

Reads a project's files and uses a local LLM (Ollama) to generate
documentation, summaries, and content drafts. v1: Content mode.
"""

import os
from llm import ask_llm
from context import gather_context


def run_content_mode(project_context):
    """Generate shareable content from a project's context.

    Produces a summary, resume bullets, a README description, and a
    LinkedIn post draft by prompting the local LLM.
    """
    prompt = f"""You are GeoPilot, an AI assistant for GIS and geospatial projects.

Analyze this GIS project and generate:

1. A short project summary
2. Three resume bullet points
3. A polished GitHub README description
4. A LinkedIn post draft

Project information:
{project_context}
"""
    return ask_llm(prompt)


def save_output(text, filename="geopilot_project_summary.md"):
    """Write generated text to the outputs folder."""
    os.makedirs("outputs", exist_ok=True)
    output_path = os.path.join("outputs", filename)
    with open(output_path, "w") as file:
        file.write(text)
    return output_path


def main():
    print("GeoPilot — gathering project context...")
    project_context = gather_context()

    print("Generating content (this may take a moment)...\n")
    result = run_content_mode(project_context)

    print(result)

    saved_to = save_output(result)
    print(f"\nSaved output to {saved_to}")


if __name__ == "__main__":
    main()