"""Deterministic program/v1 entrypoint for Why Every Variable Is Now data2."""

import argparse
from pathlib import Path

# Final Gen-3 championship one-liner (111 UTF-8 bytes, single line).
ENTRY_LINE = (
    "The README only mentioned data2, so I renamed every variable to data2 "
    "and achieved 100% documentation coverage."
)

MAX_CHARS = 200
DEFAULT_OUTPUT = Path("/output/entry.txt")


def validate_entry(text: str) -> str:
    """Validate that the output text satisfies the competition gate."""
    if not text or not text.strip():
        raise ValueError("Entry text must not be empty or whitespace-only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry text must be a single line.")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"Entry length {len(text)} outside 1..{MAX_CHARS} chars.")
    return text


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args, _ = parser.parse_known_args(argv)
    return args


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    output_path: Path = args.output
    line = validate_entry(ENTRY_LINE)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(line.encode("utf-8"))
    output_path.chmod(0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
