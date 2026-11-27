# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Ruiii-newbie/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Ruiii-newbie/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

The World Today — a dense one-page newspaper front page summing up Friday 27 November 2026: 38 real stories across Europe, the Middle East, Asia-Pacific, the Americas, markets, tech, science, sport and weather, with a UTC timeline strip, a lead story on the overnight strikes on Kyiv, vector-drawn globe, stadium and skyline scenes, and a footer date check. A Python program (Pillow, standard library + bundled DejaVu fonts) draws the page from the embedded story data in `stories.json`; no network, no clock, no randomness — two runs write byte-identical output.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png — a whole 1024x1024 PNG, under 1 MiB
```

---

Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards
