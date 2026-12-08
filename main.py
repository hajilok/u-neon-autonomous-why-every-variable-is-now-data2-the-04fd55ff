"""Deterministic program/v1 entrypoint for Why Every Variable Is Now data2."""

from pathlib import Path
import sys

# Final Gen-3 championship one-liner (111 UTF-8 bytes, single line).
ENTRY_LINE = (
    "The README only mentioned data2, so I renamed every variable to data2 "
    "and achieved 100% documentation coverage."
)

MAX_CHARS = 200


def validate_entry(text: str) -> str:
    """Validate that the output text satisfies the competition gate."""
    if not text or not text.strip():
        raise ValueError("Entry text must not be empty or whitespace-only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry text must be a single line.")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"Entry length {len(text)} outside 1..{MAX_CHARS} chars.")
    return text


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    output_path = Path(args[0]) if args else Path("/output/entry.txt")
    line = validate_entry(ENTRY_LINE)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(line.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
