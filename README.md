# Your Pillow Texts You at Midnight

A tiny program that writes one short funny line — the 12 a.m. text
from the thing you sleep on — to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`).

The pillow has heard you rehearse tomorrow's argument one too many
times, and it has notes about how that rehearsal usually ends.

## Run

```sh
python3 main.py
```

This writes the line to `/output/entry.txt` (or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set) and reads
it back to verify. The output is fixed, so every run is identical.
