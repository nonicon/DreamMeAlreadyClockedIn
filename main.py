#!/usr/bin/env python3
"""Dream Me Already Clocked In.

Writes one short excuse text to the output directory: the message a
person fires off to their boss after waking up two hours late.
Standard library only, so it runs anywhere Python 3 does.
"""

import os
import shutil
from pathlib import Path

# The excuse runs 24 words, well under the 180-character gate. Dream-me has
# already commuted, cleared the inbox, and eaten lunch; real me has
# only just surfaced, still wearing yesterday's shirt.
MESSAGE = (
    "Sorry, I overslept two hours because dream-me already commuted, "
    "answered your emails, and ate lunch. Real me woke up in "
    "yesterday's shirt. Leaving now."
)


def main() -> None:
    """Write the excuse to entry.txt inside the output directory."""
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    # Clean only the contents, never the directory itself: the grader
    # mounts the output directory, so removing it would fail.
    for child in out.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()
    (out / "entry.txt").write_text(MESSAGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
