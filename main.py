#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the one shameless sentence a housecat says after knocking a full
cup of coffee onto a keyboard to /output/entry.txt.

Output contract: writes exactly one line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt), 1-200 UTF-8 chars, a single sentence in
the housecat's unrepentant voice -- sorry in form, defiant in substance.
"""

from pathlib import Path
import os

# Joke structure: "Sorry, but" opens as an apology and instantly undercuts
# it; the sunbeam is the cat's territory logic (coffee blocked it), and
# "types in espresso" lands the punchline in the final words.
ENTRY = "Sorry, but your coffee was blocking my sunbeam, so I gave your keyboard a drink, and now it types in espresso."


def main() -> None:
    text = ENTRY.strip()
    # Gate (RULES: /output/entry.txt must be UTF-8 text of 1-200 chars,
    # not only whitespace, one single sentence).
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert text and not text.isspace()
    # One sentence only: a single line, and no sentence terminator
    # anywhere except possibly one trailing terminator.
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    body = text[:-1] if text[-1] in ".!?" else text
    assert not any(c in body for c in ".!?"), (
        "entry must be exactly one sentence, "
        "found a sentence terminator before the end"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out = out_dir / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
