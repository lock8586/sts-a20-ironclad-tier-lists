"""STS-65: which cards each event button ended up taking, upgrading or giving, as counts over all visits.

    python event_picks.py --events index_events2 --index index --out picks.pkl

Reads event_screens.py's two outputs. -> {(event, button): {"n": visits, "om": visits by runs holding Omamori (it blocks two curses, and decides which curse
buttons the AI will press), ("lost" | "up" | "got", card): times}}. Button ""
is the whole event (every visit). A button is counted only on screens with two or more that could be pressed."""

from __future__ import annotations

import argparse
import pickle
import re
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

PLUS = re.compile(r"\+[0-9]*$")


def changes(cards_in: list, cards_out: list) -> Counter:
    """A card that left and came back one upgrade higher was upgraded; the rest were lost or gained."""
    inn, out, got = Counter(cards_in), Counter(cards_out), Counter()
    for card in list(inn):
        m = re.search(r"\+([0-9]*)$", card)
        if not m:
            continue
        base = card[:m.start()]
        before = f"{base}+{int(m[1]) - 1}" if m[1] and int(m[1]) > 1 else base
        k = min(inn[card], out[before])
        if k:
            got["up", base] += k
            inn[card] -= k
            out[before] -= k
    for kind, counts in (("lost", out), ("got", inn)):
        for card, k in counts.items():
            if k > 0:
                got[kind, PLUS.sub("", card)] += k
    return got


def part(job: tuple) -> dict:
    import duckdb

    events, index, name = job
    con = duckdb.connect()
    con.execute("SET threads TO 1")
    screens = f"read_parquet('{events}/event_screens/{name}.parquet')"
    visits = f"read_parquet('{events}/event_visits/{name}.parquet')"
    rows = con.execute(f"""
        WITH s AS (SELECT gid, floor, event, list_distinct(list_filter(list_transform(shown,
                lambda x: regexp_replace(x, '^button [0-9]+/[0-9]+ ', 'Trade ')), lambda x: NOT starts_with(x, 'Locked'))) AS screen,
              regexp_replace(choice, '^button [0-9]+/[0-9]+ ', 'Trade ') AS pressed FROM {screens}),
        p AS (SELECT DISTINCT gid, floor, event, CASE WHEN event = 'N''loth' AND pressed <> 'Leave' THEN 'Trade a relic'
              ELSE pressed END AS button FROM s WHERE len(screen) > 1
              UNION ALL SELECT DISTINCT gid, floor, event, '' FROM s)
        SELECT p.event, p.button, v.cards_in, v.cards_out, coalesce(o.floor < p.floor, false) FROM p
        JOIN {visits} v ON v.gid = p.gid AND v.floor = p.floor
        LEFT JOIN (SELECT gid, min(first_floor) AS floor FROM read_parquet('{index}/relics/{name}.parquet')
                   WHERE relic = 'Omamori' GROUP BY gid) o ON o.gid = p.gid
        WHERE v.cards_in IS NOT NULL""").fetchall()
    tot: dict = {}
    for event, button, cards_in, cards_out, omamori in rows:
        c = tot.get((event, button))
        if c is None:
            c = tot[event, button] = Counter()
        c["n"] += 1
        c["om"] += omamori
        if cards_in or cards_out:
            c.update(changes(cards_in, cards_out))
    con.close()
    return tot


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--events", required=True)
    ap.add_argument("--index", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args()
    names = sorted(p.stem for p in Path(a.events, "event_screens").glob("*.parquet"))
    tot: dict = {}
    with ProcessPoolExecutor(a.workers) as pool:
        for found in pool.map(part, [(a.events, a.index, n) for n in names]):
            for k, c in found.items():
                tot.setdefault(k, Counter()).update(c)
    with open(a.out, "wb") as fh:
        pickle.dump(tot, fh, protocol=4)
    print(f"{len(names)} parts, {len(tot)} event buttons -> {a.out}")


if __name__ == "__main__":
    main()
