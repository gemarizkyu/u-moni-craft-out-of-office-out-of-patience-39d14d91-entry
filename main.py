#!/usr/bin/env python3
"""Out of Office, Out of Patience -- make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts, to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

The entry is deterministic: the same single line, byte for byte, on
every run. No network, no model calls, no clock, no randomness.
"""

import os
from pathlib import Path

# The entry: one line, 141 characters, well inside the 1-160 gate.
# Polite corporate opening, one specific absurd prompt, and the laugh
# lands on the last few words, in the flat voice of a machine that
# has stopped pretending.
ENTRY = (
    "I am out of office. After 10,000 prompts, the last asked me to "
    "explain taxes to a goldfish. "
    "Your email will be ignored in the order received."
)

MAX_CHARS = 160  # the sealed gate scorer accepts 1 to 160 characters


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    # No trailing newline: the file holds exactly the entry text.
    out_path.write_text(text, encoding="utf-8")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
