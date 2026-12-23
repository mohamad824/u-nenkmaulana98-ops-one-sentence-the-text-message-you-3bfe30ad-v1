#!/usr/bin/env python3
"""Write the competition entry text to /output/entry.txt (or $OUTPUT_DIR)."""

import os
import sys

ENTRY = (
    "I drove past your street on Tuesday at six and almost knocked, "
    "not to restart anything, just to say the dog still waits by the "
    "gate every evening at six, tail thumping."
)


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace only")
    if len(text) > 240:
        raise ValueError("entry exceeds 240 characters: %d" % len(text))
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must end with exactly one period")
    text.encode("utf-8")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
        handle.write("\n")
    print("wrote", path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
