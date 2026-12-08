#!/usr/bin/env python3
"""One Packet, One Genius Upgrade entry.

Writes one vivid sentence (180 characters at most) naming the single
best real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt.

Choice: bloomed gelatin is the one cheap, shelf-stable addition that
fixes instant broth's real flaw -- watery body -- by giving it the
glossy, lip-coating cling of a long-simmered tonkotsu, without extra
salt, fat, or cooking time.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180

ENTRY = (
    "Bloom a teaspoon of gelatin in cold water and melt it into the broth, "
    "turning thin packet soup glossy and lip-coating so it clings to "
    "springy strands like slow-simmered tonkotsu."
)


def write_entry(path=OUTPUT_PATH):
    """Write ENTRY to path, after checking the competition limits."""
    assert ENTRY.isascii(), "entry must be pure ASCII"
    assert len(ENTRY) <= MAX_CHARS, "entry exceeds the character limit"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
