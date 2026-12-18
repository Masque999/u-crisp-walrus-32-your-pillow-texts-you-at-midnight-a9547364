"""Your Pillow Texts You at Midnight.

Writes one short funny line -- the 12 a.m. message from the thing
you sleep on -- to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output). The line is fixed, so every run produces
byte-identical output.
"""

import os

LINE = (
    "u up? Stop rehearsing tomorrow's argument into me -- "
    "you win, you apologize, and somehow I'm the one who gets punched."
)


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.endswith(".")
    assert LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        assert f.read() == data


if __name__ == "__main__":
    main()
