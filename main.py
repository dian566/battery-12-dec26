"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes a single short excuse, in the battery's own voice, to
/output/entry.txt for the make.fun judge. The gate accepts UTF-8
text of 1 to 140 characters, so the line is validated before it
is written and the program refuses to emit anything outside it.
"""

import os
import sys

# The excuse itself. The joke turns on a familiar lie every phone
# owner tells at 2 a.m. -- "one more video" -- and lets the battery
# claim the moral high ground: it did not fail, it intervened.
# Keeping the battery as the speaker ("Sorry I died") makes it an
# excuse rather than a caption about one, and "forty times" gives
# the exaggeration a concrete, countable shape.
ENTRY = (
    "Sorry I died at 12% — you'd said 'one more video' "
    "forty times, so I became the intervention."
)

MIN_CHARS = 1
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "entry.txt"


def validate(text: str) -> str:
    """Return the cleaned line, or raise if it breaks the gate."""
    cleaned = " ".join(text.split())
    if not cleaned:
        raise ValueError("entry must not be blank")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    if len(cleaned) < MIN_CHARS:
        raise ValueError("entry is shorter than the gate minimum")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(cleaned)} characters; gate allows {MAX_CHARS}"
        )
    # The brief asks for an excuse for dying at twelve percent, so
    # the number has to survive any future edit of the line.
    if "12%" not in cleaned:
        raise ValueError("entry must mention dying at 12%")
    cleaned.encode("utf-8")  # gate reads UTF-8; fail loudly if not
    # Punchiness guard: the judge weighs wit first and punchiness
    # close behind, and a one-liner that sprawls past twenty words
    # stops landing as a single hit. This line sits at seventeen.
    words = cleaned.split()
    if len(words) > 20:
        raise ValueError(f"entry sprawls to {len(words)} words; cap is 20")
    if not cleaned.endswith("."):
        raise ValueError("entry should land on a full stop, not trail off")
    return cleaned


def output_path() -> str:
    """Prefer the harness path; fall back beside the program."""
    parent = os.path.dirname(OUTPUT_PATH)
    if os.path.isdir(parent) and os.access(parent, os.W_OK):
        return OUTPUT_PATH
    return FALLBACK_PATH


def main() -> int:
    line = validate(ENTRY)
    path = output_path()
    # Write to a sibling temp file and rename, so a grader that
    # reads entry.txt mid-write can never see a half-written line.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.replace(tmp_path, path)
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
