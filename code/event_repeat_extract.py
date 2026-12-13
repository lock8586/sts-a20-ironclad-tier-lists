"""STS-77: whole visits to the events where a button can be pressed again and again (Knowing Skull, Scrap Ooze,
Dead Adventurer).

One record per visit: the state on arrival and every press in order. From event_screens.py's output and the index,
for event_repeat.py. Run with a venv that has polars (-I: the data is downloaded):

    python -I event_repeat_extract.py --events work/index_events --index index --out work/repeat.pkl
"""
from __future__ import annotations

import argparse
import pickle
from pathlib import Path

import polars as pl

SKULL, OOZE, DEAD = "Knowing Skull", "Scrap Ooze", "Dead Adventurer"
# button numbers (the game's) -> a letter per press
CODES = {SKULL: {4: "P", 5: "G", 3: "C", 7: "L"}, OOZE: {0: "R", 4: "R", 3: "L"}, DEAD: {0: "S", 3: "S", 1: "L"}}
ARRIVAL_RELICS = ("Sozu", "Tungsten Rod", "Ectoplasm", "Bloody Idol")


def part(events: str, index: str, name: str) -> list[tuple]:
    s = pl.read_parquet(f"{events}/event_screens/{name}.parquet").filter(pl.col("event").is_in([SKULL, OOZE, DEAD]))
    s = s.sort(["gid", "floor", "seq"])
    gids = s["gid"].unique()
    at = s.select("gid", "floor").unique()

    slots = {(g, f): n for g, f, n in pl.read_parquet(f"{index}/floors/{name}.parquet").join(at, on=["gid", "floor"])
             .select("gid", "floor", "potion_slots").iter_rows()}
    # potions: the last fight, reward or shop screen before the event's floor
    held = pl.read_parquet(f"{index}/potions_held/{name}.parquet").with_row_index("row").join(at, on="gid", suffix="_ev")
    held = held.filter(pl.col("floor") < pl.col("floor_ev")).sort("row").group_by(["gid", "floor_ev"]).agg(
        pl.col("potions").last())
    potions = {(g, f): sum(p is not None for p in ps) for g, f, ps in held.iter_rows()}
    relics: dict = {}
    for g, r, first in pl.read_parquet(f"{index}/relics/{name}.parquet").filter(
            pl.col("gid").is_in(gids.implode()) & pl.col("relic").is_in(ARRIVAL_RELICS)).select(
            "gid", "relic", "first_floor").iter_rows():
        relics[g, r] = first
    # Dead Adventurer: the elite fight a search can start, and the relic (from a search or the fight's rewards)
    fights = {(g, f): (enc, dmg, died) for g, f, enc, dmg, died in pl.read_parquet(f"{index}/fights/{name}.parquet").filter(
        pl.col("room") == "EVENT").join(at, on=["gid", "floor"]).select("gid", "floor", "encounter", "damage", "died").iter_rows()}
    found = {(g, f) for g, f, r in pl.read_parquet(f"{events}/event_visits/{name}.parquet").filter(
        pl.col("event") == DEAD).select("gid", "floor", "relics_in").iter_rows() if r}
    heart = dict(pl.read_parquet(f"{index}/games/{name}.parquet").filter(pl.col("gid").is_in(gids.implode())).select(
        "gid", "heart_killed").iter_rows())

    visits: dict = {}
    cols = ("gid", "floor", "act", "event", "button", "shown", "hp", "max_hp", "gold", "hp2", "gold2")
    for gid, floor, act, event, button, shown, hp, max_hp, gold, hp2, gold2 in s.select(*cols).iter_rows():
        v = visits.get((gid, floor))
        if v is None:
            v = visits[gid, floor] = [event, act, floor, hp, max_hp, gold, [], False, None]
        code = CODES[event].get(button)
        if event == OOZE and shown == ["Leave"]:  # only Leave left: the relic came out, unless the AI had walked away
            v[7] = bool(v[6]) and v[6][-1][0] == "R"
            continue
        if event == DEAD and len(shown) < 2:  # ("Fight", and the closing "Leave": no choice)
            continue
        if code is None:  # (Knowing Skull's opening "Continue" and closing "Leave")
            continue
        lost = None if hp2 is None else hp - hp2
        v[6].append((code, hp, lost, gold, None if gold2 is None else gold2 - gold))

    out = []
    for (gid, floor), (event, act, _, hp, max_hp, gold, presses, success, _) in visits.items():
        fight = None
        if event == DEAD:
            fight, success = fights.get((gid, floor)), (gid, floor) in found
        held_ = tuple(r for r in ARRIVAL_RELICS if relics.get((gid, r), 10**6) <= floor)
        out.append((event, act, floor, hp, max_hp, gold, slots.get((gid, floor)), potions.get((gid, floor), 0),
                    held_, success, bool(heart[gid]), "".join(p[0] for p in presses), tuple(p[1:] for p in presses), fight))
    return out


FIELDS = ("event", "act", "floor", "hp", "max_hp", "gold", "slots", "potions", "relics", "got_relic", "heart", "seq",
          "presses", "fight")  # fight: (monster, HP lost, died) or None  # presses: (hp before, hp lost, gold before, gold gained) for each letter of seq


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--events", required=True, help="event_screens.py's output folder")
    ap.add_argument("--index", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    names = sorted(p.stem for p in Path(f"{a.events}/event_screens").glob("p*.parquet"))
    visits = []
    for i, name in enumerate(names):
        visits += part(a.events, a.index, name)
        if i % 50 == 49:
            print(f"{i + 1}/{len(names)} parts, {len(visits)} visits", flush=True)
    with open(a.out, "wb") as fh:
        pickle.dump(dict(fields=FIELDS, parts=len(names), visits=visits), fh, protocol=4)
    print(f"{len(visits)} visits from {len(names)} parts -> {a.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
