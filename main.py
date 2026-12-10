#!/usr/bin/env python3
"""Sauvage at Home: one DIY recipe.

Writes the original inspired-by Dior Sauvage recipe to /output/entry.txt.
Deterministic, standard library only.
"""

import hashlib
import os

# Sealed-scorer gate: entry must be 1-1000 chars of non-whitespace text.
MIN_CHARS = 1
MAX_CHARS = 1000

ENTRY = (
    "Sauvage at Home \u2014 an original inspired-by recipe, not Dior's formula.\n"
    "\n"
    "Concentrate (100 drops total, ≈ 5 ml; ×4 gives 20 ml). Mix base first, then heart, then top last "
    "so the bergamot stays bright: ambroxan 12 drops, vanilla absolute 10, "
    "cedarwood 8, lavender 22, Sichuan pepper 8, star anise 6, nutmeg 4, "
    "rosemary 2, Calabrian bergamot (bergapten-free/FCF) 28. "
    "Stir in a clean glass bottle.\n"
    "\n"
    "Macerate: seal and rest 3 weeks in a cool, dark place, "
    "shaking gently every 3 days.\n"
    "\n"
    "Dilute: add 80 ml perfumer's alcohol (190-proof ethanol) to 20 ml "
    "concentrate for 100 ml at 20% \u2014 a true EDP. Chill 24 h, filter if "
    "cloudy, rest 48 h, then bottle.\n"
    "\n"
    "Safety: patch-test on your inner arm and wait 24 h; alcohol is "
    "flammable \u2014 no flame or heat nearby; mix in a ventilated room; "
    "store sealed, cool and dark, away from children; skip before strong sun.\n"
)


def main():
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
        raise SystemExit(
            "entry fails 1-1000 char gate: %d chars" % len(ENTRY)
        )
    os.makedirs("/output", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    # Read back and verify: what landed on disk must be byte-identical.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != data:
        raise SystemExit("read-back mismatch on /output/entry.txt")
    print(
        "wrote + verified /output/entry.txt: %d chars, sha256 %s"
        % (len(ENTRY), hashlib.sha256(written).hexdigest())
    )


if __name__ == "__main__":
    main()

