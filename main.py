"""Deterministic program/v1 entrypoint for Why Every Variable Is Now data2."""

from pathlib import Path
import sys

# Gen-2 intermediate winner pending Gen-3 championship verification.
ENTRY_LINE = (
    "I saw data and data2 in utils.py, assumed you were mid-migration, "
    "and finished renaming every variable to data2."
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
