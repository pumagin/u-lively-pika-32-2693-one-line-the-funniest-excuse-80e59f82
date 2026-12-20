#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick.

Writes a single one-line excuse (<=160 characters) to /output/entry.txt.
Falls back to ./out/entry.txt when /output is not writable locally.
"""

import os

ENTRY = (
    "Sorry boss, can't come in: at 6:40 my cat Miso sat on my face and "
    "sneezed straight into my open mouth \u2014 we're both sick now, and "
    "HR only hired one of us."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    for target in ("/output/entry.txt", os.path.join("out", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
            print(f"wrote {len(ENTRY)} chars to {target}")
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    main()
