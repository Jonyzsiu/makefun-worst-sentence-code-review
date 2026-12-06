"""The Worst Sentence in a Code Review — one line, said as the line itself.

The line is built in two beats so the confession lands in order: first the
reviewer admits the diff was too long to read (the approval was blind),
then the punch — the variable name that proves it. Written to
/output/entry.txt for the judge.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")
MAX_LENGTH = 280


def validate_line(line: str) -> str:
    """Gate guard: the sealed scorer only accepts 1-280 chars of real text."""
    if not line.strip():
        raise SystemExit("line is blank")
    if len(line) > MAX_LENGTH:
        raise SystemExit(f"line is {len(line)} chars, must be 1-{MAX_LENGTH}")
    return line


# Beat 1: the confession — the reviewer approved a diff they never read.
SETUP = "I approved it because the diff was too long to read"
# Beat 2: the proof — the variable name that shows exactly how unread it was.
PUNCH = "and now I see why you called the variable `temp_final_v2`"


def build_line() -> str:
    return f"{SETUP}, {PUNCH}."


def main() -> None:
    line = validate_line(build_line())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
