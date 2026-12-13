"""STS-73: replay every game that held a Ritual Dagger and log, per fight, the dagger's damage and use.
Run with sts-trace's venv and -I:  dagger_extract.py gids.csv out/  (gids.csv: part,seed,gid)."""
import csv, os, sys, time
from collections import defaultdict
import numpy as np
import polars as pl
from sts_env import layout as L
from sts_trace import Trace
from sts_trace import describe as D
from sts_trace import narrate as N
from sts_trace.replay import replay

DATA = os.environ.get("STS_DATA", "data")  # the folder holding the parts p00..p499


def game_rows(rep, idx, actions, gid, C, out_f, out_s):
    cc, mc, sc = C.col["cards"], C.col["monsters"], C.col["scalars"]
    did = C.vocab["card"].index("RitualDagger") + 1
    fight = None
    master = []          # [(misc, upgrades)] of the deck at the last out-of-combat screen
    fid = 0
    st_prev = None
    snaps = []
    def close():
        nonlocal fight
        if fight:
            if fight["opp"]:
                fight["opp_now"] = fight["_opp_i"] == fight["_last_i"]
                fight["opp_fed"] = fight["kills"] > fight["_opp_kills"]
            for k in ("_turns_lethal", "_last", "_up_play", "_n", "_opp_i", "_last_i", "_opp_kills"):
                fight.pop(k, None)
            out_f.append(fight)
            fight = None
    for i in idx:
        s = rep.tables["scalars"][i]
        cards = rep.tables["cards"][i]
        rows = cards[cards[:, cc["card_id"]] == did]
        kind = C.enums["decision_kind"][int(s[sc["decision_kind"]])]
        floor, act, turn, hp = (int(s[sc[k]]) for k in ("floor", "act", "turn", "hp"))
        a = int(actions[i])
        mon = rep.tables["monsters"][i]
        alive = mon[(mon[:, mc["monster_id"]] > 0) & (mon[:, mc["hp"]] > 0)]
        deck = [(int(r[cc["misc"]]), int(r[cc["upgrades"]])) for r in rows if C.enums["loc"][int(r[cc["loc"]])] == "DECK"
                for _ in range(max(1, int(r[cc["count"]])))]
        in_combat = bool(rep.incombat[i])
        total = sum(int(r[cc["misc"]]) * max(1, int(r[cc["count"]])) for r in rows
                    if C.enums["loc"][int(r[cc["loc"]])] in ("HAND", "DRAW", "DISCARD", "EXHAUST", "LIMBO", "SET_ASIDE", "SELECTED"))
        ncopy = sum(max(1, int(r[cc["count"]])) for r in rows
                    if C.enums["loc"][int(r[cc["loc"]])] in ("HAND", "DRAW", "DISCARD", "EXHAUST", "LIMBO", "SET_ASIDE", "SELECTED"))
        if not in_combat:
            if len(cards[(cards[:, cc["loc"]] == C.enums["loc"].index("DECK")) & (cards[:, cc["card_id"]] > 0)]):
                if fight and fight["after"] is None:
                    fight["after"] = sum(m for m, _ in deck)
                    fight["n_after"] = len(deck)
                    fight["hp_after"] = hp
                    if fight["n_after"] == fight["n"] and fight["after"] > (fight["before"] if fight["_last"] is None else fight["_last"]):  # the kill that ended the fight
                        fight["kills"] += 1
                        fight["end_kill"] = True
                        fight["kills_up"] += fight["_up_play"]
                        st = fight["_turns_lethal"].get(fight["turns"])
                        if st and st[0] and not st[1]:
                            st[1] = True
                            fight["lethal_taken"] += 1
                    close()
                if deck != master:
                    snaps.append(dict(gid=gid, floor=floor, act=act, n=len(deck), dmg=max((m for m, _ in deck), default=0),
                                      up=max((u for _, u in deck), default=0)))
                    master = deck
            continue
        if fight is None or fight["floor"] != floor or rep.x0[i]:
            close()
            fid += 1
            fight = dict(gid=gid, floor=floor, act=act, room=int(s[sc["room_kind"]]), encounter=D.encounter(rep.tables, i),
                         before=sum(m for m, _ in master), n=len(master), up=max((u for _, u in master), default=0),
                         dmg=max((m for m, _ in master), default=0), hp_in=hp, hp_min=hp, hp_after=None, turns=turn,
                         opp="", opp_turn=0, opp_hp=0, opp_now=None, opp_fed=False, _opp_i=None, _last_i=None, _opp_kills=0,
                         plays=0, kills=0, kills_up=0, plays_up=0, end_kill=False, _last=None, _up_play=0, lethal_turns=0, lethal_taken=0, drawn_turns=0,
                         after=None, n_after=None, _turns_lethal={})
        fight["hp_min"] = min(fight["hp_min"], hp)
        if ncopy and fight["_last"] is None:
            fight["_last"], fight["_n"] = total, ncopy
        elif ncopy:
            if ncopy == fight["_n"] and total > fight["_last"]:
                fight["kills"] += 1
                fight["kills_up"] += fight["_up_play"]
                if st_prev and not st_prev[1]:
                    st_prev[1] = True
                    fight["lethal_taken"] += 1
            fight["_last"], fight["_n"] = total, ncopy
        fight["turns"] = max(fight["turns"], turn)
        fight["_last_i"] = i
        # the first time another card in hand could finish the only enemy left: does the AI take it?
        if (fight["n"] and not fight["opp"] and len(alive) == 1 and not alive[0][mc["minion"]] and not alive[0][mc["half_dead"]]
                and not alive[0][mc["escaping"]]):
            need = int(alive[0][mc["hp"]]) + int(alive[0][mc["block"]])
            for h, r in enumerate(cards):
                if (int(r[cc["card_id"]]) > 0 and int(r[cc["card_id"]]) != did and C.enums["loc"][int(r[cc["loc"]])] == "HAND"
                        and int(r[cc["damage"]]) >= need
                        and rep.mask[i][L.PLAY_BASE + h * L.TARGETS_PER_SOURCE: L.PLAY_BASE + (h + 1) * L.TARGETS_PER_SOURCE].any()):
                    locs = {C.enums["loc"][int(x[cc["loc"]])] for x in rows}
                    fight["opp"] = "hand" if "HAND" in locs else "pile" if locs & {"DRAW", "DISCARD"} else "gone"
                    fight["opp_turn"], fight["opp_hp"], fight["_opp_i"], fight["_opp_kills"] = turn, hp, i, fight["kills"]
                    break
        hand = [(h, r) for h, r in enumerate(cards) if int(r[cc["card_id"]]) == did and C.enums["loc"][int(r[cc["loc"]])] == "HAND"]
        if hand:
            st = fight["_turns_lethal"].setdefault(turn, [False, False])
            targets = [m for m in alive if not m[mc["minion"]] and not m[mc["half_dead"]] and not m[mc["escaping"]]]
            playable = [(h, r) for h, r in hand if rep.mask[i][L.PLAY_BASE + h * L.TARGETS_PER_SOURCE:
                                                             L.PLAY_BASE + (h + 1) * L.TARGETS_PER_SOURCE].any()]
            if playable and any(int(m[mc["hp"]]) + int(m[mc["block"]]) <= max(int(r[cc["damage"]]) for _, r in playable) for m in targets):
                if not st[0]:
                    st[0] = True
                    fight["lethal_turns"] += 1
            if L.PLAY_BASE <= a < L.USE_POTION_BASE:
                h, t = divmod(a - L.PLAY_BASE, L.TARGETS_PER_SOURCE)
                if int(cards[h][cc["card_id"]]) == did:
                    fight["plays"] += 1
                    fight["_up_play"] = int(int(cards[h][cc["upgrades"]]) > 0)
                    fight["plays_up"] += fight["_up_play"]
                    st_prev = st
        fight["drawn_turns"] = len(fight["_turns_lethal"])
    close()
    out_s.extend(snaps)


def main():
    games = defaultdict(list)
    for r in csv.DictReader(open(sys.argv[1])):
        games[int(r["part"])].append((int(r["seed"]), int(r["gid"])))
    out_f, out_s = [], []
    C = N.ctx()
    t0 = time.time()
    for k, (part, gs) in enumerate(sorted(games.items())):
        tr = Trace(f"{DATA}/p{part:02d}")
        seeds = [s for s, _ in gs]
        gid_of = dict(gs)
        dec = tr.decisions(["game", "t", "action", "in_combat", "x0"]).filter(pl.col("game").is_in(pl.Series(seeds, dtype=pl.UInt64).implode())).sort(["game", "t"])
        rep = replay(tr, games=seeds, tables=N.TABLES, num_threads=2)
        assert (rep.game == dec["game"].to_numpy()).all() and (rep.t == dec["t"].to_numpy()).all()
        rep.incombat, rep.x0 = dec["in_combat"].to_numpy(), dec["x0"].to_numpy()
        rep.mask = rep.tables["mask"]
        acts = dec["action"].to_numpy()
        g = rep.game
        cuts = np.flatnonzero(np.r_[True, g[1:] != g[:-1], True])
        for a, b in zip(cuts[:-1], cuts[1:]):
            game_rows(rep, range(a, b), acts, gid_of[int(g[a])], C, out_f, out_s)
        if k % 25 == 0:
            print(f"{k + 1}/{len(games)} parts, {len(out_f)} fights, {time.time() - t0:.0f} s", flush=True)
    pl.DataFrame(out_f, infer_schema_length=None).write_parquet(f"{sys.argv[2]}/fights.parquet")
    pl.DataFrame(out_s, infer_schema_length=None).write_parquet(f"{sys.argv[2]}/snaps.parquet")
    print("done", len(out_f), len(out_s), f"{time.time() - t0:.0f} s")


main()
