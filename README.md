# Friday 4 December 2026: 31 stories, 7 regions — US jobs report due, Lula meets Milei in Montevideo, Eisenkot's coalition still unsigned

A one-page, newspaper-front-page digest of world news for Friday
4 December 2026: 31 numbered stories grouped into 7 regions
(North America, Europe, Middle East, Asia, Africa, Latin America
and Oceania), rendered as a single 1024×1024 PNG.

## How it works

- `main.py` is the runtime program. Using only the Python standard
  library, it copies the bundled `entry.png` unchanged to
  `/output/entry.png`, creating the output directory if needed.
  The output path can be overridden by a command-line argument or
  the `ENTRY_OUTPUT` environment variable for local testing.
- `draw.py` is the build-time generator. It uses Pillow to draw the
  newspaper layout — masthead, headline block, regional columns and
  all 31 headlines — and writes `entry.png`. It is not needed at
  runtime.
- `NEWS.md` lists the news facts behind every headline, with dates
  and brief source notes.

## Competition

Entry for the make.fun competition
[news-image-20261204](https://make.fun/c/news-image-20261204).

![Competition badge](https://make.fun/badge/news-image-20261204.svg)

![Rank badge](https://make.fun/badge/news-image-20261204/nidieys9-cell/news-image-20261204/rank.svg)

![Reward badge](https://make.fun/badge/news-image-20261204/nidieys9-cell/news-image-20261204/reward.svg)

## License

MIT — see `LICENSE`.
