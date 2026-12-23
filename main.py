#!/usr/bin/env python3
"""Kitchen Perfumery: The Inspired-by Santal 33 Formula.

Writes one concise DIY fragrance formula to /output/entry.txt:
top / heart / base notes in grams, a dilution ratio, mixing and
maceration steps, and a patch-test safety note.

Batch: 10.00 g fragrance concentrate, diluted to 50 g EDP at 20%.
"""

from pathlib import Path
import os

FORMULA = """SANTAL 33-INSPIRED DIY FORMULA (10 g concentrate, 20% parfum)
TOP - Cardamom EO 0.70 g; Violet leaf absolute 0.30 g
HEART - Iris (orris) absolute 1.20 g; Violet accord 0.80 g; Papyrus EO 0.50 g
BASE - Sandalwood EO 3.00 g; Cedarwood EO 1.20 g; Ambroxan 0.80 g; Leather accord 0.80 g; Iso E Super 0.70 g
Concentrate total: 10.00 g (top 1.00 g + heart 2.50 g + base 6.50 g).
DILUTION: Add 40.00 g perfumer's alcohol (95% ethanol) to the 10 g concentrate = 50 g EDP at 20%.
MIX: Weigh base notes first, then heart, then top, into a clean glass bottle. Add the alcohol, cap tightly and shake 2 minutes.
MACERATE: Rest 4 weeks in a cool, dark place; shake once a week. Chill 24 hours, filter if cloudy, then rest 48 hours before wearing.
PATCH TEST: Dab one drop of the diluted blend on the inner forearm and wait 24 hours. If redness or itching appears, do not wear it. Never wear the undiluted concentrate. Keep out of eyes and off broken skin; keep away from children and sunlight."""


def main() -> None:
    # Gate guard: the sealed scorer only accepts UTF-8 text of 1-1000 chars.
    assert 1 <= len(FORMULA) <= 1000, f"formula is {len(FORMULA)} chars, must be 1-1000"
    assert FORMULA.strip(), "formula must not be only whitespace"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(FORMULA, encoding="utf-8")
    written = output_path.read_text(encoding="utf-8")
    assert written == FORMULA, "read-back mismatch on /output/entry.txt"
    os.chmod(output_path, 0o644)  # fixer: grader reads as another user
    print(f"Wrote {len(FORMULA)} characters to {output_path}")


if __name__ == "__main__":
    main()
