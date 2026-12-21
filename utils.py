import os


def format_sources(sources: list) -> str:
    """Format source citations for display."""
    if not sources:
        return ""
    lines = ["**Sources:**"]
    for s in sources:
        lines.append(f"- {os.path.basename(s['source'])}")
    return "\n".join(lines)