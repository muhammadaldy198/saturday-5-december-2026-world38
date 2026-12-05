# Saturday 5 December 2026 — The World in One Day

[![make.fun competition](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
![rank](https://make.fun/badge/news-image-20261205/muhammadaldy198/saturday-5-december-2026-world38/rank.svg)
![reward](https://make.fun/badge/news-image-20261205/muhammadaldy198/saturday-5-december-2026-world38/reward.svg)

A 1024×1024 editorial broadsheet of one named day: **Saturday 5 December
2026**. Thirty-one sourced stories from six inhabited continents — twelve
illustrated lead cards (Gambia's election, the Reko Diq hostages, a missile
over Riyadh, Ukraine's all-day power cuts, and more), a UTC timeline, an
"in numbers" strip tied to the cards, a pinned world map, nineteen further
stories from the same day, and a date-check strip listing nearby stories
that were deliberately left out because they did not happen on 5 December.

Every card carries its sources and a confidence badge: CONFIRMED (2+
outlets), OFFICIAL (court/agency/data), TODAY (scheduled 5 Dec), or
REPORTED (attributed toll/claim). All artwork is original editorial vector
art drawn in code — no photographs.

## Run

```sh
python3 main.py
```

`main.py` uses only the Python standard library and copies the bundled
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`).

To redraw the image from source (requires Pillow):

```sh
python3 generate.py
```

## Files

- `main.py` — stdlib entry point that publishes the image
- `generate.py` — Pillow drawing code for the whole broadsheet
- `entry.png` — the finished 1024×1024 image

## License

MIT — see [LICENSE](LICENSE).
