"""The potion data index_part.py does not keep, for one part (10,000 games): three parquet tables beside its own.

  potions_held       one row per snapshot: gid, floor, screen ('reward' = the floor's first card reward screen, 'shop' =
                     on entering a shop, 'fight' = a fight's first decision), fid (fights only; matches fights.fid),
                     potions (one entry per potion slot, null = empty)
  potion_drops       each potion a reward screen gave (fight drops, events, Neow): gid, floor, act, room, fid (the fight
                     on that floor it followed, else null), potion, taken, potions (the slots just before the screen). The
                     engine puts a reward potion straight into a free slot and lists it only when the slots are full, so
                     "given" = appeared in the slots at the screen, or still listed (taken = false)
  potion_use_detail  every potion used or discarded (potion_uses with more columns): gid, floor, act, fid and turn
                     (in combat only), hp, max_hp, in_combat, slot, potion, verb

Only those decisions are read from the replay, so the other tables stay as they are. gid is assigned as in
index_part.py. Run with sts-trace's venv (``-I``: the downloaded data is untrusted), one part, or all of them with
``index_all.py --script index_potions.py``:

    python -I index_potions.py --part data/p00 --out index_potions --check

--check also reports any potion used in a fight that was not held when the fight started (expected only in fights where
Entropic Brew, which fills the slots mid-fight, was drunk).
"""

from __future__ import annotations

import argparse
import os
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np
import polars as pl
from sts_env import layout as L
from sts_trace import Trace
from sts_trace import narrate as N
from sts_trace.replay import replay


def write(df: pl.DataFrame, out: Path, table: str, part: str) -> None:
    d = out / table
    d.mkdir(parents=True, exist_ok=True)
    tmp = d / f".{part}.tmp"
    df.write_parquet(tmp, compression="zstd", statistics=True)
    os.replace(tmp, d / f"{part}.parquet")


def index_potions(path: Path, out: Path, threads: int, chunk: int, check: bool, log=print, limit: int = 0) -> str:
    part = path.name
    pnum = int(part[1:])
    tr = Trace(str(path))
    K = tr.manifest["enums"]["decision_kind"]
    t_start = time.time()

    games = tr.games.filter(pl.col("complete")).sort("game").with_row_index("i")
    if limit:
        games = games.head(limit)
    games = games.with_columns((pl.lit(pnum * 10000, pl.Int64) + pl.col("i").cast(pl.Int64)).cast(pl.Int32).alias("gid"))
    dec = tr.decisions(["game", "t", "kind", "floor", "act", "room", "turn", "hp", "max_hp", "action", "in_combat", "x0"]).filter(
        pl.col("game").is_in(games["game"].implode())).sort(["game", "t"])
    dec = dec.join(games.select("game", "gid"), on="game", how="left", maintain_order="left")
    dec = dec.with_columns(pl.col("x0").cast(pl.Int32).cum_sum().over("gid").alias("fid"))
    first = lambda kind: (pl.col("kind") == K.index(kind)) & ((pl.col("kind") == K.index(kind)).cum_sum().over(["gid", "floor"]) == 1)
    use = (pl.col("action") >= L.USE_POTION_BASE) & (pl.col("action") < L.SELECT_CARD_BASE)  # (use or discard)
    dec = dec.with_columns(first("CARD_REWARD").alias("reward"), first("SHOP").alias("shop"), use.alias("used"),
                           (pl.col("kind") == K.index("COMBAT_REWARD")).alias("loot"),
                           pl.when(pl.col("x0")).then(pl.col("floor")).forward_fill().over("gid").alias("fight_floor"))
    before_loot = pl.col("loot").shift(-1).over("gid").fill_null(False)  # (the slots a reward screen started from)
    dec = dec.with_columns((pl.col("reward") | pl.col("shop") | pl.col("x0") | pl.col("used") | pl.col("loot")
                            | before_loot).alias("want"))
    rooms = tr.manifest["enums"]["room_symbol"]

    frames, uses, drops = [], [], {}
    gl = games["game"].to_list()
    for c0 in range(0, len(gl), chunk):
        keys = gl[c0:c0 + chunk]
        sub = dec.filter(pl.col("game").is_in(keys))
        rep = replay(tr, games=keys, rows=sub["want"].to_numpy(), tables=N.TABLES, num_threads=threads)
        rows = sub.filter(pl.col("want"))
        assert (rep.t == rows["t"].to_numpy()).all() and (rep.game == rows["game"].to_numpy()).all()
        ids = np.asarray(rep.tables["potions"])[:, :, N.ctx().col["potions"]["potion_id"]].astype(np.int64)
        slots = rows_slots(ids, rep)
        names = {int(i): N.name("potion", int(i)) if i > 0 else None for i in np.unique(ids)}
        held = [[names[i] for i in r[:n]] for r, n in zip(ids.tolist(), slots)]
        read_drops(rep, rows, held, rooms, drops)
        rows = rows.with_columns(pl.Series("potions", held, dtype=pl.List(pl.String)))
        for screen, flag in (("reward", "reward"), ("shop", "shop"), ("fight", "x0")):
            frames.append(rows.filter(pl.col(flag)).select(
                "gid", pl.col("floor").cast(pl.Int16), pl.lit(screen).alias("screen"),
                (pl.col("fid") if screen == "fight" else pl.lit(None, pl.Int32)).alias("fid"), "potions"))
        uses.append(rows.filter(pl.col("used") | pl.col("x0")).select(
            "gid", "floor", "act", "fid", "turn", "hp", "max_hp", "in_combat", "x0", "used", "action", "potions"))
        log(f"  {part}: {min(c0 + chunk, len(gl))}/{len(gl)} games replayed ({time.time() - t_start:.0f} s)")

    table = pl.concat(frames).sort(["gid", "floor", "screen", "fid"])
    write(table, out, "potions_held", part)
    u = pl.concat(uses)
    d = u.filter(pl.col("used")).with_columns((pl.col("action") >= L.DISCARD_POTION_BASE).alias("discard"))
    d = d.with_columns(pl.when(pl.col("discard")).then(pl.col("action") - L.DISCARD_POTION_BASE)
                       .otherwise((pl.col("action") - L.USE_POTION_BASE) // L.TARGETS_PER_SOURCE).alias("slot"))
    d = d.with_columns(pl.col("potions").list.get(pl.col("slot")).alias("potion"),
                       pl.when(pl.col("discard")).then(pl.lit("discard")).otherwise(pl.lit("use")).alias("verb"))
    detail = d.select(
        "gid", pl.col("floor").cast(pl.Int16), pl.col("act").cast(pl.Int8),
        pl.when(pl.col("in_combat")).then(pl.col("fid")).alias("fid"),
        pl.when(pl.col("in_combat")).then(pl.col("turn")).cast(pl.Int16).alias("turn"),
        pl.col("hp").cast(pl.Int16), pl.col("max_hp").cast(pl.Int16), "in_combat", pl.col("slot").cast(pl.Int8), "potion", "verb")
    write(detail, out, "potion_use_detail", part)

    loot = pl.DataFrame([(g, f, act, room, fid, p, i < taken, held)
                         for (g, f, fid_key), (act, room, fid, offered, taken_n, held) in drops.items()
                         for p, n in offered.items() for taken in (taken_n[p],) for i in range(n)], orient="row", schema={
        "gid": pl.Int32, "floor": pl.Int16, "act": pl.Int8, "room": pl.String, "fid": pl.Int32, "potion": pl.String,
        "taken": pl.Boolean, "potions": pl.List(pl.String)})
    write(loot, out, "potion_drops", part)

    note = (f"{table.height} snapshots, {loot.height} potions offered ({loot['taken'].sum()} taken), {detail.height} uses, "
            f"{detail['potion'].null_count()} from an empty slot")
    if check:
        used = d.filter(pl.col("in_combat") & ~pl.col("discard"))
        start = u.filter(pl.col("x0")).select("gid", "fid", pl.col("potions").alias("at_start"))
        used = used.join(start, on=["gid", "fid"], how="left")
        brew = used.filter(pl.col("potion") == "Entropic Brew").select("gid", "fid").unique().with_columns(brew=pl.lit(True))
        used = used.join(brew, on=["gid", "fid"], how="left")
        missing = used.filter(~pl.col("at_start").list.contains(pl.col("potion")))
        note += (f"; check: {used.height} potions used in fights, {missing.height} not held at the fight's start "
                 f"({missing.filter(pl.col('brew').is_null()).height} of them in fights without Entropic Brew)")
    (out / "_done").mkdir(parents=True, exist_ok=True)
    (out / "_done" / part).write_text(f"{time.time() - t_start:.0f} s {note}\n")
    return note


def read_drops(rep, rows: pl.DataFrame, held: list, rooms: list, drops: dict) -> None:
    """Adds one replay chunk's reward screens to drops: (gid, floor, fid) -> [act, room, fid, {potion: given},
    {potion: received}, slots before]. Received = what appeared in the slots since the decision before (less what that
    decision used or discarded); given = received so far plus what the screen still lists."""
    cols = ("gid", "t", "floor", "act", "room", "fid", "fight_floor", "action", "loot")
    prev = None  # (gid, t, slots, action)
    for i, (gid, t, floor, act, room, fid, ff, a, loot) in enumerate(rows.select(*cols).iter_rows()):
        last, prev = prev, (gid, t, held[i], a)
        if not loot or last is None or last[0] != gid or last[1] != t - 1:
            continue
        before, pa = list(last[2]), last[3]
        drank = None
        if L.USE_POTION_BASE <= pa < L.SELECT_CARD_BASE:
            slot = (pa - L.USE_POTION_BASE) // L.TARGETS_PER_SOURCE if pa < L.DISCARD_POTION_BASE else pa - L.DISCARD_POTION_BASE
            drank, before[slot] = before[slot], None
        gained = Counter(p for p in held[i] if p) - Counter(p for p in before if p)
        if drank == "Entropic Brew":  # (its potions are not a reward)
            gained = Counter()
        v = N.View(rep.tables, i)
        listed = Counter(v.option_label(j) for j, _ in v.option_rows("REWARD")
                         if N.raw_name("reward_type", v.opt(j, "content_id")) == "POTION")
        if not listed and not gained:
            continue
        rec = drops.get((gid, floor, fid))
        if rec is None:
            rec = drops[(gid, floor, fid)] = [act, rooms[room], fid if ff == floor else None, Counter(), Counter(), before]
        rec[4] += gained
        rec[3] |= listed + rec[4]


def rows_slots(ids: np.ndarray, rep) -> list[int]:
    """Potion slots per replayed row."""
    col = N.ctx().col["scalars"]["potion_slots"]
    return np.asarray(rep.tables["scalars"])[:, col].astype(int).clip(0, ids.shape[1]).tolist()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--part", required=True, help="a part folder (pNNN)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--chunk", type=int, default=500, help="games per replay call (memory)")
    ap.add_argument("--limit", type=int, default=0, help="first N games only (testing)")
    ap.add_argument("--check", action="store_true", help="test the slots against every potion used in a fight")
    a = ap.parse_args()
    t0 = time.time()
    note = index_potions(Path(a.part), Path(a.out), a.threads, a.chunk, a.check,
                         log=lambda s: print(s, file=sys.stderr, flush=True), limit=a.limit)
    print(f"{Path(a.part).name}: {time.time() - t0:.0f} s {note}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
