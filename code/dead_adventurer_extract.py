"""STS-96: every Dead Adventurer screen of one part (10,000 games), with what event_screens.py does not keep: which
elite the event drew, the relics held on each screen (so a search's find can be told apart: relic or nothing) and the
probability the network gave each button.

Writes OUT/pNN.parquet. With --merge it instead puts all of OUT's parts together with the fights into one pickle of
whole visits for dead_adventurer.py. Run with sts-trace's venv (``-I``: the downloaded data is untrusted), one part or many:

    .venv/bin/python -I dead_adventurer_extract.py --data DATA --index INDEX --out OUT p00 p01 ...
    .venv/bin/python -I dead_adventurer_extract.py --index INDEX --out OUT --merge dead.pkl

gid is assigned as in index_part.py. INDEX is only read for event_screens/ (which floors held the event).
"""

from __future__ import annotations

import argparse
import math
import pickle
import time
from collections import Counter
from pathlib import Path

import polars as pl
from sts_env import layout as L
from sts_trace import Trace
from sts_trace import narrate as N
from sts_trace.replay import replay

EVENT = "Dead Adventurer"
STATE = ("hp", "max_hp", "gold", "deck_size")


def part(data: Path, index: str, out: Path, name: str, threads: int) -> str:
    t0 = time.time()
    tr = Trace(str(data / name))
    K = tr.manifest["enums"]["decision_kind"]
    games = tr.games.filter(pl.col("complete")).sort("game").with_row_index("i")
    games = games.with_columns((pl.lit(int(name[1:]) * 10000, pl.Int64) + pl.col("i").cast(pl.Int64)).cast(pl.Int32).alias("gid"))
    at = pl.read_parquet(f"{index}/event_screens/{name}.parquet").filter(pl.col("event") == EVENT).select("gid", "floor").unique()
    games = games.filter(pl.col("gid").is_in(at["gid"].implode()))
    keys = games["game"].implode()
    dec = tr.decisions(["game", "t", "kind", "floor", "act", "action", *STATE]).filter(pl.col("game").is_in(keys)).sort(["game", "t"])
    dec = dec.join(games.select("game", "gid"), on="game", how="left", maintain_order="left")
    choose = (pl.col("action") >= L.CHOOSE_OPTION_BASE) & (pl.col("action") < L.CONFIRM)  # (not a potion drink)
    screen = dec.join(at.with_columns(pl.lit(True).alias("here")), on=["gid", "floor"], how="left", maintain_order="left")
    want = ((screen["kind"] == K.index("EVENT")) & screen.select(choose).to_series() & screen["here"].fill_null(False)).to_numpy()
    rows = dec.filter(pl.Series(want))
    pol = pl.read_parquet(data / name / "policy.parquet").join(rows.select("game", "t"), on=["game", "t"], how="semi")
    pol = {(g, t): dict(zip(a, p)) for g, t, a, p in pol.select("game", "t", "legal_idx", "pi").iter_rows()}

    found = []
    gl = games["game"].to_list()
    wanted = dec.with_columns(pl.Series("want", want))
    for c0 in range(0, len(gl), 500):
        sub = wanted.filter(pl.col("game").is_in(gl[c0:c0 + 500]))
        rep = replay(tr, games=gl[c0:c0 + 500], rows=sub["want"].to_numpy(), tables=N.TABLES, num_threads=threads)
        here = sub.filter(pl.col("want"))
        assert (rep.t == here["t"].to_numpy()).all() and (rep.game == here["game"].to_numpy()).all()
        rc = N.ctx().col["relics"]
        cols = ("game", "t", "gid", "floor", "act", "action", *STATE)
        for i, (game, t, gid, floor, act, a, *state) in enumerate(here.select(*cols).iter_rows()):
            v = N.View(rep.tables, i)
            pick = a - L.CHOOSE_OPTION_BASE
            if v.option_kind(pick) != "EVENT" or N.display("event", N.raw_name("event", v.opt(pick, "content_id"))) != EVENT:
                continue
            shown = [j for j, _ in v.option_rows("EVENT")]
            lp = pol.get((game, t), {})
            # the elite: the entity the Search / Continue / Fight buttons name
            enemy = next((N.name("encounter", v.opt(j, "p5")) for j in shown if v.opt(j, "p4") > 0 and v.opt(j, "p5") > 0), None)
            relics = [N.name("relic", r[rc["relic_id"]]) for r in rep.tables["relics"][i] if int(r[rc["relic_id"]]) > 0]
            found.append((gid, floor, act, t, v.opt(pick, "p0"), [v.opt(j, "p0") for j in shown],
                          [math.exp(lp[L.CHOOSE_OPTION_BASE + j]) if L.CHOOSE_OPTION_BASE + j in lp else 0.0 for j in shown],
                          enemy, relics, *state))
        print(f"  {name}: {min(c0 + 500, len(gl))}/{len(gl)} games ({time.time() - t0:.0f} s)", flush=True)

    schema = {"gid": pl.Int32, "floor": pl.Int16, "act": pl.Int8, "t": pl.Int32, "button": pl.Int16,
              "buttons": pl.List(pl.Int16), "p": pl.List(pl.Float32), "enemy": pl.String, "relics": pl.List(pl.String)}
    schema |= {c: pl.Int32 for c in STATE}
    out.mkdir(parents=True, exist_ok=True)
    tmp = out / f".{name}.tmp"
    pl.DataFrame(found, orient="row", schema=schema).write_parquet(tmp, compression="zstd")
    tmp.replace(out / f"{name}.parquet")
    return f"{name}: {len(found)} screens, {time.time() - t0:.0f} s"


# button numbers (the game's)
SEARCH, LEAVE, FIGHT, CONTINUE = 0, 1, 2, 3
FIELDS = ("act", "floor", "hp", "max_hp", "gold", "deck_size", "enemy", "steps", "fight")
# steps: one per time it could search or leave: (pick "S"/"L", HP, the network's probability of searching, what the
# search turned up: "G" gold, "R" relic, "N" nothing, "E" the elite woke, None when it left). fight: (HP lost, died).


def visit(rows: list[dict], fight: tuple | None) -> tuple:
    steps = []
    for i, r in enumerate(rows):
        if len(r["buttons"]) != 2:  # "Fight", or the closing "Leave": no choice
            continue
        p = {b: q for b, q in zip(r["buttons"], r["p"])}
        search = p.get(SEARCH, p.get(CONTINUE, 0.0))
        share = search / (search + p[LEAVE]) if search + p[LEAVE] else 0.0
        if r["button"] == LEAVE:
            steps.append(("L", r["hp"], share, None))
            continue
        after = rows[i + 1]  # (every search is followed by another screen of the event)
        if list(after["buttons"]) == [FIGHT]:
            found = "E"
        elif Counter(after["relics"]) - Counter(r["relics"]):
            found = "R"
        else:
            found = "G" if after["gold"] > r["gold"] else "N"
        steps.append(("S", r["hp"], share, found))
    first = rows[0]
    return (first["act"], first["floor"], first["hp"], first["max_hp"], first["gold"], first["deck_size"], first["enemy"],
            tuple(steps), fight)


def merge(index: str, out: Path, to: Path) -> None:
    visits = []
    names = sorted(p.stem for p in out.glob("p*.parquet"))
    for name in names:
        fights = {(g, f): (dmg, died) for g, f, dmg, died in pl.read_parquet(f"{index}/fights/{name}.parquet").filter(
            pl.col("room") == "EVENT").select("gid", "floor", "damage", "died").iter_rows()}
        rows = pl.read_parquet(out / f"{name}.parquet").sort(["gid", "floor", "t"])
        for (gid, floor), g in rows.group_by(["gid", "floor"], maintain_order=True):
            g = g.to_dicts()
            woke = any(list(r["buttons"]) == [FIGHT] for r in g)
            visits.append(visit(g, fights.get((gid, floor)) if woke else None))
    with open(to, "wb") as fh:
        pickle.dump(dict(fields=FIELDS, parts=len(names), visits=visits), fh, protocol=4)
    print(f"{len(visits)} visits from {len(names)} parts -> {to}")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("parts", nargs="*")
    ap.add_argument("--data", type=Path)
    ap.add_argument("--merge", type=Path, help="write the pickle of whole visits here")
    ap.add_argument("--index", required=True)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--threads", type=int, default=2)
    a = ap.parse_args()
    if a.merge:
        merge(a.index, a.out, a.merge)
        return 0
    for name in a.parts:
        if not (a.out / f"{name}.parquet").exists():
            print(part(a.data, a.index, a.out, name, a.threads), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
