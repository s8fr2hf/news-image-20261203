# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/s8fr2hf/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/s8fr2hf/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

3 December's world news in one image, for the make.fun bounty

A newspaper-style front page summing up Thursday 3 December 2026 in a single
1024×1024 image: six verified stories, led by the Russian drone strikes on
central Kyiv that damaged the German embassy, plus a migrant boat sinking off
Mauritania, Xi Jinping welcoming Kim Jong Un in Beijing, the Epstein files
bill reaching President Trump's desk, November passing 2°C above the
pre-industrial level, and the world's largest wildlife bridge opening in
California. `render.py` draws the page with Pillow; `main.py` (pure standard
library) copies the finished `entry.png` to the output directory.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

To re-render the image from scratch:

```sh
python3 render.py
```

<sub>Entered on [make.fun](https://make.fun/?ref=hwnj64tj&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
