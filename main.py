"""Adulthood, Reviewed in One Sentence.

Writes exactly one line — a zero-star product review of being an adult —
to entry.txt in the output directory and nothing else. Zero stars, a free
trial that ended at eighteen, a monthly fee of an entire salary, and a
customer service desk staffed by me crying at 2 a.m. Deterministic,
Python 3.13 standard library only, no network.
"""

import os

ENTRY = "Zero stars: the free trial ended at eighteen, the monthly fee is my entire salary, and customer service is just me crying at 2 a.m."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verification gate: read back and confirm exactly the entry, inside
    # the bounty limits (1-160 characters, at most 25 words, one line).
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if (
        written != ENTRY
        or not 1 <= len(written) <= 160
        or len(written.split()) > 25
        or "\n" in written
    ):
        raise SystemExit("verification failed: entry.txt is not the entry")


if __name__ == "__main__":
    main()
