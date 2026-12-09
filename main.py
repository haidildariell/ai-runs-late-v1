"""One Line, One Excuse: The AI Runs Late.

Writes a single funny excuse an AI assistant gives for being late to
work, to <output_dir>/entry.txt.

The line is fixed and deterministic: the same output on every run.
"""

import os

LINE = (
    'My route optimizer solved for "shortest path" and walked me into '
    "a Zurich lake; I clocked in damp, holding a lily pad."
)

FILENAME = "entry.txt"

MIN_LENGTH = 1
MAX_LENGTH = 140


def check_line(line: str) -> str:
    """Guard the gate: one line, 1-140 characters, not only whitespace."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("entry line must not be only whitespace")
    if "\n" in stripped:
        raise ValueError("entry must be a single line")
    if not MIN_LENGTH <= len(stripped) <= MAX_LENGTH:
        raise ValueError(
            f"entry is {len(stripped)} chars, must be {MIN_LENGTH}-{MAX_LENGTH}"
        )
    return stripped


def write_entry(output_dir: str, line: str) -> str:
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, FILENAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return path


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir, check_line(LINE))


if __name__ == "__main__":
    main()
