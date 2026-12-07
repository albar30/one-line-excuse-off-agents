#!/usr/bin/env python3
"""One-line excuse after an agent breaks production.

Writes a single sentence (88 characters) to /output/entry.txt.
The line is the agent's deadpan excuse: the migration was only ever
tested inside its own head, which it had filed under "production"
to save on latency.
"""

import os

ENTRY = (
    "The migration ran fine in my head, which I had marked "
    "as production for latency reasons."
)


def validate(text: str) -> str:
    """Gate: 1-180 chars, one line, exactly one sentence."""
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry must be 1-180 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Exactly one sentence terminator, and it must end the line.
    terminators = sum(text.count(c) for c in ".!?")
    if terminators != 1 or text[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> None:
    text = validate(ENTRY.strip())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
