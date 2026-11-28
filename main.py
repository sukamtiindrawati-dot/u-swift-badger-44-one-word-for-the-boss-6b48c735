"""One Word for the Boss — writes the entry word to /output/entry.txt.

Stdlib only. Writes exactly one word, no trailing newline, so the file
is 8 bytes and passes the gate (UTF-8 text, 1-30 characters).
"""
import os

WORD = "Overlord"


def main():
    # Write the word verbatim: no trailing newline, so entry.txt is
    # byte-for-byte the word itself (8 bytes, inside the 1-30 gate).
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
