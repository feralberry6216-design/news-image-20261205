# The World in One Day — 5 December 2026

[![make.fun competition](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/feralberry6216-design/news-image-20261205/rank.svg)](https://make.fun/c/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/feralberry6216-design/news-image-20261205/reward.svg)](https://make.fun/c/news-image-20261205)

Entry for the make.fun competition
[Sum up 5 December's world news in one image](https://make.fun/c/news-image-20261205).

`entry.png` (1024×1024) is a front-page style summary of Saturday
5 December 2026: the first U.S. military execution since 1961 at Fort Hood,
Bitcoin breaking $50,000 in an AI selloff, Russia summoning the UK and
French envoys, Eisenkot's Sunday coalition deadline in Jerusalem, Kim Jong
Un ending his China state visit, and winter rain flooding Gaza's camps —
plus a ticker with India's rate hike, Kuno's cheetah cubs, Joshua Wong's
appeal, Putin skipping the Florida G20, and the U.S. flu surge.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies `entry.png` to
`/output/entry.png`. `make_image.py` is the original Pillow script that
drew the image; it is not run by the entry.

## License

MIT — see [LICENSE](LICENSE).
