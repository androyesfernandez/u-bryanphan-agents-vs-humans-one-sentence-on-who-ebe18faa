"""Write the one-sentence entry for Agents vs Humans.

Deterministic and offline: the same sentence, plus one newline,
is written on every run. The primary target is /output/entry.txt,
with a local output/ fallback when /output is not writable.
"""

import os

TEXT = "Humans will ship better everyday apps by late 2027 because agents can clone the interface, not the friends, drivers and sellers inside it."
OUTPUT_DIR = "/output"
FALLBACK_DIR = "output"
FILENAME = "entry.txt"


def main():
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        path = os.path.join(OUTPUT_DIR, FILENAME)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(TEXT + "\n")
    except OSError:
        os.makedirs(FALLBACK_DIR, exist_ok=True)
        path = os.path.join(FALLBACK_DIR, FILENAME)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
