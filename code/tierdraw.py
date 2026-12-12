"""Draws a tier list as a .jpg."""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFont

COL = {"S": "#ff7f7f", "A": "#ffbf7f", "B": "#ffdf7f", "C": "#ffff7f", "D": "#bfff7f", "F": "#7fbfff", "BAD": "#b9a2ff", "Situ-\national": "#b9a2ff", "Skip": "#cccccc",
       "3+": "#ff7f7f", "2": "#ffbf7f", "1": "#ffdf7f", "0": "#7fbfff", "?": "#cccccc"}
CREDIT = "A20 Ironclad played by the Apotheosis AI, 5M games. Data: StS-Apotheosis (CC BY 4.0)."
CUTS = [("S", 1.5), ("A", .7), ("B", .15), ("C", -.4), ("D", -1.1), ("F", -1e9)]  # in standard deviations of the list
FONTS = {False: ("segoeui.ttf", "DejaVuSans.ttf", "Arial.ttf"), True: ("segoeuib.ttf", "DejaVuSans-Bold.ttf", "Arial Bold.ttf")}


def F(size, bold=False):
    for name in FONTS[bold]:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default(size)


def fit(d, text, size, width, bold=False):
    while size > 9 and d.textlength(text, font=F(size, bold)) > width:
        size -= 1
    return F(size, bold)


def tiers(items, chip, grey=False):
    """items: dicts with "extra" and "se". chip(item) -> (name, numbers). Items within 2 standard errors of 0 cannot be told
    from an average offer: greyed in place with grey=True, otherwise moved to the end of C."""
    sd = float(np.std([x["extra"] for x in items])) or 1.0
    rows = {t: [] for t, _ in CUTS}
    unclear = lambda x: abs(x["extra"]) < 2 * x["se"]
    for x in sorted(items, key=lambda x: (not grey and unclear(x), -x["extra"])):
        t = "C" if unclear(x) and not grey else next(t for t, c in CUTS if x["extra"] / sd > c)
        rows[t].append((*chip(x), grey and unclear(x)))
    return [(t, rows[t]) for t, _ in CUTS if rows[t]]


def unclear_note(grey):
    return "Greyed = too close to zero to tell." if grey else "Items too close to zero to tell apart sit at the end of C."


def draw(path, title, subtitle, rows, notes, chip_w=176):
    """rows: [(tier label, [(text, number text, faded)])]"""
    W, TW, CH, G = 1400, 120, 58, 6
    per = (W - TW - G) // (chip_w + G)
    heights = [max(1, -(-len(items) // per)) * (CH + G) + G for _, items in rows]
    top, foot = 108, 30 + 24 * len(notes)
    img = Image.new("RGB", (W, top + sum(heights) + 2 * len(rows) + foot), "#17161a")
    d = ImageDraw.Draw(img)
    d.text((20, 14), title, font=fit(d, title, 40, W - 40, True), fill="#ffffff")
    d.text((20, 68), subtitle, font=fit(d, subtitle, 21, W - 40), fill="#b8b6c0")
    y = top
    for (label, items), h in zip(rows, heights):
        d.rectangle([0, y, TW - 1, y + h - 1], fill=COL.get(label, "#cccccc"))
        d.text((TW / 2, y + h / 2), label, font=F(38 if len(label) < 3 else 34 if len(label) < 5 else 24, True), fill="#111111", anchor="mm", align="center")
        d.rectangle([TW, y, W, y + h - 1], fill="#222126")
        for k, (text, num, faded) in enumerate(items):
            x, cy = TW + G + (k % per) * (chip_w + G), y + G + (k // per) * (CH + G)
            d.rounded_rectangle([x, cy, x + chip_w - 1, cy + CH - 1], 6, fill="#2a2930" if faded else "#3b3945", outline="#55525f")
            d.text((x + chip_w / 2, cy + 20), text, font=fit(d, text, 19, chip_w - 10, True), fill="#8f8d98" if faded else "#f2f1f5", anchor="mm")
            d.text((x + chip_w / 2, cy + 43), num, font=fit(d, num, 15, chip_w - 10), fill="#77757f" if faded else "#b8b6c0", anchor="mm")
        y += h + 2
    for i, n in enumerate(notes):
        d.text((20, y + 10 + 24 * i), n, font=fit(d, n, 17, W - 40), fill="#8f8d98")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    img.save(path, quality=92)
