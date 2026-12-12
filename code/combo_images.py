"""STS-67: the pair tier-list images, from combo_lists.py's pairs.json (needs Pillow).

    python combo_images.py pairs.json <output folder> [--strength]

Writes pairs-card-relic.jpg and pairs-relic-relic.jpg (synergy). --strength also writes the "how much do the two add
together" version, which was drawn only to compare the two meanings.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

COL = {"S": "#ff7f7f", "A": "#ffbf7f", "B": "#ffdf7f", "BAD": "#b9a2ff"}
CUTS = (("S", 0, 8), ("A", 8, 20), ("B", 20, 32))  # places in the ranking
WORST = 16
CREDIT = "A20 Ironclad played by the Apotheosis AI, 5M games. Data: StS-Apotheosis (CC BY 4.0)."
KINDS = {"card+relic": "Card + relic", "relic+relic": "Relic + relic"}


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    for f in ("segoeuib.ttf", "DejaVuSans-Bold.ttf") if bold else ("segoeui.ttf", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default(size)


def fit(d, text: str, size: int, width: int, bold: bool = False):
    while size > 9 and d.textlength(text, font=font(size, bold)) > width:
        size -= 1
    return font(size, bold)


def draw(path: Path, title: str, subtitle: str, rows: list, notes: list, chip_w: int = 312) -> None:
    """rows: [(tier label, [(name, number line)])]"""
    W, TW, CH, G = 1400, 120, 62, 6
    per = (W - TW - G) // (chip_w + G)
    heights = [max(1, -(-len(items) // per)) * (CH + G) + G for _, items in rows]
    top, foot = 108, 30 + 24 * len(notes)
    img = Image.new("RGB", (W, top + sum(heights) + 2 * len(rows) + foot), "#17161a")
    d = ImageDraw.Draw(img)
    d.text((20, 14), title, font=fit(d, title, 40, W - 40, True), fill="#ffffff")
    d.text((20, 68), subtitle, font=fit(d, subtitle, 21, W - 40), fill="#b8b6c0")
    y = top
    for (label, items), h in zip(rows, heights):
        d.rectangle([0, y, TW - 1, y + h - 1], fill=COL[label])
        d.text((TW / 2, y + h / 2), label, font=font(38 if len(label) == 1 else 30, True), fill="#111111", anchor="mm")
        d.rectangle([TW, y, W, y + h - 1], fill="#222126")
        for k, (text, num) in enumerate(items):
            x, cy = TW + G + (k % per) * (chip_w + G), y + G + (k // per) * (CH + G)
            d.rounded_rectangle([x, cy, x + chip_w - 1, cy + CH - 1], 6, fill="#3b3945", outline="#55525f")
            d.text((x + chip_w / 2, cy + 21), text, font=fit(d, text, 19, chip_w - 10, True), fill="#f2f1f5", anchor="mm")
            d.text((x + chip_w / 2, cy + 45), num, font=fit(d, num, 15, chip_w - 10), fill="#b8b6c0", anchor="mm")
        y += h + 2
    for i, n in enumerate(notes):
        d.text((20, y + 10 + 24 * i), n, font=fit(d, n, 17, W - 40), fill="#8f8d98")
    img.save(path, quality=92)


def name(r: dict) -> str:
    a, b = sorted((r["a"], r["b"]), key=lambda x: x[0])  # card first
    return f"{a[1]} + {b[1]}"


def count(r: dict) -> str:
    n = sum(o["n"] for o in r["orders"])
    return f"n {n / 1e6:.1f}M" if n >= 1e6 else f"n {n // 1000}k"


def together(r: dict) -> float:
    return r["alone_a"] + r["alone_b"] + r["score"]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("pairs")
    ap.add_argument("out")
    ap.add_argument("--strength", action="store_true")
    a = ap.parse_args()
    P = json.loads(Path(a.pairs).read_text(encoding="utf-8"))
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for kind, label in KINDS.items():
        slug = "pairs-" + kind.replace("+", "-")
        ranked = sorted((r for r in P if r["kind"] == kind and r["clear"]), key=lambda r: -r["score"])
        good, bad = [r for r in ranked if r["score"] > 0], [r for r in ranked if r["score"] < 0]
        chip = lambda r: (name(r), f"{r['score']:+.2f} beyond the two alone  ·  {count(r)}")
        rows = [(t, [chip(r) for r in good[lo:hi]]) for t, lo, hi in CUTS]
        rows.append(("BAD", [chip(r) for r in bad[::-1][:WORST]]))
        draw(out / f"{slug}.jpg", f"Best and worst pairs: {label}",
             "Synergy: extra Heart wins per 100 from having BOTH, on top of what each does alone (per time taken).",
             [r for r in rows if r[1]],
             ["Only clearly non-zero pairs that agree between two halves of the games; numbers are pulled toward 0 for noise. "
              "n = offers measured.", "BAD = together they add less than the two do separately.", CREDIT])
        if a.strength:
            both = sorted((r for r in P if r["kind"] == kind and r["alone_a"] is not None and r["alone_b"] is not None),
                          key=lambda r: -together(r))
            chip = lambda r: (name(r), f"{together(r):+.2f} together ({r['score']:+.2f} synergy)  ·  {count(r)}")
            draw(out / f"{slug}-strength.jpg", f"Strongest pairs: {label}",
                 "Raw strength: what the first is worth + what the second is worth + any synergy.",
                 [(t, [chip(r) for r in both[lo:hi]]) for t, lo, hi in CUTS], [CREDIT])


if __name__ == "__main__":
    main()
