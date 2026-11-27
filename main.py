#!/usr/bin/env python3
"""Sick-day excuse entry: writes one line to /output/entry.txt."""

ENTRY = "My sleep tracker logged negative two hours last night, so legally I'm not awake yet and can't come in."


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # not only white space, on a single line.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be a single line"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
