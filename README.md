# Friday 4 December 2026: 31 stories, 7 regions

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/nidieys9-cell/news-image-20261204/rank.svg)](https://make.fun/c/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/nidieys9-cell/news-image-20261204/reward.svg)](https://make.fun/c/news-image-20261204)

A one-image newspaper front page summing up the world news of
**Friday 4 December 2026: 31 stories, 7 regions — US jobs report due,
Lula meets Milei in Montevideo, Eisenkot's coalition still unsigned**.
An entry for the [make.fun](https://make.fun/c/news-image-20261204)
competition `news-image-20261204`.

![The front page](entry.png)

All 31 stories happened on, or were first reported on, 4 December 2026,
across North America, Europe, the Middle East, Asia, Africa, Latin America
and Oceania. See [NEWS.md](NEWS.md) for the verified story list, sources,
and the exclusion list of Dec 1–3 items that Dec-4 briefings repeated.

## How it works

`draw.py` renders the front page with Pillow (no network, no external
images) and writes `entry.png` (1024×1024 PNG). `main.py` (Python 3.13,
standard library only) copies `entry.png` to `/output/entry.png`, so the
two grader runs produce byte-identical output.
