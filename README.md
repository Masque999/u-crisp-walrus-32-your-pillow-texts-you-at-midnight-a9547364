[![make.fun · u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/Masque999/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/Masque999/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)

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
