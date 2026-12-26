"""One excuse, spoken by a battery dying at twelve percent.

This make.fun program emits exactly one line to the entry file
the judge reads. The gate takes UTF-8 text between one and one
hundred forty characters, so the line is measured before it is
allowed anywhere near the output path.
"""

import os
import sys

# Neglect is the engine of the joke. A full battery is furniture:
# nobody thanks it, nobody even glances at it. Drop to twelve
# percent and the same owner will cross a whole city hunting a
# charger. Quitting at the exact moment of maximum importance is
# the battery's revenge, and the charger dash gives the judge a
# picture instead of an abstraction.
LINE = (
    "I died at 12% while I still mattered: at 100% you never "
    "look at me, but at 12% you'd cross a city for a charger."
)

SHORTEST = 1
LONGEST = 140
JUDGE_PATH = "/output/entry.txt"
LOCAL_PATH = "entry.txt"


def check(text):
    """Collapse whitespace and enforce every gate condition."""
    squeezed = " ".join(text.split())
    if squeezed == "":
        raise ValueError("blank lines cannot enter")
    if len(squeezed) < SHORTEST:
        raise ValueError("below the minimum length")
    if len(squeezed) > LONGEST:
        raise ValueError(
            "length %d exceeds the %d character gate"
            % (len(squeezed), LONGEST)
        )
    squeezed.encode("utf-8")
    # Two numbers carry the whole turn of the joke. Twelve is the
    # death the brief demands; one hundred is the neglect that
    # makes the death feel like revenge rather than failure.
    if "12%" not in squeezed:
        raise ValueError("the dying percentage went missing")
    if "100%" not in squeezed:
        raise ValueError("the full-charge contrast went missing")
    # Wit first, punchiness second: past twenty-five words a
    # one-liner stops landing as one hit. This line uses
    # twenty-four, and it closes on a full stop.
    if len(squeezed.split()) > 25:
        raise ValueError("too many words for one hit")
    if squeezed[-1] != ".":
        raise ValueError("end on a full stop")
    return squeezed


def destination():
    """Use the harness directory when it is writable."""
    folder = os.path.dirname(JUDGE_PATH)
    if os.path.isdir(folder) and os.access(folder, os.W_OK):
        return JUDGE_PATH
    return LOCAL_PATH


def main():
    chosen = check(LINE)
    target = destination()
    # Stage beside the target, then rename over it, so nobody
    # grading mid-write can catch a half-finished excuse.
    staging = target + ".staging"
    with open(staging, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(chosen + "\n")
    os.replace(staging, target)
    print("entry written: %d chars -> %s" % (len(chosen), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
