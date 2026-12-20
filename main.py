"""Entry program for the funniest one-line alarm clock review bounty.

Writes one review line to entry.txt in the output directory.
The joke: after nine snoozes, the clock still believes the reviewer's
"five more minutes" -- the clock, not the human, is the optimist.
"""

import os
from pathlib import Path

REVIEW_LINE = (
    "Five stars: it shrieks at 6:30, I mash snooze nine times, and it "
    "still believes 'five more minutes' — the optimist in this relationship."
)

ENCODING = "utf-8"


def output_path():
    """Resolve where entry.txt belongs for this run."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def render_line():
    """Return the review line exactly as the judge will read it."""
    return REVIEW_LINE.strip()


def write_entry():
    """Emit the review line as UTF-8 text with a trailing newline."""
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render_line() + "\n", encoding=ENCODING)


if __name__ == "__main__":
    write_entry()
