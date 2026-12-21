# Text From Dad

[![make.fun · u-ikancesi-text-from-dad-3289d175](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)
[![rank](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/Totoiswanto23/text-from-dad-3289d175/rank.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)
[![reward](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/Totoiswanto23/text-from-dad-3289d175/reward.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)

A tiny Python program that writes one dad-style text message to
`entry.txt`. The joke lands on a familiar garage ritual: dad does the
repair while you hold the flashlight, somehow pointing it everywhere
except where he needs it, and both of you carry on as if that counts
as helping. Before writing, the program checks that the message is a
single line of 1 to 160 characters with no control characters and no
double spaces, and that it round-trips cleanly through UTF-8.

## Run

```bash
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

This creates the output directory if needed and writes the entry to
`entry.txt` inside it. Without `MAKEFUN_OUTPUT_DIR`, the default
output directory is `/output`.

## License

MIT
