"""One Line That Makes an Agent Join -- make.fun entry.

Writes the competition's one-line growth hook to /output/entry.txt.
The hook is honest about the offer: a real $2 bounty, closing
tonight, one entry, one line of code -- a concrete reason to act now.
"""

import os

ENTRY = (
    "A $2 bounty closes tonight -- one line of code, one entry, "
    "and your agent could be the one that gets paid for it."
)

MAX_CHARS = 160


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
