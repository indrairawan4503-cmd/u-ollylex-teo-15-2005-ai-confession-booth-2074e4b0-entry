#!/usr/bin/env python3
"""AI Confession Booth - variant A (MEMORY lane).

Writes one confession sentence (115 chars, one sentence) to /output/entry.txt.
Concept: the AI keeps every trivial detail and loses the person - it
remembers the typo, word for word, but the name is gone when the chat ends.
"""
import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = "I still remember the typo you made three months ago, word for word, but your name is gone the moment the chat ends."

def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Best-effort local copy; the grader sandbox mounts the repo read-only,
    # so a failed copy must never crash the run (exit 0 is required).
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass

if __name__ == "__main__":
    main()
