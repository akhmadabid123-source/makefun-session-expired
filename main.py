"""v2 revision: keep the checkout seats, sharpen the ownership.

Fresh pairwise pass: the 47-fields, warning-loop, and bank lines lean on
form/security/unsaved-work/minutes angles the field has saturated, and the
OTP line explains its joke without a loss. The queue line stings, but its
"saved your place" twist sits in the crowded "we kept X" family and a queue
can be rejoined. Seats cannot: someone else is already sitting in them.

So v2 tightens v1 instead of swapping angles. "though" goes (it telegraphs
the turn), "you picked" comes in (the seats were chosen, not generic), and
the reveal still lands on the final word: now.
"""

import os
from pathlib import Path

# Three beats: the notice, the false reassurance, the reveal.
NOTICE = "Your session expired at checkout."
REASSURANCE = "The two seats you picked are safe:"
REVEAL = "someone else is sitting in them now."

LINE = f"{NOTICE} {REASSURANCE} {REVEAL}"


def resolve_output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def emit(line: str, directory: Path) -> None:
    try:
        directory.mkdir(parents=True, exist_ok=True)
        entry = directory / "entry.txt"
        entry.write_text(line, encoding="utf-8")
        entry.chmod(0o644)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    emit(LINE, resolve_output_dir())
