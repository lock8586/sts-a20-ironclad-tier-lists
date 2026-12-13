"""STS-65: every event screen of one part (10,000 games), with what index_part.py does not keep.

index_part.py's events table drops single-button screens (unless a potion could be used there) and does not store the
buttons on screen. This pass reads only the event decisions and writes OUT/event_screens/pNNN.parquet:

  gid, floor, act, seq (0 = first event screen on that floor), event, button (raw button number), choice (its label),
  shown (the labels on screen, greyed-out ones labelled "Locked ..." included) and buttons (their raw numbers),
  hp, max_hp, gold, deck_size before the choice and hp2, max_hp2, gold2, deck_size2 at the game's next decision

Every row also has boss: the act's boss, which the map shows from the start of the act (known even to runs that never
reached it). And OUT/event_visits/pNNN.parquet has one row per visit (a floor's event): gid, floor, event, boss, and
what the visit changed between its first screen and the next floor: cards_in, cards_out, relics_in, relics_out (null
when the run ended on the event's floor).

gid is assigned as in index_part.py. Run with sts-trace's venv (``-I``: the downloaded data is untrusted), many parts with
index_all.py --script event_screens.py:

    .venv/bin/python -I event_screens.py --part DATA/p00 --out OUT
"""

from __future__ import annotations

import argparse
import os
import sys
import time
from collections import Counter
from pathlib import Path

import polars as pl
from sts_env import layout as L
from sts_trace import Trace
from sts_trace import narrate as N
from sts_trace.replay import replay

sys.path.append(str(Path(__file__).resolve().parent))
STATE = ("hp", "max_hp", "gold", "deck_size")


def event_screens(path: Path, out: Path, threads: int, chunk: int, log=print, limit: int = 0) -> str:
    from index_part import button_label  # (the same twin-button names as the events table)

    part = path.name
    pnum = int(part[1:])
    tr = Trace(str(path))
    K = tr.manifest["enums"]["decision_kind"]
    t_start = time.time()
    games = tr.games.filter(pl.col("complete")).sort("game").with_row_index("i")
    if limit:
        games = games.head(limit)
    games = games.with_columns((pl.lit(pnum * 10000, pl.Int64) + pl.col("i").cast(pl.Int64)).cast(pl.Int32).alias("gid"))
    dec = tr.decisions(["game", "t", "kind", "floor", "act", "action", "macro", *STATE]).filter(
        pl.col("game").is_in(games["game"].implode())).sort(["game", "t"])
    dec = dec.join(games.select("game", "gid"), on="game", how="left", maintain_order="left")
    dec = dec.with_columns(*[pl.col(c).shift(-1).over("gid").alias(c + "2") for c in STATE])
    choose = (pl.col("action") >= L.CHOOSE_OPTION_BASE) & (pl.col("action") < L.CONFIRM)  # (not a potion drink)
    dec = dec.with_columns(((pl.col("kind") == K.index("EVENT")) & choose).alias("event"))
    # what a visit left behind: the first out-of-combat screen of a later floor (in combat the deck is split into piles)
    floors = dec.group_by(["gid", "floor"], maintain_order=True).agg(
        pl.col("t").filter(pl.col("macro")).first(), pl.col("event").any())
    after = floors.with_columns(pl.col("t").backward_fill().shift(-1).over("gid").alias("t_after")).filter(
        pl.col("event") & pl.col("t_after").is_not_null()).select("gid", pl.col("t_after").alias("t"), pl.lit(True).alias("after"))
    dec = dec.join(after, on=["gid", "t"], how="left", maintain_order="left").with_columns(pl.col("after").fill_null(False))
    dec = dec.with_columns((pl.col("event") | pl.col("after")).alias("want"))

    found, visits = [], []
    names: dict[int, str | None] = {}

    def boss_name(i: int) -> str | None:
        if i not in names:
            names[i] = N.display("encounter", N.raw_name("encounter", i)) if i > 0 else None
        return names[i]

    gl = games["game"].to_list()
    for c0 in range(0, len(gl), chunk):
        sub = dec.filter(pl.col("game").is_in(gl[c0:c0 + chunk]))
        rep = replay(tr, games=gl[c0:c0 + chunk], rows=sub["want"].to_numpy(), tables=N.TABLES, num_threads=threads)
        rows = sub.filter(pl.col("want"))
        assert (rep.t == rows["t"].to_numpy()).all() and (rep.game == rows["game"].to_numpy()).all()
        seq: Counter = Counter()
        cols = ("gid", "floor", "act", "action", "event", "after", *STATE, *[c + "2" for c in STATE])
        bosses = rep.tables["scalars"][:, N.ctx().col["scalars"]["act_boss_id"]].astype(int).tolist()
        rc = N.ctx().col["relics"]
        open_: dict = {}  # gid -> [floor, event, boss, deck, relics] of the visit not yet closed

        def holds(i: int, v) -> tuple[Counter, Counter]:
            return Counter(v.deck()), Counter(N.name("relic", r[rc["relic_id"]]) for r in rep.tables["relics"][i]
                                              if int(r[rc["relic_id"]]) > 0)

        def close(gid: int, now: tuple | None) -> None:
            floor, name, boss, deck, relics = open_.pop(gid)
            diff = [None] * 4 if now is None else [sorted((now[0] - deck).elements()), sorted((deck - now[0]).elements()),
                                                   sorted((now[1] - relics).elements()), sorted((relics - now[1]).elements())]
            visits.append((gid, floor, name, boss, *diff))

        for i, (gid, floor, act, a, is_event, is_after, *state) in enumerate(rows.select(*cols).iter_rows()):
            v = N.View(rep.tables, i)
            if is_after and gid in open_:
                close(gid, holds(i, v))
            if not is_event:
                continue
            pick = a - L.CHOOSE_OPTION_BASE
            if v.option_kind(pick) != "EVENT":
                continue
            raw = N.raw_name("event", v.opt(pick, "content_id"))

            def label(row: int) -> str:
                button = v.opt(row, "p0")
                text = N.button_text(raw, button)
                return button_label(raw, button, text.strip("[]")) if text else v.option_label(row)

            shown = [j for j, _ in v.option_rows("EVENT")]
            boss = boss_name(bosses[i])
            if not seq[(gid, floor)]:
                open_[gid] = [floor, N.display("event", raw), boss, *holds(i, v)]
            found.append((gid, floor, act, seq[(gid, floor)], N.display("event", raw), v.opt(pick, "p0"), label(pick),
                          [label(j) for j in shown], [v.opt(j, "p0") for j in shown], *state, boss))
            seq[(gid, floor)] += 1
        for gid in list(open_):
            close(gid, None)
        log(f"  {part}: {min(c0 + chunk, len(gl))}/{len(gl)} games replayed ({time.time() - t_start:.0f} s)")

    schema = {"gid": pl.Int32, "floor": pl.Int16, "act": pl.Int8, "seq": pl.Int16, "event": pl.String,
              "button": pl.Int16, "choice": pl.String, "shown": pl.List(pl.String), "buttons": pl.List(pl.Int16)}
    schema |= {c + s: pl.Int32 for s in ("", "2") for c in STATE} | {"boss": pl.String}
    table = pl.DataFrame(found, orient="row", schema=schema)
    d = out / "event_screens"
    d.mkdir(parents=True, exist_ok=True)
    table.write_parquet(d / f".{part}.tmp", compression="zstd", statistics=True)
    os.replace(d / f".{part}.tmp", d / f"{part}.parquet")
    lists = pl.List(pl.String)
    d = out / "event_visits"
    d.mkdir(parents=True, exist_ok=True)
    pl.DataFrame(visits, orient="row", schema={"gid": pl.Int32, "floor": pl.Int16, "event": pl.String, "boss": pl.String,
                                               "cards_in": lists, "cards_out": lists, "relics_in": lists,
                                               "relics_out": lists}).write_parquet(d / f".{part}.tmp", compression="zstd")
    os.replace(d / f".{part}.tmp", d / f"{part}.parquet")
    note = f"{table.height} event screens, {len(visits)} visits"
    (out / "_done").mkdir(parents=True, exist_ok=True)
    (out / "_done" / part).write_text(f"{time.time() - t_start:.0f} s {note}\n")
    return note


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--part", required=True, help="a part folder (pNNN)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--chunk", type=int, default=500, help="games per replay call (memory)")
    ap.add_argument("--limit", type=int, default=0, help="first N games only (testing)")
    a = ap.parse_args()
    t0 = time.time()
    note = event_screens(Path(a.part), Path(a.out), a.threads, a.chunk,
                         log=lambda s: print(s, file=sys.stderr, flush=True), limit=a.limit)
    print(f"{Path(a.part).name}: {time.time() - t0:.0f} s {note}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
