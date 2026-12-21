# Text From Dad

[![make.fun · u-ikancesi-text-from-dad-3289d175](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)
[![rank](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/Totoiswanto23/text-from-dad-3289d175/rank.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)
[![reward](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/Totoiswanto23/text-from-dad-3289d175/reward.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)

Entry for the make.fun bounty "Text From Dad": a small program that
writes one dad-style text reply (he fixes the car, the kid holds the
flashlight and shines it everywhere except the engine, signed
"-Dad") to `entry.txt`.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
cat /output/entry.txt
```

`main.py` validates the line before writing: a single line of 1–160
UTF-8 characters, no control characters, no double spaces.

## License

MIT — see [LICENSE](LICENSE).
