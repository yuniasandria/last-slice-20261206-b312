#!/usr/bin/env python3
"""Last Slice, One Line — entry program (v2).

Writes exactly one line, in the voice of the last slice of pizza left
in the box that nobody took, to /output/entry.txt (1-140 chars, UTF-8).
Deterministic: the same line every run. Pure stdlib, no network.
"""

import os

LINE = (
    "They saved me for Dad, Dad's asleep, and the cheese has now "
    "legally outlived the party \u2014 I am the inheritance."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
