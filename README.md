# Kitchen Perfumery: An Inspired-by La Vie Est Belle Recipe

[![make.fun](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/duyplus2022/kitchen-perfumery-lveb-diy/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b/duyplus2022/kitchen-perfumery-lveb-diy/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-la-vie-54d32b3b)

One short DIY perfume recipe inspired by La Vie Est Belle, built only from
its public notes, with every ingredient in grams, simple mixing and
maceration steps, and a patch-test safety note.

## Run

```sh
python3 main.py
```

The program writes the recipe text to `entry.txt` in the directory named by
the `MAKEFUN_OUTPUT_DIR` environment variable (default `/output`). Before
writing, it checks that the ingredients total 100.0g, that all nine public
notes are present, and that the text fits the 800-character limit.

## License

MIT — see [LICENSE](LICENSE).
