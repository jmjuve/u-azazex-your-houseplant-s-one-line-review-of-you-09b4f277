#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes one line, no more than 199 characters: the one-line performance
review the houseplant would write about its caretaker, in the plant's own
voice — honest about the watering, the light and the neglect.
"""

import os
from pathlib import Path

ENTRY = (
    "Five stars for survival, one for care: three droughts, one dark "
    "corner, and a watering can that only shows up when guests are coming."
)


def build_entry() -> str:
    text = ENTRY
    # Second-pass guard: exactly one sentence — no sentence-ending
    # punctuation may appear anywhere except the final character, so a
    # stray second sentence can never slip into the artifact.
    body = text.rstrip()
    if any(p in body[:-1] for p in (". ", "! ", "? ")):
        raise ValueError("entry must be exactly one sentence")
    return text


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "  " in text:
        raise ValueError("entry must not contain a double space")
    if len(text) < 1 or len(text) > 199:
        raise ValueError(f"entry must be 1-199 chars, got {len(text)}")
    if len(text.encode("utf-8")) > 199:
        raise ValueError("entry must be at most 199 UTF-8 bytes")
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    if not text.strip().endswith("."):
        raise ValueError("entry must be one complete sentence")
    if "watering" not in text:
        raise ValueError("entry must be honest about the watering")
    if "dark corner" not in text:
        raise ValueError("entry must be honest about the light")


def main() -> None:
    text = build_entry()
    validate(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
