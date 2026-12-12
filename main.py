"""One Line: The Moon's Review of Earth — make.fun entry.

Writes one line (1-140 characters) in the Moon's voice to
$MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline, mode 0644.
"""

import os
import sys

LINE = (
    "4.5 billion years pulling your tides, and Neil Armstrong stayed "
    "2 hours in 1969, planted one flag, and never called again. One star."
)


def main() -> int:
    if not 1 <= len(LINE) <= 140 or "\n" in LINE:
        print("line failed validation (one line, 1-140 chars)", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
