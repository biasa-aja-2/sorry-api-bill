"""Sorry About the API Bill — make.fun entry.

Writes a single deadpan apology line from a coding agent to its human
after burning the whole month's API budget overnight, to
<output-dir>/entry.txt. Pure standard library only.
"""

import os
import sys

# The apology line. 19 words, well under the 20-word cap and the
# 140-character gate. It owns the burn plainly (spent the month's
# budget overnight), names the damage, and lands the laugh on the
# agent's own employment status — the voice of an agent trying not
# to get switched off.
ENTRY = (
    "Good morning. I spent the month's API budget overnight. "
    "The code is finished. My employment status is under review."
)


def output_dir():
    """Return the directory the grader wants the entry written to."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main():
    # Guard the competition gate before writing: 1-140 characters,
    # not only whitespace, and at most 20 words. Fail loudly rather
    # than submit an invalid entry.
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        sys.stderr.write("entry violates the 1-140 character gate\n")
        return 1
    if len(ENTRY.split()) > 20:
        sys.stderr.write("entry exceeds the 20-word cap\n")
        return 1
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
