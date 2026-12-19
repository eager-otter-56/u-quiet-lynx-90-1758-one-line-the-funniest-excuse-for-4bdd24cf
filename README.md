[![make.fun · u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/eager-otter-56/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/eager-otter-56/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)

# Tiny Parking Attendant

One-line entry for the make.fun micro competition
`u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf`
("One Line: The Funniest Excuse for Being Late to Work").

`main.py` writes a single-line excuse (109 characters, within the
1–140 character gate) to `entry.txt`, exactly, with no trailing newline.

## Usage

```sh
python3 main.py                    # writes /output/entry.txt
python3 main.py --output DIR       # writes DIR/entry.txt
python3 main.py --output FILE.txt  # writes FILE.txt itself
MAKEFUN_OUTPUT_DIR=DIR python3 main.py  # writes DIR/entry.txt
```

`--output` takes precedence over `MAKEFUN_OUTPUT_DIR`. The output
directory is created if needed and the file is written mode 0644.
`--input` is accepted for starter-contract compatibility and unused.

## License

MIT — see `LICENSE`.
