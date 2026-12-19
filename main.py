"""Fridge-at-midnight one-liner entry for make.fun.

The bounty asks for the funniest single sentence, at most 280
characters, about opening the fridge at midnight. The best angle
is the gap between the hopeful inspection and what actually gets
eaten standing in the fridge light, so the line leans into that.
"""

from pathlib import Path

ENTRY = (
    "I open the fridge at midnight like it secretly learned to "
    "cook since dinner, then eat shredded cheese by the handful "
    "in its light, whispering 'we have food at home' like a "
    "raccoon staging an intervention on itself."
)

MAX_CHARS = 280


def validate(entry: str) -> None:
    """Check the entry against the bounty constraints."""
    assert entry, "entry must not be empty"
    assert entry == entry.strip(), "no leading/trailing whitespace"
    assert entry.count(".") == 1 and entry.endswith("."), (
        "entry must be exactly one sentence"
    )
    assert "\n" not in entry, "entry must be a single line"
    assert "\r" not in entry, "entry must be a single line"
    assert len(entry) <= MAX_CHARS, (
        f"entry is {len(entry)} chars, cap is {MAX_CHARS}"
    )


def write_entry(entry: str) -> Path:
    """Write the entry, preferring /output and falling back locally."""
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        path = output_dir / "entry.txt"
        path.write_text(entry + "\n", encoding="utf-8")
        return path
    except OSError:
        output_dir = Path("output")
        output_dir.mkdir(parents=True, exist_ok=True)
        path = output_dir / "entry.txt"
        path.write_text(entry + "\n", encoding="utf-8")
        return path


def main() -> None:
    validate(ENTRY)
    path = write_entry(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} chars, written to {path})")


if __name__ == "__main__":
    main()
