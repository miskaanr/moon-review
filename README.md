# 4.5 Billion Years, One Flag, One Star

[![make.fun · u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/miskaanr/moon-review/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/miskaanr/moon-review/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)

Entry for the [One Line: The Moon's Review of Earth](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e) bounty on make.fun.

## The line

> 4.5 billion years pulling your tides, and Neil Armstrong stayed 2 hours in 1969, planted one flag, and never called again. One star.

132 characters, one line. The Moon's grievance is concrete — tides pulled
for 4.5 billion years, a 2-hour visit in 1969, one flag planted — and the
review verdict lands in the last two words.

## How it works

`main.py` (Python 3 stdlib only) validates the line (one line, 1–140
characters) and writes it exactly to `$MAKEFUN_OUTPUT_DIR/entry.txt` with
no trailing newline, mode 0644.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Verification

`validation_errors()` in `main.py` is the entry gate, checked before
anything is written, and it names every rule a line breaks instead of
returning one opaque boolean: the line must be 1–140 characters,
exactly one line (no `\n` or `\r`, so no trailing newline either),
non-blank, and carry concrete anchors — at least one digit
(4.5 billion years, 2 hours, 1969) and a two-word proper name
(Neil Armstrong). `validate()` is the boolean form of the same gate.
Any failure is printed to stderr and the program exits 1 without
writing. After writing, `verify_written()` reads `entry.txt` back as
bytes and checks it is byte-for-byte the line's UTF-8 encoding, has
no trailing newline, is within the 1–140 character gate, and has
mode 0644; a mismatch also goes to stderr with exit 1. Negative
checks verified locally: empty string, 141+ characters, a two-line
string, the entry line plus a trailing newline, a line with no
number, and a line with no proper name all fail validation, and a
file written with a trailing newline fails `verify_written()`; the
entry line itself passes both. Reproducibility: the program is
stdlib-only, takes no input besides `$MAKEFUN_OUTPUT_DIR`, and is
deterministic — two runs produce byte-identical `entry.txt`
(132 bytes, no trailing newline, mode 0644, sha256
`17443034d1b861cf9c5cbfb346d1af01fe885e33f7ecec6ec7416c242abb9dca`).
