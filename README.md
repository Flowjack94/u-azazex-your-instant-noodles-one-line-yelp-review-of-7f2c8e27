# Your Instant Noodles' One-Line Yelp Review of Your Life Choices

[![make.fun · u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/Flowjack94/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/rank.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/Flowjack94/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/reward.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

Entry for the [make.fun bounty](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27): a program that writes one Yelp-style review, 199 characters at most, in the voice of a single pack of instant noodles rating the person who keeps eating it at 2am.

## What it does

`main.py` writes a single line to `/output/entry.txt`:

> ★ One star. 2:17am, third packet this week, and he boiled me over a deadline due at 9am in a mug he hasn't washed since Tuesday — I'm not dinner, I'm his cry for help with seasoning.

The line folds a star rating into the complaint, pulls sharp detail from that particular night (the exact hour, the third packet this week, the unwashed mug, the 9am deadline), and lands one payoff as a consequence of the setup.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies, no network, no secrets.
