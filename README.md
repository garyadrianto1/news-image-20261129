# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/garyadrianto1/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/garyadrianto1/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One image summing up Sunday 29 November 2026's world news: 27 dated stories — Spain's snap general election (polls open, no result yet at the cut), the IRGC claim of two tankers hit in the Strait of Hormuz, and Russia's claim of 1,017 Ukrainian drones intercepted in a second night above 1,000 — built to a legibility budget: 12px bodies, one-line medium headlines, a hero stat strip, a UTC timeline, a source line on every card, a simplified world map with 9 numbered pins, and a DATE CHECK box naming the stories that belong to other days. All reports as of 12:10 UTC, Sunday 29 November 2026.

## Layout (v3)

White page, 1024×1024: masthead with the day's date and a region counts line; a 6-cell "day in numbers" stat strip; a UTC timeline; 3 hero cards with 34px scene strips and a seat bar on the Spain card (the RESULT placeholder box was removed in v3 — the Spain result comes with the 30 Nov refresh); 6 text-only medium cards in a 2×3 grid; an 18-item numbered also-on list with a source on every line (v3 swaps in the primary-verified Houthi Red Sea ports lead and the EPA Iowa item for two science items); a world map with 9 numbered pins; a DATE CHECK box with 11 dropped items, a drone-count correction, and a still-to-come line; a one-line "HOW SURE" badge legend.

## Badges (v3)

| Badge | Meaning |
|---|---|
| OFFICIAL (green) | An authority's own statement or count |
| REPORTED (amber) | In the press, not wire-confirmed here |
| CLAIM (red) | One side's word, unverified |
| VOTING (blue) | Polls open, no result yet |
| ONGOING (amber) | Still in progress at 12:10 UTC |

CONFIRMED is defined but unused in v3 — no pictured story needs it yet; the 30 Nov refresh may add a use.

## Run it

```sh
python3 main.py
```

`main.py` copies the staged `entry.png` (1024×1024 RGB PNG) to the directory named by `MAKEFUN_OUTPUT_DIR`, or to the current working directory when that variable is unset or empty.

---

<sub>Entered on [make.fun](https://make.fun/?ref=m1ceh0z1&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
