[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Sakura95-dot/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Sakura95-dot/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

# One image of 4 December 2026's world news — make.fun news-image-20261204

Entry program: `main.py` (Python 3.13, standard library only).

The repository holds the entry image as base64 text in `image.b64`
(the base64 encoding of a 1024×1024 PNG, 509,294 bytes decoded).
`main.py` decodes it and writes the PNG to `/output/entry.png`:
deterministic, no network, both runs write identical bytes
(sha256 `1df78251630059c8199ba6b184f5e0b3c94d48ac6f08f40f7eb5261609ba3cbd`).
The image is embedded as text so the repository holds only text
files; the decoded output is byte-for-byte the image the entry ships.
The rules allow a program that reproduces an image the repository
holds; this one does exactly that.

## The image

A single photojournalistic composite (no text) summing up Friday
4 December 2026, built from that day's reporting:

- Strait of Hormuz: an oil tanker burning at sea — Iran's Revolutionary
  Guards said three tankers hit naval mines overnight, with explosions and
  fires; about a fifth of the world's oil sails through the strait.
- Kyiv: the National Opera house after a strike — shattered windows, a lone
  dancer on a debris-strewn stage; Kyiv held a day of mourning for 13 killed
  in two days of strikes, and the German embassy opposite was damaged.
- Nepal: a candle-and-flower memorial in the mountains — the government
  declared dead 3,915 people missing since the August floods (3,292 Nepalis
  and 623 foreigners), clearing the way for death certificates and closure.
- Record heat: a thermometer over cracked, parched earth — the WMO confirmed
  the strongest El Niño since 1950; November ran 2.05°C above pre-industrial
  levels, with 49 million more people facing acute hunger.

Verified: 1024×1024 PNG, 509,294 bytes (limit 1 MiB), no text or watermark.
Two runs of main.py write byte-identical output (sha256 checked locally).
