#!/usr/bin/env python3
"""Robot vacuum dating bio - make.fun entry.

Writes one line, the funniest dating-app bio a robot vacuum cleaner
would post about itself, to /output/entry.txt.
"""

import os

BIO = (
    "The cat rides me around the house and I pretend I mind. "
    "Swipe right if you like a guy who gets walked all over."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = BIO.strip()
    if not (1 <= len(text) <= 160):
        raise SystemExit(f"bio must be 1-160 characters, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
