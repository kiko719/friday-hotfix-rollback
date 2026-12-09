"""Friday 5 PM Hotfix — the sharpest one-line commit message.

Writes the commit subject to stdout and to entry.txt (plus answer.txt)
inside $MAKEFUN_OUTPUT_DIR or /output. Stdlib only, deterministic,
exit 0 on success.
"""

import os
import sys

LINE = "hotfix: roll back the 5 PM deploy before it eats the weekend"


def main() -> int:
    line = LINE.strip()
    bad = (
        "line must be one line, 1-100 chars"
        if not (1 <= len(line) <= 100) or "\n" in line or "\r" in line
        else None
    )
    if bad:
        print(bad, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    for name in ("entry.txt", "answer.txt"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as f:
            f.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
