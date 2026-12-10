"""Session Has Expired entry: one line that rewrites the login notice.

The notice promises security; the sting is what it secured for someone
else. Two checkout seats, held just long enough to lose. Punch last.
"""

import os
from pathlib import Path

LINE = (
    "Your session expired at checkout. The two seats are safe, though: "
    "someone else is sitting in them now."
)


def entry_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    target = entry_path()
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE, encoding="utf-8")
        target.chmod(0o644)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
