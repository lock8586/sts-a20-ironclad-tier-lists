"""STS-89: what each Ironclad card's upgrade changes, read from the game's own jar (numbers from the card classes,
wording from localization/eng/cards.json).

    python upgrade_text.py <desktop-1.0.jar> upgrade_text.json      (needs a JDK's javap on PATH or in $JAVAP)

(Numbers that only show in the wording, such as Vulnerable stacks, are left to the two texts.) The output is committed beside this script; rerun only if the game changes."""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import zipfile

PKG = "com.megacrit.cardcrawl.cards.red."
FIELDS = {"baseDamage": "Damage", "baseBlock": "Block", "baseMagicNumber": "M", "magicNumber": "M"}
CALLS = {"upgradeDamage": "baseDamage", "upgradeBlock": "baseBlock", "upgradeMagicNumber": "baseMagicNumber"}


def pushed(line: str) -> int | None:
    m = re.search(r"\b(?:iconst_(m1|\d)|[bs]ipush\s+(-?\d+))", line)
    return None if not m else (-1 if m[1] == "m1" else int(m[1] if m[1] is not None else m[2]))


def method(code: str, head: str) -> list[str]:
    start = code.index(head)
    end = code.find("\n\n", start)
    return code[start:end if end > 0 else len(code)].split("\n")


def read_class(code: str, name: str) -> dict:
    # (the constructor that names the card's picture is the real one; Searing Blow has a second that only calls it)
    ctor = next(m for head in (f"public {PKG}{name}();", f"public {PKG}{name}(int);") if head in code
                for m in [method(code, head)] if any("// String red/" in x for x in m))
    base: dict = {}
    after_image = False
    for i, line in enumerate(ctor):
        if "// String red/" in line:
            after_image = True
        elif after_image and "cost" not in base and pushed(line) is not None:
            base["cost"] = pushed(line)
        m = re.search(r"putfield .*// Field (\w+):", line)
        if m and pushed(ctor[i - 1]) is not None:
            base[m[1]] = pushed(ctor[i - 1])
    kind = re.search(r"CardType\.(\w+):", "\n".join(ctor))[1].title()
    up = dict(base)
    body = method(code, "public void upgrade();")
    new_text = False
    for i, line in enumerate(body):
        m = re.search(r"// Method (upgrade\w+):", line)
        if m and m[1] in CALLS:
            field = CALLS[m[1]]
            n = pushed(body[i - 1])
            if n is None:  # Searing Blow: 4 + times already upgraded
                n = 4
            up[field] = up.get(field, 0) + n
        elif m and m[1] == "upgradeBaseCost":
            up["cost"] = pushed(body[i - 1])
        m = re.search(r"putfield .*// Field (exhaust|isInnate|isEthereal|selfRetain|cost):", line)
        if m and pushed(body[i - 1]) is not None:
            up[m[1]] = pushed(body[i - 1])
        new_text |= "UPGRADE_DESCRIPTION" in line
    return dict(type=kind, base=base, up=up, new_text=new_text)


def render(text: str, values: dict) -> str:
    for mark, fields in (("!D!", ("baseDamage",)), ("!B!", ("baseBlock",)), ("!M!", ("baseMagicNumber", "magicNumber"))):
        v = next((values[f] for f in fields if f in values), None)
        if v is not None:
            text = text.replace(mark, str(v))
    text = text.replace("[R]", "[Energy]").replace("*", "").replace(" NL ", " ")
    text = re.sub(r"\s+([.,])", r"\1", " ".join(text.split()))
    assert "!" not in text.replace("! ", ""), text
    return text


def changes(c: dict) -> list[str]:
    base, up = c["base"], c["up"]
    out = []
    if up.get("cost") != base.get("cost"):
        out.append(f"Cost {base['cost']} → {up['cost']}")
    for f, label in (("baseDamage", "Damage"), ("baseBlock", "Block")):
        if up.get(f) != base.get(f):
            out.append(f"{label} {base[f]} → {up[f]}")
    for f, word in (("exhaust", "Exhaust"), ("isInnate", "Innate"), ("isEthereal", "Ethereal")):
        if up.get(f, 0) != base.get(f, 0):
            out.append(f"{'Gains' if up.get(f) else 'No longer has'} {word}")
    return out


def main() -> None:
    jar, out = sys.argv[1], sys.argv[2]
    javap = os.environ.get("JAVAP") or shutil.which("javap")
    with zipfile.ZipFile(jar) as z:
        strings = json.loads(z.read("localization/eng/cards.json").decode("utf-8-sig"))
        classes = sorted(n[:-6].split("/")[-1] for n in z.namelist()
                         if n.startswith("com/megacrit/cardcrawl/cards/red/") and n.endswith(".class") and "$" not in n)
    cards = {}
    for cls in classes:
        code = subprocess.run([javap, "-c", "-p", "-constants", "-classpath", jar, PKG + cls],
                              capture_output=True, text=True, check=True).stdout
        key = re.search(r'ID = "([^"]+)"', code)[1]
        s = strings[key]
        c = read_class(code, cls)
        upgraded_desc = s.get("UPGRADE_DESCRIPTION") if c["new_text"] else None
        name = s["NAME"]
        cards[name] = dict(type=c["type"], cost=c["base"]["cost"], cost_up=c["up"]["cost"],
                           text=render(s["DESCRIPTION"], c["base"]),
                           text_up=render(upgraded_desc or s["DESCRIPTION"], c["up"]), changes=changes(c))
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(cards, f, indent=1, ensure_ascii=False, sort_keys=True)
    print(len(cards), "cards ->", out)


if __name__ == "__main__":
    main()
