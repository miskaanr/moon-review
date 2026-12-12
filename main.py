"""One Line: The Moon's Review of Earth — make.fun entry.

Writes one line (1-140 characters) in the Moon's voice to
$MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline, mode 0644.
"""

import os
import re
import sys

LINE = (
    "4.5 billion years pulling your tides, and Neil Armstrong stayed "
    "2 hours in 1969, planted one flag, and never called again. One star."
)


def validation_errors(line: object) -> list[str]:
    """Return every gate failure for *line*, in check order.

    Splitting the gate into named errors (instead of one opaque
    boolean) means a rejected line says exactly which rule it broke:
    length outside 1-140 characters, a newline or carriage return
    anywhere in the text (so also no trailing newline), blank or
    whitespace-only content, no concrete digit anchor, or no
    two-word proper name. An empty list means the line is valid.
    """
    errors: list[str] = []
    if not isinstance(line, str):
        return ["line is not a string"]
    if not 1 <= len(line) <= 140:
        errors.append(f"length {len(line)} is outside 1-140 characters")
    if line.endswith(("\n", "\r")):
        errors.append("line has a trailing newline")
    if "\n" in line or "\r" in line:
        errors.append("line contains a newline or carriage return")
    if not line.strip():
        errors.append("line is blank or whitespace only")
    if not re.search(r"\d", line):
        errors.append("line has no concrete number")
    if not re.search(r"\b[A-Z][a-z]+ [A-Z][a-z]+\b", line):
        errors.append("line has no two-word proper name")
    return errors


def validate(line: str) -> bool:
    """Gate: 1-140 chars, exactly one line, concrete number + named person.

    The playbook shape for a one-line entry is scene -> complication ->
    turn, anchored by checkable specifics. Requiring a digit and a
    two-word proper name (e.g. "Neil Armstrong") keeps the line concrete
    instead of a generic Moon complaint, and mirrors the sealed scorer's
    1-140 character, single-line, non-blank gate.
    """
    return not validation_errors(line)


def verify_written(path: str, expected: str = LINE) -> list[str]:
    """Read *path* back and check it holds exactly *expected*.

    Writing is not proof: a stray newline translation, a truncated
    flush, or a wrong encoding would silently change the entry the
    judge reads. So after writing, the file is re-read as bytes and
    compared byte for byte with the UTF-8 encoding of the line,
    its length is checked against the 1-140 character gate, a
    trailing newline byte is rejected explicitly, and the file
    mode must be 0644. Returns the list of problems found; an
    empty list means the bytes on disk are the entry, exactly.
    """
    problems: list[str] = []
    try:
        with open(path, "rb") as f:
            data = f.read()
    except OSError as exc:
        return [f"cannot read back {path}: {exc}"]
    if data != expected.encode("utf-8"):
        problems.append("written bytes differ from the entry line")
    if data.endswith((b"\n", b"\r")):
        problems.append("written file ends with a trailing newline")
    if not 1 <= len(expected) <= 140:
        problems.append(f"length {len(expected)} is outside 1-140 characters")
    try:
        mode = os.stat(path).st_mode & 0o777
    except OSError as exc:
        problems.append(f"cannot stat {path}: {exc}")
    else:
        if mode != 0o644:
            problems.append(f"file mode {mode:04o} is not 0644")
    return problems


def main() -> int:
    errors = validation_errors(LINE)
    if errors:
        for error in errors:
            print(f"line failed validation: {error}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    path = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
        os.chmod(path, 0o644)
    except OSError as exc:
        print(f"cannot write {path}: {exc}", file=sys.stderr)
        return 1
    problems = verify_written(path)
    if problems:
        for problem in problems:
            print(f"written entry failed verification: {problem}", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
