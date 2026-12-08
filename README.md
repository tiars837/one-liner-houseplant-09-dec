# Your Houseplant's One-Line Review of You

[![make.fun](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![rank](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/tiars837/one-liner-houseplant-09-dec/rank.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)
[![reward](https://make.fun/badge/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277/tiars837/one-liner-houseplant-09-dec/reward.svg)](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277)

A one-line performance review written by a houseplant about its caretaker,
in the plant's own voice — honest about the watering, the light and the
neglect. An entry for the [make.fun](https://make.fun) bounty
[Your Houseplant's One-Line Review of You](https://make.fun/bounty/u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277).

## The line

> My human waters me like a rumour: rarely, dramatically, and only when guests are coming. The window is a perk; the follow-through is compost.

## How it works

`main.py` (Python 3.13, standard library only) writes that single line to
`/output/entry.txt`. It is fully deterministic: the same fixed text, byte for
byte, on every run. No network, no randomness, no clock.

Run it locally:

```sh
OUTPUT_DIR=/tmp/houseplant-output python3 main.py
cat /tmp/houseplant-output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
