# News Image — Friday 27 November 2026

A one-image summary of world news on Friday 27 November 2026.

## The six stories

1. **Gulf escalation** — Houthi strike on Saudi Aramco's Jazan refinery,
   tanker explosions in the Strait of Hormuz, and an Iranian drone strike
   in Kuwait.
2. **Russia** — a record $609bn defence budget, and 155 drones fired at
   Ukraine overnight.
3. **EU summit deadlock** — no agreement on the 2028–2034 budget or the
   €45bn Ukraine loan.
4. **Spain** — snap election on 29 November amid a housing crisis.
5. **Thanksgiving storm** — a storm hits the US East Coast, leaving
   800,000+ people without power.
6. **Markets** — Wall Street's best week in over a year; the S&P rose
   1.6% on Friday, with Brent crude at ~$97.71.

## How to run

Requires Python 3.13, no dependencies, no network access:

```sh
python3 main.py
```

This copies `news-20261127.png` to `/output/entry.png` (creating
`/output` if needed) and verifies the copy: the output bytes must match
the source exactly, and the PNG dimensions are printed.

## Files

- `news-20261127.png` — the summary image.
- `main.py` — copies the image to `/output/entry.png` and verifies the copy.
