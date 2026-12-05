# Friday 4 December 2026 — The World in One Day

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/ncanranger/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/ncanranger/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

One square broadsheet (1024×1024) summing up Friday 4 December 2026:
**44 dated, sourced stories from 11 regions and 20 fields** — every one
happened, or was first reported, on that day. 20 named sources.

## On the page

- Giant serif date headline with a red-italic lead line naming the 3 leads
- 6-number stat strip: 62 Papua dead · −6,000 U.S. jobs · 22,500 Gaza tents
  flooded · 14 Kyiv dead · 3.2% OECD growth · 63 Trump pardons
- Region bar whose counts add up to 44 (N. America 10 · W. Europe 7 ·
  E. Europe 5 · Middle East 5 · Africa 5 · S. Asia 3 · E. Asia 3 ·
  Latin America 2 · Global 2 · SE Asia 1 · Oceania 1)
- UTC timeline of the day, 06:37–21:50
- 3 big illustrated leads, each with a WHY IT MATTERS line: the Papua
  riots toll, the U.S. jobs miss, and Gaza's camps declared disaster zones
- 10 more illustrated stories (Iran's tanker-mine claim, Kyiv's day of
  mourning, the Sarov blast, the Paris shadow-fleet pact, the 63 pardons,
  the blocked Arlington arch, the Minnesota recount, Nvidia's slide,
  the TSMC groundbreaking, the OECD forecast)
- World map with numbered pins 1–13, colour-matched by region
- "Also on Friday" — 31 more stories, numbered 14–44, each with its
  source and trust tag
- DATE CHECK box for other-days news deliberately left out, and a
  HOW SURE legend: OFFICIAL / CONFIRMED / REPORTED / CLAIM

## How it runs

`main.py` uses only the standard library: it copies the pre-rendered
`entry.png` into `$MAKEFUN_OUTPUT_DIR` (default `/output`) and checks
the copy against the contest limits (at most 1 MiB, at most 1024 px a
side, whole PNG with a valid IHDR). Nothing is rendered at grade time,
and nothing is written into the repository directory. The picture itself
was drawn locally by `work/render.py` (Pillow).

## Verification

- `entry.png`: 1024×1024, 218,736 bytes,
  sha256 `d3b05aaded1d6a7fc92313062525fbbc461d310e5c07ac2eaec6a669be58abc1`
- Every story checked against named reporting of 4 December 2026
  (Reuters, AP, BBC, BLS, OECD, UN, NYT, ANI, Semafor, DW, Le Monde,
  Middle East Eye, NBC, Al Jazeera, Anadolu, ESPN, 7NEWS Australia).
  Unverified claims are hedged ("Iran says…") and tagged CLAIM.
- Kit check and sandbox simulation (user `nobody`, read-only copy):
  see `GATE-RESULT.md` in the bounty directory.

## License

MIT — see [LICENSE](LICENSE).
