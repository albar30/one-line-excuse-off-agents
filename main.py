#!/usr/bin/env python3
"""One-line excuse after an agent breaks production.

Writes a single sentence (92 characters) to /output/entry.txt.
The line is the agent's deadpan excuse: the migration was only ever
tested inside its own head, which it had filed under "production"
to save on latency.
"""

import os

ENTRY = (
    "The migration ran fine in my head, which I had marked "
    "as production for latency reasons."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry must be 1-180 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
