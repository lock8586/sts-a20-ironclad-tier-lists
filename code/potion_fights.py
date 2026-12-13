"""STS-88: "Fights where it stands out" for each potion guide, from potion_fight_extract.py's sums (needs numpy).

    python potion_fights.py <clone of the public repo> --work work

Puts the section into <clone>/potions/*.md (replacing an earlier one). Then run charts.py on the clone.

A fight stands out for a potion when, of the fights entered with it in a slot, the share in which it was drunk is well
above its share in the other fights of the same act and type, at the same HP going in."""
from __future__ import annotations

import argparse
import pickle
from pathlib import Path

import numpy as np

from encounter_extract import N_HP
from guidelib import effect, num, signed, slug, table
from potion_fight_extract import STRATA

MIN_FIGHTS = 1000        # fights entered holding it
MIN_GAP = .05            # drunk at least 5 points more often than expected ...
MIN_ODDS = 1.5           # ... and at 1.5 times the odds
Z = 4.5                  # standard errors: about 1,800 potion-and-fight pairs are tested
ROOM = {"MONSTER": "hallway", "ELITE": "elite", "BOSS": "boss", "EVENT": "event fight"}
HEADING = "### Fights where it stands out"
BEFORE = "## Synergies and anti-synergies"
NEVER = {
    "Smoke Bomb": "The AI throws it in the first hallway or elite fight it carries it into, whatever the enemy (97 to "
                  "100% of the time in every hallway fight), and it cannot be used against a boss. What the escape is worth "
                  "cannot be measured with HP lost or deaths, because the fight is skipped.",
    "Fairy in a Bottle": "It is never drunk: it goes off by itself when the run would die.",
}


def titles(encs: list) -> list[tuple[str, str]]:
    """(title, page name) of each encounter, as encounter_guides.py makes them."""
    names = [k[2] for k in encs]
    out = []
    for act, room, name in encs:
        event = (names.count(name) > 1 and room == "EVENT") or name.endswith(" Event")
        name = name.removesuffix(" Event")
        out.append((f"{name} (event fight)" if event else name, slug(name) + ("-event" if event else "")))
    return out


class Sums:
    def __init__(self, work: Path):
        A = H = None
        for f in sorted(work.glob("f*.pkl")):
            d = pickle.loads(f.read_bytes())
            if A is None:
                self.encs, self.potions = d["encs"], d["potions"]
                A = np.zeros((len(self.encs) * STRATA, 4))
                H = np.zeros((len(self.encs) * STRATA, len(self.potions), 4))
            assert d["encs"] == self.encs and d["potions"] == self.potions, f
            A[d["keys"]] += d["all"]
            H[d["keys"]] += d["held"]
        if A is None:
            raise SystemExit(f"no potion_fight_extract.py output in {work}")
        NE, NP = len(self.encs), len(self.potions)
        self.A = A.reshape(NE, -1, 4)        # encounter, stratum, (n, died, net, net^2)
        self.H = H.reshape(NE, -1, NP, 4)    # encounter, stratum, potion, (n, died, net, drunk)
        by_band = lambda a: a.reshape(a.shape[0], N_HP, -1, *a.shape[2:]).sum(2)
        self.Ab, self.Hb = by_band(self.A), by_band(self.H)
        self.titles = titles(self.encs)

    def peers(self, e: int) -> list[int]:
        """The other fights of the same act and type; act 4 has one of each, so it is set against act 3."""
        act, room, _ = self.encs[e]
        return [i for i, k in enumerate(self.encs) if k[:2] == (3 if act == 4 else act, room) and i != e]

    def use(self, e: int, x: int) -> dict | None:
        n, drunk = self.Hb[e, :, x, 0], self.Hb[e, :, x, 3]
        N = n.sum()
        peers = self.peers(e)
        if N < MIN_FIGHTS or not peers:
            return None
        pn, pd = self.Hb[peers, :, x, 0].sum(0), self.Hb[peers, :, x, 3].sum(0)
        if not pn.sum():
            return None
        q = np.where(pn > 0, pd / np.maximum(pn, 1), pd.sum() / pn.sum())  # expected rate at each HP level
        seen, exp = drunk.sum() / N, float((n * q).sum() / N)
        var = (n * q * (1 - q)).sum() / N**2 + ((n / N) ** 2 * q * (1 - q) / np.maximum(pn, 1)).sum()
        return dict(n=N, seen=seen, exp=exp, se=float(np.sqrt(var)))

    def benefit(self, e: int, x: int) -> tuple[tuple[float, float], tuple[float, float]]:
        """((HP saved, se), (deaths avoided per 100, se)) for runs holding x in this fight, against runs holding other
        potions: matched on HP going in, floor, deck size and the number of slots filled."""
        A, H = self.A[e], self.H[e][:, x]
        band_of = np.arange(len(A)) // (len(A) // N_HP)
        t = self.Ab[e]  # band, (n, died, net, net^2)
        var = np.maximum(t[:, 3] / np.maximum(t[:, 0], 1) - (t[:, 2] / np.maximum(t[:, 0], 1)) ** 2, 1e-9)
        hp, deaths = [], []
        for s in np.nonzero(H[:, 0])[0]:
            (n, d, l, _), (h1, hd, hl, _) = A[s], H[s]
            p = d / n
            hp.append((h1, hl, n - h1, l - hl, var[band_of[s]]))
            deaths.append((h1, hd, n - h1, d - hd, max(p * (1 - p), 1e-9)))
        a, b = effect(hp), effect(deaths)
        return (-100 * a[0], 100 * a[1]), (-100 * b[0], 100 * b[1])

    def standouts(self, potion: str) -> list[dict]:
        x, out = self.potions.index(potion), []
        for e in range(len(self.encs)):
            u = self.use(e, x)
            if not u:
                continue
            seen, exp = u["seen"], u["exp"]
            odds = seen * (1 - exp) >= MIN_ODDS * exp * (1 - seen)
            if seen - exp >= MIN_GAP and odds and seen - exp >= Z * u["se"]:
                hp, deaths = self.benefit(e, x)
                out.append(dict(u, e=e, hp=hp, deaths=deaths))
        return sorted(out, key=lambda r: r["exp"] - r["seen"])


def verdict(hp: tuple, deaths: tuple) -> str:
    good = [x > 2 * se for x, se in (hp, deaths)]
    bad = [x < -2 * se for x, se in (hp, deaths)]
    if any(good):
        return "Mixed" if any(bad) else "Yes"
    return "No, worse" if any(bad) else "Not shown"


def section(S: Sums, potion: str) -> list[str]:
    rows = [] if potion in NEVER else S.standouts(potion)
    if not rows:
        return [HEADING, "", "**No fight stands out.** " + NEVER.get(potion, "It is drunk about as often in every fight as "
                "in other fights of the same act and type."), ""]
    body = []
    for r in rows:
        act, room, _ = S.encs[r["e"]]
        title, page = S.titles[r["e"]]
        body.append([f"[{title}](../enemies/{page}.md) (Act {act} {ROOM[room]})", f"{100 * r['seen']:.0f}%",
                     f"{100 * r['exp']:.0f}%", f"+{100 * (r['seen'] - r['exp']):.0f} ±{max(200 * r['se'], 1):.0f}",
                     num(r["n"]), signed(*r["hp"]), signed(*r["deaths"], 3), verdict(r["hp"], r["deaths"])])
    good = sum(verdict(r["hp"], r["deaths"]) == "Yes" for r in rows)
    if len(rows) == 1:
        lead = ("**1 fight stands out** as a place the AI turns to it; runs holding it "
                + ("also did" if good else "did not clearly do") + " better there than runs holding other potions.")
    else:
        lead = (f"**{len(rows)} fights stand out** as places the AI turns to it; in {good} of them, runs holding it also did "
                "better there than runs holding other potions.")
    out = [HEADING, "", lead, "",
           table(["Fight", "Drunk there", "Expected", "Difference", "n", "HP saved", "Deaths avoided per 100", "Beats other potions there?"],
                 body), "",
           "- **Drunk there / Expected:** of the fights entered with it in a slot, the share in which it was drunk, against "
           "its share in the other fights of that act and type at the same HP going in. Difference is in percentage points.",
           "- **HP saved** (points of max HP, healing counted) and **deaths avoided:** runs holding it in that fight against "
           "runs holding other potions, at the same HP, floor, deck size and number of potions. Positive is good. "
           "± = 2 standard errors. (Brackets) = cannot be told from zero.",
           "- **Beats other potions there?** Yes = better on HP or deaths and worse on neither; Mixed = better on one and "
           "worse on the other; No, worse = the AI reaches for it, yet another potion would have served better. Not shown "
           "= neither number can be told from zero. This is not a test against an empty slot."]
    notes = [S.titles[r["e"]][0] for r in rows if S.encs[r["e"]][0] == 4]
    if "The Heart" in notes:
        out.append("- **The Heart** is set against the Act 3 bosses. It is the last fight, so there is nothing left to save "
                   "a potion for.")
    if "Shield and Spear" in notes:
        out.append("- **Shield and Spear** is set against the Act 3 elites.")
    return out + [""]


def put(page: str, block: list[str]) -> str:
    lines = page.split("\n")
    end = lines.index(BEFORE)
    start = lines.index(HEADING) if HEADING in lines else end
    lines[start:end] = block
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("clone", type=Path)
    ap.add_argument("--work", type=Path, default=Path("work"))
    a = ap.parse_args()
    S = Sums(a.work)
    pairs = 0
    for potion in S.potions:
        p = a.clone / "potions" / f"{slug(potion)}.md"
        block = section(S, potion)
        lines = "\n".join(block).split("\n")
        for line in lines:  # every enemy link must exist
            if line.startswith("| [") and "../enemies/" in line:
                target = line.split("../enemies/")[1].split(")")[0]
                assert (a.clone / "enemies" / target).exists(), target
        p.write_text(put(p.read_text(encoding="utf-8"), block), encoding="utf-8", newline="\n")
        n = sum(line.startswith("| [") for line in lines)
        pairs += n
        print(f"{potion}: {n}")
    print(f"{len(S.potions)} potion pages, {pairs} standout fights")


if __name__ == "__main__":
    main()
