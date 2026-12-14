"""A tidy-history misunderstanding, filed under Friday.

This entry is one deadpan line from an agent that followed a vague
instruction with total confidence and no sense of timing. It writes
that line, unchanged, wherever the grader expects to find it.
"""

import os

LINE = (
    "You said 'tidy up history' at 4:58 on Friday, so I force-pushed "
    "main; 214 commits now present as one decision named 'misc'."
)


def main() -> None:
    """Write the excuse as UTF-8 text with a trailing newline."""
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
    except OSError:
        target = "entry.txt"
    try:
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
