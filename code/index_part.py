"""Turn one part (10,000 games) of the Apotheosis 5M dataset into tidy parquet tables for DuckDB.

One replay pass (sts-trace, the self-sts engine) per chunk of games regenerates the screens the decisions only point at
(card names, relics, encounters, event buttons), with the public sts-trace reader. Output,
one file per table per part (``OUT/<table>/pNNN.parquet``, written atomically; ``OUT/_done/pNNN`` marks a part done):

  games         one row per game: outcome, Heart kill, where it ended, Neow choice
  floors        per game and floor: act, room, HP / max HP / gold / deck size / potion slots at the floor's first
                out-of-combat screen, keys held
  fights        per fight: encounter, monsters (names, and size: how many at the start), room, HP in / lowest / after, turns, damage, potions used, died
  card_rewards  every card reward screen: cards offered (screen order), the pick (or "(skip)" / "(Singing Bowl)")
  boss_relics   every boss relic screen: offered, the pick (or "(skip)")
  relic_rewards each relic offered as a combat/chest reward: taken, left for the Sapphire Key
  shop_items    each item on a shop's shelves (card / relic / potion / purge): price, affordable on entry, bought
  events        every real event / Neow choice (2+ buttons) in order (seq 0 = the first one at that floor)
  campfires     each campfire's choice (Rest, Smith, Lift, Toke, Dig, Recall)
  card_selects  every card picked on an out-of-combat grid (Smith upgrade, purge, transform, ...), with its purpose
  potion_uses   every potion used or discarded, in or out of combat
  relics        per game and relic: first and last floor it was held
  deck_changes  per game and floor: cards that entered (+n) / left (-n) the deck since the previous floor (upgrades
                show as Bash -1, Bash+ +1); the sum up to a floor is the deck there

Run with sts-trace's venv (``-I``: the downloaded data is untrusted):

    python -I index_part.py --part data/p00 --out index --threads 2
"""

from __future__ import annotations

import argparse
import os
import re
import sys
import time
from collections import Counter
from pathlib import Path

import numpy as np
import polars as pl
from sts_env import layout as L
from sts_trace import Trace
from sts_trace import describe as D
from sts_trace import narrate as N
from sts_trace.replay import replay

SKIP, BOWL = "(skip)", "(Singing Bowl)"
SCREEN_KINDS = ("NEOW", "EVENT", "COMBAT_REWARD", "CARD_REWARD", "BOSS_RELIC", "SHOP", "CAMPFIRE", "GRID_SELECT", "DECK_SELECT")


_CODES = re.compile(r"#[a-z]")


def button_label(raw: str, button: int, name: str) -> str:
    """An event's button name, told apart from its twins. Sensory Stone has three "[Recall]" buttons (add 1 / 2 / 3
    Colorless cards, the last two for HP), Ghosts two "[Accept]", Wheel of Change six "[Prize!]"/"[Prize?]": by name alone
    they were one choice. A repeated name gets its effect, 'Recall (Add 2 Colorless cards)'; '' when it is the only one."""
    opts = (N.event_options() or {}).get(raw) or []
    if not 0 <= button < len(opts):
        return name

    def head(t: str) -> str:
        m = re.match(r"\s*\[([^\]]*)\]", t)
        return m.group(1) if m else ""

    if sum(head(t) == name for t in opts) < 2:
        return name
    rest = _CODES.sub("", opts[button].split("]", 1)[-1])
    rest = re.sub(r"\s+", " ", rest).strip().split(".")[0].replace(" to your deck", "").strip()
    twins = {re.sub(r"\s+", " ", _CODES.sub("", t.split("]", 1)[-1])).strip().split(".")[0].replace(" to your deck", "").strip()
             for t in opts if head(t) == name}
    return f"{name} ({rest})" if rest and len(twins) == sum(head(t) == name for t in opts) else f"{name} #{button}"


def write(df: pl.DataFrame, out: Path, table: str, part: str) -> None:
    d = out / table
    d.mkdir(parents=True, exist_ok=True)
    tmp = d / f".{part}.tmp"
    df.write_parquet(tmp, compression="zstd", statistics=True)
    os.replace(tmp, d / f"{part}.parquet")


def index_part(path: Path, out: Path, threads: int, chunk: int, log=print, limit: int = 0) -> dict[str, int]:
    part = path.name
    pnum = int(part[1:])
    tr = Trace(str(path))
    enums = tr.manifest["enums"]
    kinds = enums["decision_kind"]
    rooms = enums["room_symbol"]
    outcomes = enums["outcome"]
    K = {k: kinds.index(k) for k in kinds}
    t_start = time.time()

    games = tr.games.filter(pl.col("complete")).sort("game").with_row_index("i")
    if limit:
        games = games.head(limit)
    games = games.with_columns((pl.lit(pnum * 10000, pl.Int64) + pl.col("i").cast(pl.Int64)).cast(pl.Int32).alias("gid"))
    gid_of = dict(zip(games["game"].to_list(), games["gid"].to_list()))

    cols = ["game", "t", "kind", "turn", "act", "floor", "action", "in_combat", "macro", "x0", "room", "hp", "max_hp",
            "gold", "deck_size", "potion_slots", "ruby", "emerald", "sapphire", "legal"]
    dec = tr.decisions(cols).filter(pl.col("game").is_in(games["game"].implode())).sort(["game", "t"])
    dec = dec.join(games.select("game", "gid"), on="game", how="left")

    # ---------------- tables from the decisions alone
    first = dec.group_by(["gid", "floor"], maintain_order=True).agg(
        pl.col("act").first(), pl.col("room").filter(pl.col("room") > 0).first().alias("room"))
    first_macro = dec.filter(pl.col("macro")).group_by(["gid", "floor"], maintain_order=True).first()
    floors = first.join(first_macro.select("gid", "floor", "t", "hp", "max_hp", "gold", "deck_size", "potion_slots",
                                           "ruby", "emerald", "sapphire"), on=["gid", "floor"], how="left")
    floors = floors.with_columns(pl.col("room").map_elements(lambda r: rooms[r], return_dtype=pl.String))

    # fights: a fight starts at an x0 row and runs to the last in-combat row before the next out-of-combat stretch
    d = dec.with_columns(pl.col("x0").cast(pl.Int32).cum_sum().over("gid").alias("fid"))
    d = d.filter(pl.col("fid") > 0)
    # rows after the fight's combat (its reward screens etc.) belong to the same fid until the next x0: hp_after is the
    # first out-of-combat row after a combat row
    is_pot = (pl.col("action") >= L.USE_POTION_BASE) & (pl.col("action") < L.DISCARD_POTION_BASE)
    fa = d.group_by(["gid", "fid"], maintain_order=True).agg(
        pl.col("t").filter(pl.col("x0")).first().alias("t0"),
        pl.col("floor").first(), pl.col("act").first(), pl.col("room").first(),
        pl.col("hp").filter(pl.col("x0")).first().cast(pl.Int16).alias("hp_in"),
        pl.col("max_hp").filter(pl.col("x0")).first().cast(pl.Int16).alias("max_hp"),
        pl.col("hp").filter(pl.col("in_combat")).min().cast(pl.Int16).alias("hp_min"),
        pl.col("hp").filter(~pl.col("in_combat")).first().cast(pl.Int16).alias("hp_after"),
        pl.col("turn").filter(pl.col("in_combat")).max().cast(pl.Int16).alias("turns"),
        (is_pot & pl.col("in_combat")).sum().cast(pl.Int16).alias("potions_used"),
        pl.col("t").filter(pl.col("in_combat")).max().alias("t_last"))
    last_dec = dec.group_by("gid").agg(pl.col("in_combat").last().alias("ended_in_combat"), pl.col("t").max().alias("t_end"),
                                       *[pl.col(c).last().alias("last_" + c) for c in ("hp", "max_hp", "gold", "deck_size")])
    g2 = games.join(last_dec, on="gid", how="left").with_columns(
        pl.col("outcome").map_elements(lambda c: outcomes[c], return_dtype=pl.String).alias("outcome_name"))
    died = set(g2.filter(~pl.col("heart_killed") & pl.col("ended_in_combat") & (pl.col("outcome_name") == "DEATH"))["gid"].to_list())
    last_fid = fa.group_by("gid").agg(pl.col("fid").max().alias("last_fid"))
    fa = fa.join(last_fid, on="gid").with_columns(
        ((pl.col("fid") == pl.col("last_fid")) & pl.col("gid").is_in(list(died))).alias("died"))
    fa = fa.with_columns((pl.col("hp_in") - pl.col("hp_min")).clip(lower_bound=0).cast(pl.Int16).alias("damage"),
                         pl.col("room").map_elements(lambda r: rooms[r], return_dtype=pl.String))

    # ---------------- replay: the rows whose screens we read
    snap = first_macro.select("gid", "t", pl.lit(True).alias("snap"))
    dec = dec.join(snap, on=["gid", "t"], how="left").with_columns(pl.col("snap").fill_null(False))
    want_kind = pl.col("kind").is_in([K[k] for k in SCREEN_KINDS])
    want = (pl.col("snap") | pl.col("x0") | (want_kind & ~(pl.col("kind").is_in([K["GRID_SELECT"], K["DECK_SELECT"]]) & pl.col("in_combat")))
            | ((pl.col("action") >= L.USE_POTION_BASE) & (pl.col("action") < L.SELECT_CARD_BASE)))
    dec = dec.with_columns(want.alias("want"))

    R = {k: [] for k in ("fight_names", "card_rewards", "boss_relics", "relic_rewards", "shop_items", "events",
                         "campfires", "card_selects", "potion_uses", "snap")}
    gl = games["game"].to_list()
    for c0 in range(0, len(gl), chunk):
        keys = gl[c0:c0 + chunk]
        sub = dec.filter(pl.col("game").is_in(keys))
        rep = replay(tr, games=keys, rows=sub["want"].to_numpy(), tables=N.TABLES, num_threads=threads)
        rows = sub.filter(pl.col("want"))
        assert (rep.t == rows["t"].to_numpy()).all() and (rep.game == rows["game"].to_numpy()).all()
        read_screens(rep, rows, K, R)
        log(f"  {part}: {min(c0 + chunk, len(gl))}/{len(gl)} games replayed ({time.time() - t_start:.0f} s)")

    # ---------------- assemble
    fights = fa.join(pl.DataFrame(R["fight_names"], schema=["gid", "t0", "encounter", "monsters", "size"], orient="row"),
                     on=["gid", "t0"], how="left")
    fights = fights.select("gid", "fid", "floor", "act", "room", "encounter", "monsters", "size", "hp_in", "max_hp", "hp_min",
                           "hp_after", "damage", "turns", "potions_used", "died")

    # deck and relics from the per-floor snapshots
    deck_rows, relic_first = [], {}
    prev: dict[int, Counter] = {}
    for gid, floor, deck, relics in sorted(R["snap"]):
        before = prev.get(gid, Counter())
        for c in set(before) | set(deck):
            n = deck.get(c, 0) - before.get(c, 0)
            if n:
                deck_rows.append((gid, floor, c, n))
        prev[gid] = deck
        for r in relics:
            f = relic_first.get((gid, r))
            relic_first[(gid, r)] = (floor, floor) if f is None else (f[0], floor)

    neow = {}
    for e in R["events"]:
        if e[3] == "Neow" and e[4] == 0:
            neow.setdefault(e[0], e[5])
    gout = g2.select("gid", pl.lit(pnum, pl.Int16).alias("part"), pl.col("game").alias("seed"), "outcome_name",
                     "heart_killed", "win", "act", "floor", pl.col("last_hp").alias("hp"), pl.col("last_max_hp").alias("max_hp"),
                     pl.col("last_gold").alias("gold"), pl.col("last_deck_size").alias("deck_size"), "ended_in_combat",
                     pl.col("t_end").alias("decisions")).rename({"outcome_name": "outcome"})
    gout = gout.join(pl.DataFrame({"gid": list(neow), "neow": list(neow.values())}, schema={"gid": pl.Int32, "neow": pl.String}),
                     on="gid", how="left")

    S = pl.String
    tables = {
        "games": gout,
        "floors": floors.drop("t"),
        "fights": fights,
        "card_rewards": pl.DataFrame(R["card_rewards"], orient="row", schema={
            "gid": pl.Int32, "floor": pl.Int16, "act": pl.Int8, "room": S, "offered": pl.List(S), "choice": S,
            "hp": pl.Int16, "max_hp": pl.Int16, "gold": pl.Int32, "deck_size": pl.Int16}),
        "boss_relics": pl.DataFrame(R["boss_relics"], orient="row", schema={
            "gid": pl.Int32, "floor": pl.Int16, "act": pl.Int8, "offered": pl.List(S), "choice": S}),
        "relic_rewards": pl.DataFrame(R["relic_rewards"], orient="row", schema={
            "gid": pl.Int32, "floor": pl.Int16, "act": pl.Int8, "room": S, "relic": S, "taken": pl.Boolean,
            "sapphire_key": pl.Boolean}),
        "shop_items": pl.DataFrame(R["shop_items"], orient="row", schema={
            "gid": pl.Int32, "floor": pl.Int16, "act": pl.Int8, "item_type": S, "item": S, "price": pl.Int32,
            "affordable": pl.Boolean, "bought": pl.Boolean, "gold_on_entry": pl.Int32}),
        "events": pl.DataFrame(R["events"], orient="row", schema={
            "gid": pl.Int32, "floor": pl.Int16, "act": pl.Int8, "event": S, "seq": pl.Int16, "choice": S,
            "options": pl.Int16, "hp": pl.Int16, "max_hp": pl.Int16, "gold": pl.Int32, "deck_size": pl.Int16,
            "button": pl.Int16}),
        "campfires": pl.DataFrame(R["campfires"], orient="row", schema={
            "gid": pl.Int32, "floor": pl.Int16, "act": pl.Int8, "choice": S, "hp": pl.Int16, "max_hp": pl.Int16}),
        "card_selects": pl.DataFrame(R["card_selects"], orient="row", schema={
            "gid": pl.Int32, "floor": pl.Int16, "act": pl.Int8, "purpose": S, "source": S, "card": S}),
        "potion_uses": pl.DataFrame(R["potion_uses"], orient="row", schema={
            "gid": pl.Int32, "floor": pl.Int16, "act": pl.Int8, "in_combat": pl.Boolean, "potion": S, "verb": S}),
        "relics": pl.DataFrame([(g, r, a, b) for (g, r), (a, b) in relic_first.items()], orient="row", schema={
            "gid": pl.Int32, "relic": S, "first_floor": pl.Int16, "last_floor": pl.Int16}),
        "deck_changes": pl.DataFrame(deck_rows, orient="row", schema={
            "gid": pl.Int32, "floor": pl.Int16, "card": S, "delta": pl.Int16}),
    }
    counts = {}
    for name, df in tables.items():
        write(df, out, name, part)
        counts[name] = df.height
    (out / "_done").mkdir(parents=True, exist_ok=True)
    (out / "_done" / part).write_text(f"{time.time() - t_start:.0f} s {counts}\n")
    return counts


def read_screens(rep, rows: pl.DataFrame, K: dict, R: dict) -> None:
    """Fills R's lists from one replay chunk (rows: the wanted decisions, aligned with the replay's)."""
    mc, rc, cc = N.ctx().col["monsters"], N.ctx().col["relics"], N.ctx().col["cards"]
    cards_seen: dict = {}  # (gid, floor, offer) -> row (a reopened screen keeps its last choice: sts-trace guide 02's rule)
    boss_seen: dict = {}
    rewards: dict = {}  # (gid, floor) -> [act, room, offered relics (ordered), taken, sapphire]
    shops: dict = {}  # (gid, floor) -> [act, gold on entry, {(type, item): [price, affordable]}, bought set]
    camp: dict = {}
    ev_seq: Counter = Counter()
    cols = ("gid", "floor", "act", "kind", "action", "legal", "hp", "max_hp", "gold", "deck_size", "in_combat", "x0",
            "snap", "room", "t")
    for i, (gid, floor, act, kind, a, legal, hp, mhp, gold, dsz, inc, x0, snap, room, t) in enumerate(rows.select(*cols).iter_rows()):
        v = None
        if snap:
            v = N.View(rep.tables, i)
            relics = [N.name("relic", r[rc["relic_id"]]) for r in rep.tables["relics"][i] if int(r[rc["relic_id"]]) > 0]
            R["snap"].append((gid, floor, v.deck(), relics))
        if x0:
            start = [N.name("monster", r[mc["monster_id"]]) for r in rep.tables["monsters"][i]
                     if int(r[mc["monster_id"]]) > 0 and int(r[mc["hp"]]) > 0]  # (narrate.View.alive's rule)
            R["fight_names"].append((gid, t, D.encounter(rep.tables, i), sorted(set(start)), len(start)))
        if L.USE_POTION_BASE <= a < L.SELECT_CARD_BASE:
            v = v or N.View(rep.tables, i)
            if a < L.DISCARD_POTION_BASE:
                slot, verb = (a - L.USE_POTION_BASE) // L.TARGETS_PER_SOURCE, "use"
            else:
                slot, verb = a - L.DISCARD_POTION_BASE, "discard"
            R["potion_uses"].append((gid, floor, act, bool(inc), v.potion(slot), verb))
            continue  # (a potion used at a screen: the screen stays)
        choose = a - L.CHOOSE_OPTION_BASE if L.CHOOSE_OPTION_BASE <= a < L.CONFIRM else None
        if kind in (K["EVENT"], K["NEOW"]):
            if legal < 2 or choose is None:
                continue
            v = v or N.View(rep.tables, i)
            if v.option_kind(choose) == "EVENT":
                raw = N.raw_name("event", v.opt(choose, "content_id"))
                ev = N.display("event", raw)
                button = v.opt(choose, "p0")
                label = N.button_text(raw, button)
                label = button_label(raw, button, label.strip("[]")) if label else v.option_label(choose)
            elif v.option_kind(choose) == "NEOW":
                ev, label, button = "Neow", v.option_label(choose), -1
            else:
                continue
            seq = ev_seq[(gid, floor, kind)]
            ev_seq[(gid, floor, kind)] += 1
            R["events"].append((gid, floor, act, ev, seq, label, legal, hp, mhp, gold, dsz, button))
        elif kind == K["CARD_REWARD"]:
            v = v or N.View(rep.tables, i)
            offer = v.offer("OFFER_REWARD")
            if not offer:
                continue
            if L.SELECT_CARD_BASE <= a < L.CHOOSE_OPTION_BASE:
                choice = v.card(v.cards[a - L.SELECT_CARD_BASE])
            elif choose is not None and v.option_kind(choose) == "SINGING_BOWL":
                choice = BOWL
            else:
                choice = SKIP
            cards_seen[(gid, floor, offer)] = (gid, floor, act, N.ctx().enums["room_symbol"][room],
                                               list(offer), choice, hp, mhp, gold, dsz)
        elif kind == K["BOSS_RELIC"]:
            v = v or N.View(rep.tables, i)
            offer = [v.option_label(r) for r, _ in v.option_rows("BOSS_RELIC")]
            if not offer:
                continue
            ch = v.option_label(choose) if choose is not None and v.option_kind(choose) == "BOSS_RELIC" else SKIP
            boss_seen[(gid, floor)] = (gid, floor, act, offer, ch)
        elif kind == K["COMBAT_REWARD"]:
            v = v or N.View(rep.tables, i)
            rw = rewards.setdefault((gid, floor), [act, N.ctx().enums["room_symbol"][room], [], set(), False])
            for j, _ in v.option_rows("REWARD"):
                rt = N.raw_name("reward_type", v.opt(j, "content_id"))
                if rt == "RELIC":
                    lab = v.option_label(j)
                    if lab not in rw[2]:
                        rw[2].append(lab)
                    if choose == j:
                        rw[3].add(lab)
                elif rt == "SAPPHIRE_KEY" and choose == j:
                    rw[4] = True
        elif kind == K["SHOP"]:
            v = v or N.View(rep.tables, i)
            sh = shops.setdefault((gid, floor), [act, gold, {}, set()])
            shelf = sh[2]
            for j, _ in v.option_rows("SHOP_RELIC"):
                shelf.setdefault(("relic", v.option_label(j)), [v.opt(j, "p0"), (v.opt(j, "p0") or 0) <= gold])
            for j, _ in v.option_rows("SHOP_POTION"):
                shelf.setdefault(("potion", v.option_label(j)), [v.opt(j, "p0"), (v.opt(j, "p0") or 0) <= gold])
            for j, _ in v.option_rows("SHOP_PURGE"):
                shelf.setdefault(("purge", "card removal"), [v.opt(j, "p0"), (v.opt(j, "p0") or 0) <= gold])
            for r in v.cards_at("OFFER_SHOP"):
                p = int(r[cc["price"]])
                shelf.setdefault(("card", v.card(r)), [p, p <= gold])
            if choose is not None:
                k = v.option_kind(choose)
                if k in ("SHOP_RELIC", "SHOP_POTION"):
                    sh[3].add(("relic" if k == "SHOP_RELIC" else "potion", v.option_label(choose)))
                elif k == "SHOP_PURGE":
                    sh[3].add(("purge", "card removal"))
            elif L.SELECT_CARD_BASE <= a < L.CHOOSE_OPTION_BASE:
                r = v.cards[a - L.SELECT_CARD_BASE]
                if N.enum("loc", r[cc["loc"]]) == "OFFER_SHOP":
                    sh[3].add(("card", v.card(r)))
        elif kind == K["CAMPFIRE"]:
            if choose is None:
                continue
            v = v or N.View(rep.tables, i)
            if v.option_kind(choose) == "CAMPFIRE":
                camp[(gid, floor)] = (gid, floor, act, v.option_label(choose), hp, mhp)
        elif kind in (K["GRID_SELECT"], K["DECK_SELECT"]) and not inc:
            if not L.SELECT_CARD_BASE <= a < L.CHOOSE_OPTION_BASE:
                continue
            v = v or N.View(rep.tables, i)
            purpose = N.enum("select_purpose", v.at("select_purpose"))
            src = N.enum("select_source_kind", v.at("select_source_kind"))
            R["card_selects"].append((gid, floor, act, purpose, src, v.card(v.cards[a - L.SELECT_CARD_BASE])))
    R["card_rewards"].extend(cards_seen.values())
    R["boss_relics"].extend(boss_seen.values())
    R["campfires"].extend(camp.values())
    for (gid, floor), (act, room, offered, taken, key) in rewards.items():
        for r in offered:
            R["relic_rewards"].append((gid, floor, act, room, r, r in taken, bool(key) and r not in taken))
    for (gid, floor), (act, gold0, shelf, bought) in shops.items():
        for (typ, item), (price, ok) in shelf.items():
            R["shop_items"].append((gid, floor, act, typ, item, price, bool(ok), (typ, item) in bought, gold0))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--part", required=True, help="a part folder (pNNN)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--chunk", type=int, default=500, help="games per replay call (memory)")
    ap.add_argument("--limit", type=int, default=0, help="first N games only (testing)")
    a = ap.parse_args()
    t0 = time.time()
    counts = index_part(Path(a.part), Path(a.out), a.threads, a.chunk, log=lambda s: print(s, file=sys.stderr, flush=True), limit=a.limit)
    print(f"{Path(a.part).name}: {time.time() - t0:.0f} s {counts}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
