#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-By Black Opium Recipe.

Writes the entry text to entry.txt in the output directory.
"""
import os
from pathlib import Path

TEXT = """Black Opium-Inspired Kitchen Perfume (30g beginner batch, ~15% oils)
Weigh into a clean glass bottle: vanilla absolute/accord 1.2g, coffee absolute/accord 0.8g, jasmine accord 0.7g, orange blossom accord 0.5g, pear accord 0.4g, patchouli oil 0.4g, cedarwood oil 0.3g, pink pepper oil 0.2g. Add 25.5g perfumer's alcohol (or 190-proof ethanol).
Mix: add oils heaviest first (vanilla, coffee, patchouli, cedar), then florals and pear, pink pepper last; top with alcohol, cap, shake 1 minute. Rest 24h, sniff on a paper strip: want more coffee-vanilla warmth? Add 0.1g at a time, never a full gram.
Macerate 14 days in a dark cupboard, shaking gently every 2-3 days; cure 7 more days after filtering through a coffee filter into a spray bottle. It softens from sharp pepper-pear to warm coffee, white flowers and vanilla.
Safety: patch-test one spray inside the elbow, wait 24h; stop if itching/redness. Keep from eyes, flames, children; do not ingest. Inspired-by only."""
MAX_CHARS = 1000


def main() -> None:
    text = TEXT.strip()
    assert 0 < len(text) <= MAX_CHARS, len(text)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
