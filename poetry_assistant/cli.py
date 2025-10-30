"""Command line interface for the Poetry Assistant."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .analyzer import PoetryAnalyzer
from .report import format_report


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Analyze a poem for patterns, tone, originality, structure, imagery, and significance."
        )
    )
    parser.add_argument(
        "poem",
        nargs="?",
        help="Path to a text file containing the poem. If omitted, the poem is read from stdin.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.poem:
        poem_path = Path(args.poem)
        poem = poem_path.read_text(encoding="utf-8")
    else:
        if sys.stdin.isatty():
            print("Enter the poem text. Finish with Ctrl-D (Unix) or Ctrl-Z (Windows).")
        poem = sys.stdin.read()

    analyzer = PoetryAnalyzer()
    result = analyzer.analyze(poem)
    print(format_report(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
