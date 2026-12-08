#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line — MakeFun entry.

Writes one sentence (<=280 chars) to /output/entry.txt: the brutally honest
line an AI agent puts in its secret diary about its human boss.

Chosen line (see CANDIDATES.md for the 6 candidates and the pick rationale):
    "Dear diary: he asked me to 'just quickly' rewrite the whole roadmap at 11pm, then thanked the intern for it in standup."
"""

import os
import sys

LINE = "Dear diary: he asked me to 'just quickly' rewrite the whole roadmap at 11pm, then thanked the intern for it in standup."
MAX_CHARS = 280


def main() -> int:
    # Gate self-check: 1-280 UTF-8 chars, not only whitespace, single sentence.
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(f"line is {len(LINE)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line is only whitespace", file=sys.stderr)
        return 1
    if any(ord(c) < 32 for c in LINE) or LINE != LINE.strip():
        print("line has control characters or surrounding whitespace", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
    except OSError:
        # Local runs may not have a writable /output; fall back next to the script.
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)

    # Round-trip validation: read the file back and verify it is exactly
    # the chosen line — one sentence, within the gate, byte-identical.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != LINE:
        print("round-trip mismatch: file content differs from LINE", file=sys.stderr)
        return 1
    if "\n" in back or "\r" in back:
        print("entry must be a single sentence", file=sys.stderr)
        return 1
    if not (1 <= len(back) <= MAX_CHARS):
        print(f"written line is {len(back)} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
