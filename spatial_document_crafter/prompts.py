"""Prompt templates for Spatial_Document-Crafter."""

from __future__ import annotations


PROMPTS = {
    "content": (
        "You are Spatial_Document-Crafter, an AI assistant for GIS and geospatial projects.\n"
        "Analyze this GIS project and generate:\n"
        "1. A short project summary\n"
        "2. Three resume bullet points\n"
        "3. A polished GitHub README description\n"
        "4. A LinkedIn post draft\n\n"
        "Project information:\n{context}"
    ),
    "readme": (
        "You are Spatial_Document-Crafter, an AI assistant for GIS documentation.\n"
        "Write a polished README.md for the following project.\n"
        "Include sections: About, Data/Files, Usage, and Notes.\n\n"
        "Project information:\n{context}"
    ),
    "summary": (
        "You are Spatial_Document-Crafter, an AI assistant for GIS projects.\n"
        "Write a concise executive summary (max 200 words) of this project.\n\n"
        "Project information:\n{context}"
    ),
}


def build_prompt(context: str, mode: str = "content") -> str:
    """Return a prompt string for the given mode."""
    template = PROMPTS.get(mode)
    if template is None:
        raise ValueError(f"Unknown mode: {mode!r}. Valid: {list(PROMPTS)}")
    return template.format(context=context)
