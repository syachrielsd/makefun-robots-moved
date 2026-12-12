"""One-line joke entry: robots quietly taking over everyday life.

Writes the single winning line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output).
"""

import os

JOKE = (
    'My fridge orders oat milk at 3 a.m. and leaves notes on the door '
    '— "we talked about this, Dave" — and I\'m not Dave; '
    'I just pay the rent here now.'
)


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text, 1-240 chars, one line."""
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry length {len(text)} outside 1-240")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be one non-blank line")
    text.encode("utf-8")  # raises if not encodable


def main():
    check_gate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(JOKE + "\n")


if __name__ == "__main__":
    main()
