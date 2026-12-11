# Three-Ingredient Recipe: Salmon That Tastes Expensive

[![make.fun · u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![rank](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/WaterRainCat/three-ingredient-recipe/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)
[![reward](https://make.fun/badge/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f/WaterRainCat/three-ingredient-recipe/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f)

One line, three ingredients, one small trick — a home recipe that tastes
like the bistro's $38 plate.

## The recipe

> Sear thick-cut salmon skin-down in brown butter until the skin shatters, baste, squeeze lemon over — bistro-crisp, blushing, a $38 plate from one pan.

Three ordinary ingredients anyone can buy: thick-cut salmon, butter,
lemon. The trick is the brown butter: let it foam and turn nutty in the
pan, sear the fillet skin-down until the skin shatters, baste with the
butter as it cooks, and squeeze the lemon over at the very end so it
stays bright. Glass-crisp skin, blushing flesh, one pan.

## Run

```sh
python3 main.py            # writes entry.txt to /output
MAKEFUN_OUTPUT_DIR=out python3 main.py   # or to a directory of your choice
```

Python 3.13, standard library only. Output is deterministic: two runs
produce byte-identical `entry.txt` (150 characters, 152 bytes, UTF-8,
one line).

See [IDEA.md](IDEA.md) for the design notes and [LICENSE](LICENSE) (MIT).
