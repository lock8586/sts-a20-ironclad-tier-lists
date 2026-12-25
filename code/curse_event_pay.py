"""STS-147: what the curse-giving events paid out: gold, HP and max HP change over the whole visit, for visits that gave the curse.

    python curse_event_pay.py <index> <out.json> [parts]"""
import json
import sys
import duckdb

index, out = sys.argv[1], sys.argv[2]
nparts = int(sys.argv[3]) if len(sys.argv) > 3 else 100
CURSES = ["Clumsy", "Curse of the Bell", "Decay", "Doubt", "Injury", "Necronomicurse", "Normality", "Pain", "Parasite", "Regret", "Shame", "Writhe"]
con = duckdb.connect(config={"threads": 2, "memory_limit": "1500MB"})
files = lambda t: "[" + ",".join(f"'{index}/{t}/p{p:02d}.parquet'" for p in range(nparts)) + "]"
con.execute("CREATE TABLE cv(curse VARCHAR)")
con.executemany("INSERT INTO cv VALUES (?)", [(c,) for c in CURSES])
rows = con.execute(f"""
WITH v AS (SELECT gid, floor, event, c.curse FROM read_parquet({files('event_visits')}) v
           JOIN LATERAL (SELECT curse FROM cv WHERE list_contains(v.cards_in, curse) LIMIT 1) c ON true WHERE v.event <> 'Neow'),
s AS (SELECT gid, floor, event, sum(gold2 - gold) AS dg, sum(hp2 - hp) AS dhp, sum(max_hp2 - max_hp) AS dmax FROM read_parquet({files('event_screens')})
      GROUP BY ALL)
SELECT v.event, v.curse, count(*) n, avg(s.dg), avg(s.dhp), avg(s.dmax) FROM v JOIN s ON s.gid = v.gid AND s.event = v.event AND s.floor BETWEEN v.floor - 1 AND v.floor
GROUP BY ALL HAVING count(*) >= 200""").fetchall()
json.dump([{"event": r[0], "curse": r[1], "n": r[2], "gold": r[3], "hp": r[4], "max_hp": r[5]} for r in rows], open(out, "w"), indent=1)
print(len(rows))
