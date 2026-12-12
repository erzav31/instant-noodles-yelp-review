# Instant Noodles' One-Line Yelp Review of Your Life Choices

[![make.fun](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![rank](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/erzav31/instant-noodles-yelp-review/rank.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)
[![reward](https://make.fun/badge/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27/erzav31/instant-noodles-yelp-review/reward.svg)](https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27)

A program that writes one Yelp-style line, 199 characters at most, in the
voice of a single pack of instant noodles rating the person who keeps
boiling it at 2am instead of going to bed.

## The entry

> One star: third packet this week, boiled at 2:13 a.m. over homework due
> at 9, and my seasoning packet just filed for a transfer.

129 characters, one line. The star rating is folded into the complaint,
the night's detail is exact (third packet this week, 2:13 a.m., homework
due at 9), and the joke lands on a turn — the seasoning packet quits —
instead of a whine.

## How it runs

`main.py` writes the review to `/output/entry.txt`. It runs offline with
no dependencies and no network calls:

```sh
python3 -P -s main.py
```

The entry is deterministic: every run writes the identical line.
