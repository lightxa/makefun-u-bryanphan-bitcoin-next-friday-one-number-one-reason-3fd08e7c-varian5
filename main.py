"""Bitcoin Next Friday: One Number, One Reason (variant 5).

One exact USD price for Friday 18 December 2026 and the single dated
macro mechanism behind it: a Bank of Japan hike that morning unwinds
yen carry trades, and leveraged longs are cut into a thin Friday close.
Deterministic, standard library only, no network access.
"""

from pathlib import Path

ENTRY = (
    "Bitcoin $86,740 on Friday 18 December: the Bank of Japan hikes "
    "that morning, yen carry trades unwind, and leveraged longs are "
    "cut into a thin Friday close."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def validate(line: str) -> str:
    """Enforce the published gate before anything is written."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1 to {MAX_CHARS} characters")
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one non-empty line")
    if line.count("$") != 1:
        raise ValueError("entry must carry exactly one USD number")
    if "Friday 18 December" not in line:
        raise ValueError("entry must date the call to next Friday")
    return line


def main() -> None:
    line = validate(ENTRY)
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"length: {len(line)} characters")


if __name__ == "__main__":
    main()
