"""One-line out-of-office auto-reply entry.

Writes a single auto-reply line to entry.txt in the output directory
named by MAKEFUN_OUTPUT_DIR, or /output when that is not set.
"""

import os

LINE = (
    "Out of office until Monday: I have handed my inbox to Gerald, "
    "our office fern, who has never once replied-all, panicked, "
    "or scheduled a 7 a.m. meeting about a meeting."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
