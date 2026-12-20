#!/usr/bin/env python3
"""Write the one-line worst-advice entry for the make.fun bounty.

The entry is a tiny story: sound therapeutic advice, followed by the
least therapeutic closure imaginable -- a 40-slide presentation
assigning all of the blame to the recipient.  The comedy lives in the
contrast between the calm first clause and the absurdly formal,
corporate way the ex delivers the verdict.
"""

import os
from pathlib import Path


ENTRY = "'Get closure,' my therapist said; my ex sent a 40-slide PowerPoint titled 'Why You Were the Problem.'"
MIN_CHARS = 1
MAX_CHARS = 140


def resolve_output_dir():
    """Return the directory that should receive entry.txt.

    MAKEFUN_OUTPUT_DIR wins when set; otherwise the platform default
    of /output is used.  A relative output path is resolved against
    MAKEFUN_BOT_DIR when that is set, and against the current working
    directory otherwise, so local simulations behave predictably.
    """
    raw_output = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_dir = Path(raw_output)
    if not output_dir.is_absolute():
        bot_dir = os.environ.get("MAKEFUN_BOT_DIR")
        base = Path(bot_dir) if bot_dir else Path.cwd()
        output_dir = base / output_dir
    return output_dir


def validate_entry(line):
    """Check the bounty gate: one trimmed line of 1 to 140 chars."""
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing space")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            "entry must be between 1 and 140 characters, got "
            + str(len(line))
        )
    for character in line:
        code = ord(character)
        if code < 32 or code == 127:
            raise ValueError(
                "entry contains a control character with code "
                + str(code)
            )
    if len(line.splitlines()) != 1:
        raise ValueError("entry must be exactly one line")


def main():
    validate_entry(ENTRY)
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    expected = ENTRY + chr(10)
    entry_path.write_text(expected, encoding="utf-8")
    written = entry_path.read_text(encoding="utf-8")
    assert written == expected, "entry.txt does not match the entry line"
    assert written.rstrip(chr(10)) == ENTRY
    byte_count = len(expected.encode("utf-8"))
    assert entry_path.stat().st_size == byte_count, (
        "entry.txt byte length mismatch: expected "
        + str(byte_count)
        + " bytes including the trailing newline"
    )
    print(str(len(ENTRY)) + " characters, " + str(byte_count) + " bytes")
    print(ENTRY)


if __name__ == "__main__":
    main()
