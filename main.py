"""Pets Complain: One Line, One Laugh — entry 2.

Writes one complaint, in a dog's voice, to $MAKEFUN_OUTPUT_DIR/entry.txt.

Gate (from the kit RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 140 characters, not only white space. The program is deterministic:
no network, no randomness, no clock, and it writes only to the official
output directory.
"""

import os

LINE = (
    "You pay forty a month to walk on a machine indoors "
    "while I wait by the door. I am the gym, Mark. I am right here."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("line must be 1-140 characters, got %d" % len(LINE))
    if not LINE.strip():
        raise ValueError("line must not be only white space")
    if any(ord(ch) < 0x20 and ch not in "\n\t" for ch in LINE):
        raise ValueError("line must not contain control characters")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Round-trip check: what landed on disk must be exactly the line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != LINE:
            raise ValueError("round-trip mismatch in entry.txt")


if __name__ == "__main__":
    main()
