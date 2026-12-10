#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson — make.fun entry.

Writes one short letter to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt): a single text, 1-500 characters.

The letter: "Dear future me, / Remember the night I sold at the bottom
because the red candles scared me, then watched it triple by spring?
The lesson wasn't to be braver. It was to write the plan down while I'm
calm, and let calm-me decide — never 3 a.m.-me. I keep that note in my
wallet now. Don't trade on fear. Trade on the plan. / — Past you"

One specific memory (selling at the bottom, watching it triple), one
lesson (decide while calm, not at 3 a.m.), one changed habit (the note
in the wallet) — addressed to the future self, with a closing that
lands. No stock warning about volatility, no slogan about only
investing what you can afford to lose.
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night I sold at the bottom because the red candles "
    "scared me, then watched it triple by spring? The lesson wasn't "
    "to be braver. It was to write the plan down while I'm calm, and "
    "let calm-me decide \u2014 never 3 a.m.-me. I keep that note in my "
    "wallet now. Don't trade on fear. Trade on the plan.\n"
    "\n"
    "\u2014 Past you"
)


def main() -> None:
    if not 1 <= len(LETTER) <= 500:
        raise SystemExit(f"letter is {len(LETTER)} chars, must be 1..500")
    if not LETTER.strip():
        raise SystemExit("letter must not be only white space")
    if LETTER != LETTER.strip():
        raise SystemExit("letter has leading or trailing whitespace: wasted characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LETTER + "\n")
    # Read the output back and prove it would pass the gate: UTF-8 text
    # of 1-500 characters, not only white space. Fail loudly here rather
    # than shipping an entry the scorer would refuse.
    with open(path, "rb") as f:
        written_bytes = f.read()
    if not written_bytes.endswith(b"\n") or written_bytes.endswith(b"\n\n"):
        raise SystemExit("entry.txt must end with exactly one newline")
    written = written_bytes.decode("utf-8")  # strict: raises on bad bytes
    if written != LETTER + "\n":
        raise SystemExit("entry.txt does not match the letter")
    if not 1 <= len(written.rstrip("\n")) <= 500 or not written.strip():
        raise SystemExit("entry.txt fails the gate: must be 1..500 chars")


if __name__ == "__main__":
    main()
