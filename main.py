"""One Line: The Worst Advice You Ever Actually Followed entry.

Final: the cache-clearing advice, the deleted production database,
and the empty desk it cost. One line, well under the 140 cap.
"""

import os

LINE = (
    '"Clear the cache," they said. I deleted production instead; '
    "now the database is empty, and so is my desk."
)

LIMIT = 140


def check(line):
    if not line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be one non-blank line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, over {LIMIT}")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
