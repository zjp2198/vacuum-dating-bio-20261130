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


def validate(text: str) -> str:
    """Return the bio stripped, enforcing the judge's 1-160 character gate."""
    cleaned = text.strip()
    if not (1 <= len(cleaned) <= 160):
        raise SystemExit(f"bio must be 1-160 characters, got {len(cleaned)}")
    if cleaned.count("\n"):
        raise SystemExit("bio must be a single line")
    return cleaned


def write_entry(text: str, path: str = OUTPUT_PATH) -> int:
    """Write the bio as one UTF-8 line and return its character count."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return len(text)


def main() -> None:
    text = validate(BIO)
    count = write_entry(text)
    print(f"wrote {count} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
