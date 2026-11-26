#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers — make.fun entry.

Writes one fortune cookie message for a software engineer to
/output/entry.txt. Deterministic, standard library only, no network.

The fortune plays on the classic cookie trope ("you will meet a tall,
dark stranger") and lands the twist in the engineer's own world: the
stranger is the Friday-afternoon production deploy coming back as a bug.
"""

import os

FORTUNE = (
    "You will meet a tall, dark stranger: "
    "the production bug you deployed Friday at 4:59 p.m."
)


def main() -> None:
    line = FORTUNE.strip()
    assert 1 <= len(line) <= 120, f"fortune is {len(line)} chars"
    assert line.strip(), "fortune must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
