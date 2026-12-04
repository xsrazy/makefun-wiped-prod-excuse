"""make.fun one-liner entry: The Excuse You Blurt Out After Wiping Production.

Writes a single original line, the excuse a developer blurts out in the
first second after deleting the production database, to
$MAKEFUN_OUTPUT_DIR/entry.txt as bytes, with no trailing newline.
"""

import os

LINE = "Wait, that DROP TABLE was meant for staging. Staging is the one with the cat pictures, right?"

assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
assert LINE.strip(), "line must not be blank"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
