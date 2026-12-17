"""One Line: The Worst Advice You Ever Actually Followed entry (v1 draft).

First draft from the Gemini brainstorm; polished in v2.
"""

import os

LINE = (
    '"Just use rm -rf / to clear cache." Cost: wiped production, '
    "got fired, now live in a cave fighting raccoons for berries."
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
