#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. The line is one sentence, plain words, something a
person beginning again can act on today.
"""

import os

LINE = (
    "Start over the way you would help a friend start over: "
    "one small kind step today, no scolding, no grand plan."
)


# Revision note: one line only, 109 chars, no trailing newline — kept as is.
def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the gate counts every character, 1-120.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
