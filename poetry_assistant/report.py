"""Formatting helpers for Poetry Assistant analysis reports."""
from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any, List

from .analyzer import AnalysisResult


def format_report(result: AnalysisResult) -> str:
    """Create a human-readable report from an :class:`AnalysisResult`."""
    lines: List[str] = []
    lines.append("Poetry Analysis Report")
    lines.append("(Generated thoughtfully by an AI bot that knows it's a bot.)")
    lines.append("")

    lines.append("Key Observations:")
    lines.extend(_format_section("Patterns", result.patterns))
    lines.extend(_format_section("Tone", result.tone))
    lines.extend(_format_section("Originality", result.originality))
    lines.extend(_format_section("Structure", result.structure))
    lines.extend(_format_section("Imagery", result.imagery))
    lines.extend(_format_section("Significance", result.significance))
    lines.append("")

    lines.append("Praise:")
    for bullet in result.praise:
        lines.append(f"  • {bullet}")
    lines.append("")

    lines.append("Suggestions for Strengthening the Poem:")
    for bullet in result.suggestions:
        lines.append(f"  • {bullet}")

    return "\n".join(lines)


def _format_section(title: str, payload: Mapping[str, Any]) -> List[str]:
    lines = [f"  {title}:"]
    for key, value in payload.items():
        lines.extend(_format_value(f"    - {key}", value))
    return lines


def _format_value(prefix: str, value: Any) -> List[str]:
    if isinstance(value, Mapping):
        lines = [f"{prefix}:"]
        for sub_key, sub_value in value.items():
            lines.extend(_format_value(f"        • {sub_key}", sub_value))
        return lines
    if isinstance(value, str):
        return [f"{prefix}: {value}"]
    if isinstance(value, Sequence) and not isinstance(value, (str, bytes)):
        if not value:
            return [f"{prefix}: (none)"]
        joined = ", ".join(str(item) for item in value)
        return [f"{prefix}: {joined}"]
    return [f"{prefix}: {value}"]
