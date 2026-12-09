#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

A program that writes one line, at most 199 characters, to
/output/entry.txt: the review the entrant's cat would write about its
human's life choices, in the cat's own voice.

The line is fixed text, written by the author of this program. It is
deliberate, not generated at run time: the entry is the writing, and
the program's job is to deliver it exactly, every run.
"""

import os

# The review, in the cat's own voice. Specific, economical, and judged
# the way a cat would judge: the warm laptop counts for more than the
# promotion, and the free sunbeam the human never sat in counts most.
LINE = (
    "You traded your twenties for a laptop I sleep on, your sleep for a "
    "promotion, your weekends for rent. Two stars \u2014 the sunbeam was "
    "free and you still missed it."
)


def validate_line(line: str) -> str:
    """Return the entry line, checked against the gate's own rules.

    The sealed scorer accepts UTF-8 text of 1 to 199 characters, not
    only white space; anything else scores Valid 0 and never reaches
    the judge, so the program refuses to write a line that would fail.
    """
    checked = line.strip()
    if not checked:
        raise SystemExit("entry line is empty")
    if len(checked) > 199:
        raise SystemExit(f"entry line is {len(checked)} chars, over the 199 limit")
    return checked


def write_entry(line: str) -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main() -> None:
    write_entry(validate_line(LINE))


if __name__ == "__main__":
    main()
