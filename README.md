# Kitchen Perfumery: The Inspired-by Santal 33 Formula

A concise do-it-yourself fragrance formula inspired by Santal 33, written
for a home perfumer at a kitchen bench.

## What it is

`main.py` writes one formula text to `/output/entry.txt`:

- **Top notes** (1.00 g): cardamom essential oil, violet leaf absolute
- **Heart notes** (2.50 g): iris (orris) absolute, violet accord, papyrus oil
- **Base notes** (6.50 g): sandalwood oil, cedarwood oil, ambroxan, leather
  accord, Iso E Super
- **Batch**: 10.00 g fragrance concentrate, diluted with 40.00 g perfumer's
  alcohol (95% ethanol) to 50 g EDP at 20%
- **Method**: weigh base first, then heart, then top; macerate 4 weeks in a
  cool, dark place, shaking weekly; chill, filter if cloudy, rest 48 hours
- **Safety**: 24-hour patch test on the inner forearm before wearing

The formula is sandalwood-led — warm, creamy, slightly smoky and leathery —
with the cardamom / iris / violet character of the inspiration, and every
gram amount adds up to the stated 10.00 g batch.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

Standard library only. No network, no secrets, no file writes outside
`/output/entry.txt`.

## License

MIT — see `LICENSE`.
