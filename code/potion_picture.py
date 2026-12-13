"""Draws the tier list picture that leads the potion front page, from that page's own tier tables.

    python potion_picture.py <clone folder of the public repo>

Reads potions/README.md and writes images/potions.jpg. Needs pillow + numpy, and tierdraw.py from the clone's code/."""
import re
import sys
from pathlib import Path


def rows_of(page: str) -> list[tuple]:
    """[(tier, [(potion, "+1.30 ±0.04 · rare", faded)])] from the "### Tier X" tables."""
    rows, tier = [], None
    for line in page.split("\n"):
        if line.startswith("#"):
            m = re.fullmatch(r"### Tier (\w)", line)
            tier = m[1] if m else None
            if tier:
                rows.append((tier, []))
        m = re.match(r"\| \[([^\]]+)\]\([^)]+\) \| ([^|]+) \|.*\| (\w+) \|$", line)
        if tier and m:
            value = m[2].strip()
            rows[-1][1].append((m[1], f"{value.strip('()')} · {m[3]}", value.startswith("(")))
    return rows


def main() -> None:
    repo = Path(sys.argv[1]).resolve()
    sys.path.append(str(repo / "code"))
    import tierdraw

    rows = rows_of((repo / "potions" / "README.md").read_text(encoding="utf-8"))
    assert sum(len(r) for _, r in rows) >= 30, "could not read the tier tables"
    tierdraw.draw(str(repo / "images" / "potions.jpg"), "Potions: which one do you want to drop?",
                  "Extra Heart kills per 100 runs whose fight dropped it, against dropping another potion. A20 Ironclad.", rows,
                  ["The game picks which potion drops, not the AI. 0 = the average potion.", tierdraw.unclear_note(True),
                   tierdraw.CREDIT], chip_w=206)
    print(repo / "images" / "potions.jpg")


if __name__ == "__main__":
    main()
