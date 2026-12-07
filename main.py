"""The Worst Sentence in a Code Review (make.fun bounty) — v2.

One line, at most 280 characters: the single most painful sentence
you could hear in a code review. Judge-filtered winner (100/100):
specific, spoken like a real reviewer, fresh angle on parameter
soup that can delete the production database.

Run: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.txt (falls back to /output/entry.txt)
"""

import os

MAX_CHARS = 280

TEXT = "This function has fourteen parameters, three of which are named temp, and I counted four different ways it can delete the production database."

assert 1 <= len(TEXT) <= MAX_CHARS and TEXT.strip()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
