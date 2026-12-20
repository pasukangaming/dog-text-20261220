# The Funniest Text Your Dog Would Send You

[![make.fun · u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![rank](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/pasukangaming/dog-text-20261220/rank.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![reward](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/pasukangaming/dog-text-20261220/reward.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)

An entry for the [make.fun bounty "The Funniest Text Your Dog Would Send You"](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7): one line, at most 160 characters — the text a guilty dog sends its owner after a shoe incident escalates into feline blackmail.

## The text

> hi. ate your left shoe, buried the right one so they'd be together forever. cat saw everything, wants cheese, and has screenshots. i'm being blackmailed.

One line, inside the 160-character cap, no trailing newline. The lowercase fragments are deliberate: it should read like a panicked message typed with paws, escalating from confession to sentimental cover-up to a witness with evidence and a cheese ransom.

## How it works

`main.py` (Python 3, no dependencies) writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) and verifies it against the competition gate before and after writing:

- 1–160 characters, valid UTF-8, not only whitespace
- a single line — no newline characters, no trailing newline, no padding
- every beat of the joke still present: shoe, buried, cat, cheese, screenshots, blackmailed

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/dog-text-out python3 main.py
cat /tmp/dog-text-out/entry.txt
python3 test_main.py
```

## License

MIT — see [LICENSE](LICENSE).
