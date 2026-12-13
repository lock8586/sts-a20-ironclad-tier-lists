"""STS-88 ad-hoc study: does the AI really throw Smoke Bomb the first chance it gets?

    python smoke_bomb_study.py counts > counts.json          (needs duckdb; --index is the parquet index)
    python smoke_bomb_study.py build <clone> --work work --counts counts.json

`build` writes studies/smoke-bomb.md, its chart and its Pages copy into a clone of the public repo, keeping the other
studies. --work is potion_fight_extract.py's output. Run charts.py afterwards for the front page. Does not commit or push."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PAGE = "smoke-bomb"
TITLE = "Does the AI really throw Smoke Bomb at once?"


def counts(index: str) -> None:
    import duckdb

    con = duckdb.connect()
    con.execute("SET threads TO 2")
    con.execute("SET memory_limit = '2GB'")
    con.execute("SET enable_progress_bar = false")
    for t in ("potions_held", "potion_use_detail"):
        con.execute(f"CREATE VIEW {t} AS SELECT * FROM read_parquet('{index}/{t}/*.parquet')")
    con.execute("""CREATE TEMP TABLE u AS SELECT gid, fid, turn, hp * 1.0 / max_hp AS hp FROM potion_use_detail
        WHERE in_combat AND verb = 'use' AND potion = 'Smoke Bomb'""")
    one = lambda sql: con.execute(sql).fetchone()
    print(json.dumps(dict(
        throws=one("SELECT count(*) FROM u")[0],
        turn1=one("SELECT count(*) FILTER (turn = 1) FROM u")[0],
        hp=list(one("SELECT count(*) FILTER (hp < .3), count(*) FILTER (hp >= .3 AND hp < .6), count(*) FILTER (hp >= .6) FROM u")),
        games=one("""SELECT count(DISTINCT gid) FROM potions_held
            WHERE screen = 'fight' AND list_contains(potions, 'Smoke Bomb')""")[0])))


def build(clone: Path, work: Path, numbers: Path) -> None:
    import charts
    from guidelib import num, table
    from potion_fights import ROOM, Sums

    C, S = json.loads(numbers.read_text()), Sums(work)
    x = S.potions.index("Smoke Bomb")
    held, drunk = S.Hb[:, :, x, 0].sum(1), S.Hb[:, :, x, 3].sum(1)

    def share(k: list[int]) -> tuple[float, float]:
        return 100 * drunk[k].sum() / held[k].sum(), held[k].sum()

    rooms = []
    for room, label in (("MONSTER", "Hallway"), ("ELITE", "Elite"), ("EVENT", "Event fight"), ("BOSS", "Boss")):
        rooms.append((label, *share([e for e, k in enumerate(S.encs) if k[1] == room])))
    text = {label: ("0%" if not s else f"{s:.1f}%") for label, s, _ in rooms}

    data = []
    for label, s, n in rooms:
        v = charts.Num(f"{s:.1f}")
        v.text = v.full = text[label]
        data.append((label, v, True, num(n), f"{label}: thrown in {text[label]} of fights, n {num(n)}", "", False))
    pic = charts.bars("Fight", data, "n", what="How often it was thrown")

    enemies = []
    for e, (act, room, _) in enumerate(S.encs):
        if room in ("MONSTER", "ELITE") and held[e]:
            title, page = S.titles[e]
            enemies.append((100 * drunk[e] / held[e], f"[{title}](../enemies/{page}.md)", f"Act {act} {ROOM[room]}", held[e]))
    enemies.sort(key=lambda r: (r[0], -r[3]))
    hallway = [r[0] for r in enemies if r[2].endswith("hallway")]

    n_hp = sum(C["hp"])
    lines = [
        f"# {TITLE}", "",
        "[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human", "",
        "[Smoke Bomb](../potions/smoke-bomb.md) escapes a fight that is not a boss fight, and gives up its card, gold and "
        "other rewards. You might expect it to be kept for a fight that looks deadly.", "",
        "## The short answer", "",
        f"**Yes. It throws it in the first fight it can leave, almost always on turn 1.** Of the hallway and elite fights "
        f"it walked into holding one, it threw it in {text['Hallway']} and {text['Elite']}.", "",
        "![How often it was thrown](charts/smoke-bomb-fights.svg)", "",
        table(["Fight entered holding it", "Fights", "Thrown"], [[l, num(n), text[l]] for l, _, n in rooms]), "",
        f"- **On turn 1:** {100 * C['turn1'] / C['throws']:.1f}% of {num(C['throws'])} throws.",
        f"- **Not as a rescue:** {100 * C['hp'][2] / n_hp:.0f}% of throws are at 60% HP or more, and "
        f"{100 * C['hp'][0] / n_hp:.1f}% under 30%.",
        f"- **Whatever the enemy:** every hallway fight is between {min(hallway):.0f}% and {max(hallway):.0f}%.",
        "- **Bosses:** it cannot be used. That includes the event fights that are boss fights, which is why event fights "
        "are lower.", "",
        "## Is that a mistake?", "",
        "This study cannot say. What the games do show:", "",
        "- Getting a Smoke Bomb as a fight drop, against getting another potion, costs about 1.9 Heart wins per 100 runs, "
        "the worst of the 33 potions ([Smoke Bomb guide](../potions/smoke-bomb.md#rating)).",
        "- The AI almost never buys one in a shop.", "",
        "That cost can come from the potion itself (skipping a fight skips its rewards) or from how early the AI uses it. "
        "Telling the two apart needs the same games replayed with the bomb held back for elites or low HP. That has not "
        "been run.", "",
        "## By enemy", "",
        table(["Enemy", "Fight", "Thrown", "Fights entered holding it"],
              [[name, kind, f"{s:.1f}%", num(n)] for s, name, kind, n in enemies]), "",
        "## Method", "",
        f"All 5,000,000 games; {num(C['games'])} of them carried a Smoke Bomb into at least one fight. Counted per fight: "
        "was one in a potion slot at the first decision, and was one used during it. These are plain counts of what the "
        "AI did, not a comparison.", "",
        "Code: [smoke_bomb_study.py](../code/smoke_bomb_study.py), "
        "[potion_fight_extract.py](../code/potion_fight_extract.py).",
    ]

    md = []  # the tables are folded away: the first repeats the chart, the second is long
    for l in lines:
        md += charts.details(l.split("\n")) if l.startswith("|") else [l]
    (clone / "studies" / "charts").mkdir(parents=True, exist_ok=True)
    charts.write(clone / "studies" / "charts" / f"{PAGE}-fights.svg", pic)
    charts.write(clone / "studies" / f"{PAGE}.md", "\n".join(md) + "\n")

    def href(target: str) -> str:
        path = target.split("#")[0]
        if path.startswith(("../potions/", "../enemies/")):
            return target.replace(".md", ".html")
        if "/" not in path:
            return target.replace(".md", ".html")
        return charts.REPO + target[3:]

    flat = []  # one line each, except the chart: to_html passes it through only as a single piece
    for l in md:
        flat += [pic] if l.startswith("![") else l.split("\n")
    charts.write(clone / "docs" / "studies" / f"{PAGE}.html", charts.to_html(flat, href, TITLE))

    index = clone / "studies" / "README.md"
    s = index.read_text(encoding="utf-8").rstrip("\n")
    if f"]({PAGE}.md)" not in s:
        s += (f"\n- **[{TITLE}]({PAGE}.md)**: how soon the AI escapes a fight with it, against which enemies, and at what "
              "HP.")
    charts.write(index, s + "\n")
    charts.write(clone / "docs" / "studies" / "README.html",
                 charts.to_html(s.split("\n"), href, "Ad-hoc studies: A20 Ironclad"))

    front = clone / "README.md"
    s = front.read_text(encoding="utf-8")
    line = f"- [{TITLE}](studies/{PAGE}.md)\n"
    if line not in s:
        head = s.index("## [Ad-hoc Studies]")
        end = s.index("\n## ", head + 5)
        block = s[head:end].rstrip("\n")
        s = s[:head] + block + "\n" + line + s[end:]
    charts.write(front, s)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("counts").add_argument("--index", default="index")
    b = sub.add_parser("build")
    b.add_argument("clone", type=Path)
    b.add_argument("--work", type=Path, default=Path("work"))
    b.add_argument("--counts", type=Path, default=Path("counts.json"))
    a = ap.parse_args()
    counts(a.index) if a.cmd == "counts" else build(a.clone, a.work, a.counts)
