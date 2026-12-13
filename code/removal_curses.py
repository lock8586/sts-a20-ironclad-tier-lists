"""STS-70: at every removal where a Strike could be taken, what was removed, by the curse in the deck. Sums for
removal_study.py, from the index tables (card_selects, deck_changes; needs duckdb):

    python removal_curses.py index > curses.json
"""
import json, sys
import duckdb
I = sys.argv[1]
CURSES = ["Clumsy", "Decay", "Doubt", "Injury", "Normality", "Pain", "Parasite", "Pride", "Regret", "Shame", "Writhe"]
L = ",".join("'%s'" % c for c in CURSES)
con = duckdb.connect()
con.execute("SET threads TO 2"); con.execute("SET memory_limit = '1500MB'")
tot = {}
for p in range(500):
    rows = con.execute(f"""
    WITH r AS (SELECT row_number() OVER () id, gid, floor, act, source, regexp_replace(card, '\\+[0-9]*$', '') chose
               FROM '{I}/card_selects/p{p:02d}.parquet' WHERE purpose='REMOVE' AND floor>0 AND source<>'RELIC'),
    d AS (SELECT gid, floor, regexp_replace(card, '\\+[0-9]*$', '') card, delta FROM '{I}/deck_changes/p{p:02d}.parquet'
          WHERE card LIKE 'Strike%' OR card IN ({L})),
    h AS (SELECT r.id, r.gid, r.act, r.source, r.chose, d.card, sum(d.delta) n FROM r JOIN d ON d.gid=r.gid AND d.floor<=r.floor
          GROUP BY ALL HAVING sum(d.delta) > 0),
    s AS (SELECT id, any_value(gid) gid, any_value(act) act, any_value(source) source, any_value(chose) chose,
            count(*) FILTER (card='Strike') > 0 strike, list(card) FILTER (card<>'Strike') curses FROM h GROUP BY id),
    k AS (SELECT gid, act, source,
            CASE WHEN curses IS NULL OR len(curses)=0 THEN '' WHEN len(curses)=1 THEN curses[1] ELSE '2+' END curse,
            chose = 'Strike' took_strike, coalesce(list_contains(curses, chose), false) took_curse FROM s WHERE strike),
    g AS (SELECT curse, act, gid, count(*) n, count(*) FILTER (took_strike) ks, count(*) FILTER (took_curse) kc FROM k GROUP BY curse, act, gid)
    SELECT curse, act, sum(n), sum(n*n), sum(ks), sum(ks*ks), sum(n*ks), sum(kc), sum(kc*kc), sum(n*kc), count(*) FROM g GROUP BY curse, act
    UNION ALL
    SELECT curse, 0, sum(n), sum(n*n), sum(ks), sum(ks*ks), sum(n*ks), sum(kc), sum(kc*kc), sum(n*kc), count(*)
    FROM (SELECT curse, gid, sum(n) n, sum(ks) ks, sum(kc) kc FROM g GROUP BY curse, gid) GROUP BY curse
    """).fetchall()
    for curse, act, *v in rows:
        t = tot.setdefault(f"{curse}|{act}", [0] * len(v))
        for i, x in enumerate(v):
            t[i] += int(x)
    if p % 100 == 99:
        print(p + 1, file=sys.stderr, flush=True)
print(json.dumps(tot))
