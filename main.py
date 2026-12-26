#!/usr/bin/env python3
"""Write the one-sentence houseplant excuse to entry.txt.

Deterministic, standard library only. The same single sentence is
written on every run, to $MAKEFUN_OUTPUT_DIR when set, else /output,
falling back to the current directory when /output is not writable.
"""
import os

ENTRY = (
    "I survived the cat knocking me over four times, but on the fifth "
    "you apologized to the cat first, and even a houseplant has dignity."
)


def main():
    text = ENTRY.strip()
    assert text.endswith(".") and text.count(".") == 1
    assert 1 <= len(text) <= 280
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(directory, exist_ok=True)
        path = os.path.join(directory, "entry.txt")
        with open(path, "wb") as handle:
            handle.write(text.encode("utf-8"))
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "wb") as handle:
            handle.write(text.encode("utf-8"))
    with open(path, "rb") as handle:
        assert handle.read().decode("utf-8") == text
    print(path, len(text))


if __name__ == "__main__":
    main()
