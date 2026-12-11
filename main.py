#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive — make.fun entry.

Writes exactly one line (at most 160 characters) to /output/entry.txt.
The line names three cheap ingredients — cabbage, butter, lemon — and
the one trick that makes them taste like fine dining: charring the
cabbage dry and undisturbed before any fat touches it, so the edges
blacken and sweeten instead of steaming, then basting in browned butter.
"""

import os
from pathlib import Path

# Candidate lines considered, each naming three cheap ingredients plus
# one trick. The cabbage line won: the cheapest ingredient of the three
# undergoes the biggest transformation, and the dry-char-then-baste
# sequence is specific enough to cook from without a recipe.
CANDIDATES = [
    "Char thick cabbage wedges 4 minutes a side in a dry, hot pan until "
    "black-edged, then baste in nutty browned butter and lemon: smoky, "
    "sweet, silky inside.",
    "Sear torn mushrooms undisturbed in a ripping-hot dry pan until deeply "
    "browned, then toss with foaming butter and thyme: meaty, crisp-edged, "
    "restaurant-rich.",
    "Crisp chicken thighs skin-down, untouched for 12 minutes, then spoon "
    "over garlic butter and lemon: shattering skin, juicy meat, pan sauce "
    "in seconds.",
]

LINE = CANDIDATES[0]
MAX_CHARS = 160
INGREDIENTS = ("cabbage", "butter", "lemon")


def check_gate(line: str) -> None:
    """Fail loudly rather than submit a line outside the bounty gate."""
    assert "\n" not in line, "entry must be a single line"
    assert 0 < len(line) <= MAX_CHARS, f"line is {len(line)} chars, max {MAX_CHARS}"
    lowered = line.lower()
    for ingredient in INGREDIENTS:
        assert ingredient in lowered, f"line never names the {ingredient}"


def main() -> None:
    check_gate(LINE)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    # Create the output directory if needed; never delete it.
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")

    # Read back and re-verify what actually landed on disk.
    written = output.read_text(encoding="utf-8").rstrip("\n")
    assert written == LINE, "written entry does not match the chosen line"
    check_gate(written)
    print(f"Wrote {len(LINE)}-character line to {output}: {LINE}")


if __name__ == "__main__":
    main()
