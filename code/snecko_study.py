"""STS-71, the ad-hoc study "Snecko Eye: the draw or the random costs?".

    # on the machine with the games (needs polars, sts_env and sts_trace): every number on the page
    python snecko_games.py find --data data --index index --out work/sites_took --parts 20 --took work/screens.parquet
python snecko_games.py run --sites work/sites_took --out work/took_runs --mode run --n 4000 --arms none,draw,confuse,full --ckpt pi3c10.pt
python snecko_study.py sums --fights work/fights --runs work/runs --took work/took_runs --screens work/screens.parquet --data data --out work/snecko.json
    # anywhere (standard library): the page into studies/ and docs/studies/ of a clone of the public repo
    python snecko_study.py build <clone> --sums work/snecko.json

Games: snecko_games.py. 5M-games table: snecko_data.py. Run after colorless_study.py, which remakes the studies
folders. Does not commit or push.
"""
from __future__ import annotations

import argparse
import json
import math
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAME = "snecko-eye"
TITLE = "Snecko Eye: the draw or the random costs?"
BLURB = f"- **[{TITLE}]({NAME}.md)**: the relic's two halves tested separately in the game engine, on the same decks."
ARMS = {"draw": "+2 draw only", "confuse": "Random costs only", "full": "Snecko Eye"}
KINDS = {"elite1": "Act 1 elites", "boss1": "Act 1 boss", "elite2": "Act 2 elites", "boss2": "Act 2 boss",
         "elite3": "Act 3 elites", "boss3": "Act 3 bosses", "elite4": "Shield and Spear", "heart": "The Heart"}
FORKS = {"relic1": "After the Act 1 boss", "relic2": "After the Act 2 boss"}


# ---- sums ----

def moments(values) -> list[float]:
    """mean, standard error, n."""
    n = len(values)
    if n < 2:
        return [0.0, 0.0, n]
    return [float(values.mean()), float(values.std()) / math.sqrt(n), n]


def split(wide, metric: str) -> dict:
    """The paired comparisons of one metric over positions (more is better)."""
    v = {a: wide[f"{metric}_{a}"] for a in ("none", "draw", "confuse", "full")}
    out = {
        "draw": moments(v["draw"] - v["none"]),
        "confuse": moments(v["confuse"] - v["none"]),
        "full": moments(v["full"] - v["none"]),
        # each half's share of the whole: its effect averaged over "added first" and "added second"
        "draw_share": moments((v["draw"] - v["none"] + v["full"] - v["confuse"]) / 2),
        "confuse_share": moments((v["confuse"] - v["none"] + v["full"] - v["draw"]) / 2),
        "interaction": moments(v["full"] - v["draw"] - v["confuse"] + v["none"]),
    }
    if f"{metric}_draw_relic" in wide.columns:
        out["shown_minus_hidden"] = moments(wide[f"{metric}_draw_relic"] - v["draw"])
    return out


def pooled(parts: list[dict]) -> dict:
    """Equal weight to each fight type."""
    out = {}
    for key in parts[0]:
        k = len(parts)
        out[key] = [sum(p[key][0] for p in parts) / k, math.sqrt(sum(p[key][1] ** 2 for p in parts)) / k,
                    sum(p[key][2] for p in parts)]
    return out


def deck_costs(data: str):
    """A function: the JSON of EnvEpisode.deck() -> the average cost of its cards that have one."""
    import sts_env
    from sts_trace import narrate as N

    config = json.loads((Path(data) / "p00" / "manifest.json").read_text())["env_config"]
    env = sts_env.VecEnv(1, 1, seed=0, config=config)
    cols = {c.name: c.offset for c in env.schema().static_tables["card_meta"].columns}
    values = env.static_tables()["card_meta"]
    table = {}
    for i in range(1, values.shape[0]):
        raw = N.raw_name("card", i)
        table[raw] = (int(values[i, cols["cost"]]), int(values[i, cols["cost_upgraded"]]))

    def mean(deck: str) -> float:
        costs = [table[c["id"]][1 if c["upgrades"] else 0] for c in json.loads(deck)]
        costs = [c for c in costs if c >= 0]
        return sum(costs) / max(len(costs), 1)

    return mean


def widen(folder: str, arms: list[str], metrics: list[str]):
    import polars as pl

    games = pl.read_parquet(f"{folder}/*.parquet").unique(["gid", "t", "arm"])
    wide = games.filter(pl.col("arm") == arms[0]).select("gid", "t", "kind", "deck", *[pl.col(m).alias(f"{m}_{arms[0]}") for m in metrics])
    for arm in arms[1:]:
        wide = wide.join(games.filter(pl.col("arm") == arm).select("gid", "t", *[pl.col(m).alias(f"{m}_{arm}") for m in metrics]),
                         on=["gid", "t"])
    return games, wide


def band_names(edges: list[float]) -> list[str]:
    return [f"under {edges[0]:.2f}", *[f"{a:.2f} to {b:.2f}" for a, b in zip(edges, edges[1:])], f"{edges[-1]:.2f} and up"]


def sums(a) -> None:
    import polars as pl

    cost = deck_costs(a.data)
    screens = pl.read_parquet(a.screens)
    edges = [round(float(screens["cost"].quantile(q)), 2) for q in (.25, .5, .75)]
    names = band_names(edges)

    def banded(wide):
        costs = pl.Series("cost", [cost(d) for d in wide["deck"]])
        return wide.with_columns(costs).with_columns(
            band=pl.col("cost").cut(edges, labels=names, left_closed=True).cast(pl.String))

    out: dict = {"bands": names}

    games, wide = widen(a.fights, ["none", "draw", "confuse", "full", "draw_relic"], ["died", "hp_after", "turns", "first_hand"])
    wide = banded(wide)
    wide = wide.with_columns([(-pl.col(f"died_{x}").cast(pl.Float64) * 100).alias(f"alive_{x}") for x in ("none", "draw", "confuse", "full", "draw_relic")])
    wide = wide.with_columns([pl.col(f"hp_after_{x}").cast(pl.Float64).alias(f"hp_{x}") for x in ("none", "draw", "confuse", "full", "draw_relic")])
    fights = {"positions": wide.height, "games": games.height, "stuck": int(games["stuck"].sum()), "kinds": {}, "bands": {}}
    for kind in KINDS:
        w = wide.filter(pl.col("kind") == kind)
        arms = {x: {"died": 100 * float(w[f"died_{x}"].mean()), "hp": float(w[f"hp_{x}"].mean()),
                    "turns": float(w[f"turns_{x}"].mean()), "hand": float(w[f"first_hand_{x}"].mean())}
                for x in ("none", "draw", "confuse", "full", "draw_relic")}
        fights["kinds"][kind] = {"n": w.height, "arms": arms, "hp": split(w, "hp"), "alive": split(w, "alive")}
    fights["all"] = {m: pooled([fights["kinds"][k][m] for k in KINDS]) for m in ("hp", "alive")}
    for band in names:
        inside = wide.filter(pl.col("band") == band)
        per = [inside.filter(pl.col("kind") == k) for k in KINDS]
        fights["bands"][band] = {"n": inside.height,
                                 **{m: pooled([split(w, m) for w in per if w.height > 1]) for m in ("hp", "alive")}}
    out["fights"] = fights

    have = any(Path(a.runs).glob("*.parquet"))  # the whole-run games may not be in yet (preliminary page)
    if have:
        games, wide = widen(a.runs, ["none", "draw", "confuse", "full"], ["win", "end_act"])
        wide = banded(wide).with_columns([(pl.col(f"win_{x}").cast(pl.Float64) * 100).alias(f"wins_{x}") for x in ("none", "draw", "confuse", "full")])
    runs = {}
    for fork in FORKS if have else []:
        w = wide.filter(pl.col("kind") == fork)
        runs[fork] = {"n": w.height,
                      "win": {x: 100 * float(w[f"win_{x}"].mean()) for x in ("none", "draw", "confuse", "full")},
                      "wins": split(w, "wins"),
                      "bands": {b: {"n": part.height, "wins": split(part, "wins")}
                                for b in names for part in [w.filter(pl.col("band") == b)] if part.height > 1}}
    out["runs"] = runs

    out["took"] = {}
    if a.took and any(Path(a.took).glob("*.parquet")):
        games, wide = widen(a.took, ["none", "draw", "confuse", "full"], ["win", "end_act"])
        wide = banded(wide).with_columns([(pl.col(f"win_{x}").cast(pl.Float64) * 100).alias(f"wins_{x}") for x in ("none", "draw", "confuse", "full")])
        for fork in FORKS:
            w = wide.filter(pl.col("kind") == fork)
            out["took"][fork] = {"n": w.height, "win": {x: 100 * float(w[f"win_{x}"].mean()) for x in ("none", "draw", "confuse", "full")},
                                 "wins": split(w, "wins"),
                                 "bands": {b: {"n": part.height, "wins": split(part, "wins")}
                                           for b in names for part in [w.filter(pl.col("band") == b)] if part.height > 1}}

    s = screens.with_columns(band=pl.col("cost").cut(edges, labels=names, left_closed=True).cast(pl.String))
    seen = {}
    for act in (1, 2):
        rows = {}
        for band in ["all", *names]:
            w = s.filter(pl.col("act") == act) if band == "all" else s.filter((pl.col("act") == act) & (pl.col("band") == band))
            on, off = w.filter(pl.col("offered")), w.filter(~pl.col("offered"))
            p1, p0 = float(on["win"].mean()), float(off["win"].mean())
            rows[band] = {"offered": on.height, "other": off.height, "with": 100 * p1, "without": 100 * p0,
                          "diff": 100 * (p1 - p0),
                          "se": 100 * math.sqrt(p1 * (1 - p1) / on.height + p0 * (1 - p0) / off.height),
                          "take": 100 * float(on["took"].mean())}
        seen[str(act)] = rows
    out["screens"] = seen
    out["costs"] = json.loads(Path(a.costs).read_text(encoding="utf-8"))
    Path(a.out).write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({"all_fights": fights["all"], "runs": {k: {"win": v["win"], "wins": v["wins"]} for k, v in runs.items()},
                      "screens": {k: v["all"] for k, v in seen.items()}, "bands": names}, indent=1))


# ---- card costs ----

COSTS = [("0", "0"), ("1", "1"), ("2", "2"), ("3+", "3 or more"), ("X", "X"), ("none", "Unplayable")]


def paired(name: str, rows: list[tuple], what: str, unit: str = "%", digits: int = 1) -> str:
    """Two bars per row: picked (blue) over passed (grey). rows: (label, picked, passed)."""
    import charts

    left, right = 150, charts.W - 70
    big = max(max(a, b) for _, a, b in rows) or 1
    body = [charts.text(16, 24, name, "head"), charts.text(charts.W - 16, 24, what, "dim small", "end"),
            f'<rect class="pos" x="16" y="38" width="12" height="12" rx="3"/>', charts.text(34, 49, "Picked Snecko Eye", "small"),
            f'<rect class="unsure" x="180" y="38" width="12" height="12" rx="3"/>', charts.text(198, 49, "Passed on it", "small")]
    y = 62
    for label, on, off in rows:
        g = [charts.text(16, y + 22, label)]
        for k, (value, cls) in enumerate(((on, "pos"), (off, "unsure"))):
            w = (right - left) * value / big
            g.append(f'<rect class="{cls}" x="{left}" y="{y + 3 + 15 * k}" width="{w:.1f}" height="13" rx="3"/>')
            g.append(charts.text(left + w + 6, y + 14 + 15 * k, f"{value:.{digits}f}{unit}", "num small" if k == 0 else "dim num small"))
        tip = f"{label}: picked {on:.{digits}f}{unit}, passed {off:.{digits}f}{unit}"
        body.append(f'<g class="mark"><title>{charts.esc(tip)}</title><rect class="hit" x="4" y="{y}" width="{charts.W - 8}" height="34"/>'
                    + "".join(g) + "</g>")
        y += 38
    return charts.svg(y + 8, body, f"{name}: {what}")


def shares(C: dict, key: str, act: int, took: bool) -> tuple[dict, float]:
    """-> ({cost: percent of cards}, cards per run)."""
    found = {b: n for a, t, b, n in C[key] if a == act and t == took}
    total = sum(found.values())
    runs = next(n for a, t, n in C["runs"] if a == act and t == took)
    return {b: 100 * found.get(b, 0) / total for b, _ in COSTS}, total / runs


def cost_section(C: dict, save) -> list[str]:
    import charts
    from guidelib import num, table

    n = {(a, t): k for a, t, k in C["runs"]}
    lines = ["## Card costs: picked against passed", "",
             f"From the 5,000,000 published games: the runs offered Snecko Eye after the Act 1 boss, {num(n[1, True])} that "
             f"picked it and {num(n[1, False])} that passed.", ""]
    for key, heading, note in (("deck", "Deck at the moment of the offer", "The AI picks it with decks that are already expensive."),
                               ("added", "Cards added afterwards", "Once it has it, the AI drafts more 2-cost cards and fewer 0-cost ones.")):
        on, per_on = shares(C, key, 1, True)
        off, per_off = shares(C, key, 1, False)
        rows = [(label, on[b], off[b]) for b, label in COSTS]
        two = [shares(C, key, 2, t)[0] for t in (True, False)]
        lines += [f"### {heading}", "", note, "",
                  f"![{heading}]({save(f'costs-{key}-1', paired('Card cost', rows, 'share of cards'))})", "",
                  *charts.details(table(["Card cost", "Act 1: picked", "Act 1: passed", "Act 2: picked", "Act 2: passed"],
                                        [[label, f"{on[b]:.1f}%", f"{off[b]:.1f}%", f"{two[0][b]:.1f}%", f"{two[1][b]:.1f}%"]
                                         for b, label in COSTS]).split("\\n")), ""]
    return lines


# ---- build ----

def build(a) -> None:
    import charts
    from colorless_study import edit, grid, number
    from guidelib import num, signed, table

    S = json.loads(Path(a.sums).read_text(encoding="utf-8"))
    clone = Path(a.clone)
    for f in (clone / "studies" / "charts").glob(f"{NAME}-*.svg"):
        f.unlink()

    def save(suffix: str, pic: str) -> str:
        charts.write(clone / "studies" / "charts" / f"{NAME}-{suffix}.svg", pic)
        return f"charts/{NAME}-{suffix}.svg"

    def show(m: list) -> str:
        return signed(m[0], m[1], 1)

    T, keys = S["took"], list(ARMS)
    answer = (HERE / "snecko_answer.md").read_text(encoding="utf-8").strip().split("\n")
    lines = [f"# {TITLE}", "",
             "[All ad-hoc studies](README.md) · [Main page](../README.md) · A20 Ironclad · played by an AI, not a human", "",
             "Snecko Eye does two things: you draw 2 more cards each turn, and every card you draw gets a random cost from 0 to 3. "
             "To see which half matters, a copy of the game engine hands them out one at a time.", "",
             "## The short answer", "", *answer, "",
             "## How the test works", "",
             "Take a published game where the AI picked Snecko Eye, and rebuild it exactly up to that boss relic screen. Then "
             "give one copy each of the following, and let the same AI play the rest of the run:", "",
             "- **Snecko Eye:** both halves, the real relic.",
             "- **+2 draw only:** two more cards a turn, costs as printed.",
             "- **Random costs only:** the game's Confused effect in every fight, five cards a turn.",
             "- **Nothing:** no boss relic.", ""]

    lines += ["## Results", ""]
    for fork, label in FORKS.items():
        t = T[fork]
        rows = []
        for k in ("draw", "full", "none", "confuse"):
            rate = number(t["win"][k], 0.0, 1)
            rate.text, rate.err = f"{t['win'][k]:.1f}%", 0.0
            name = "Nothing" if k == "none" else ARMS[k]
            rows.append((name, rate, True, "", f"{name}: {rate.text} of {num(t['n'])} runs kill the Heart", "", False))
        lines += [f"### Picked {label[0].lower() + label[1:]}", "",
                  f"![Picked {label[0].lower() + label[1:]}]({save('took-' + fork, charts.bars('Given', rows, '', [0.0, 100.0], 'Heart win rate'))})", "",
                  f"{num(t['n'])} runs. Each half's share of Snecko Eye's effect: the draw {show(t['wins']['draw_share'])} wins per "
                  f"100 runs, the random costs {show(t['wins']['confuse_share'])}.", "",
                  *charts.details(table(["Given", "Heart win rate", "Against nothing"],
                                        [["Nothing" if k == "none" else ARMS[k], f"{t['win'][k]:.1f}%",
                                          "–" if k == "none" else show(t["wins"][k])] for k in ("draw", "full", "none", "confuse")]
                                        ).split("\n")), ""]

    bands = [(f"Cost {b}", T["relic1"]["bands"][b]["wins"]) for b in S["bands"] if b in T["relic1"]["bands"]]
    cells = [(label, [{"extra": m[k][0], "se": m[k][1], "offered": m[k][2]} for k in keys]) for label, m in bands]
    lines += ["## By the deck's average card cost", "",
              "Picked after the Act 1 boss. Extra Heart wins per 100 runs against nothing.", "",
              f"![By deck cost]({save('cost-took', grid('Deck cost', ['Draw only', 'Costs only', 'Snecko Eye'], cells, 'Extra Heart wins per 100', 1, tail='runs:'))})", "",
              *charts.details(table(["Deck cost", *[ARMS[k] for k in keys], "Runs"],
                                    [[label, *[show(m[k]) for k in keys], num(m["full"][2])] for label, m in bands]).split("\n")), "",
              *cost_section(S["costs"], save),
              "## Limits", "",
              "- These runs are the ones where the AI wanted Snecko Eye. Decks where it passed were tested too: the draw was "
              "still the good half, and the random costs hurt more.",
              "- \"Nothing\" means no boss relic at all, so the gains are bigger than what Snecko Eye is worth over another relic. "
              "In the 5,000,000 games, being offered it after the Act 1 boss adds 1.3 Heart wins per 100 runs.",
              "- The AI never saw only one half of the relic in training. It does see its hand, the costs and how many cards it draws.",
              "- One AI, playing without search. ± = 2 standard errors, about a 95% range.", "",
              "Code: [snecko_games.py](../code/snecko_games.py), [snecko_study.py](../code/snecko_study.py), "
              "[snecko_data.py](../code/snecko_data.py), [the engine patch](../code/patch_snecko_study.py)."]

    def href(target: str) -> str:
        if target.startswith("#"):
            return target
        if target == "README.md":
            return "README.html"
        return charts.REPO + (target[3:] if target.startswith("../") else "studies/" + target)

    charts.write(clone / "studies" / f"{NAME}.md", "\n".join(lines).rstrip() + "\n")
    html_lines = []
    for line in "\n".join(lines).split("\n"):
        if line.startswith("![") and "](charts/" in line:
            line = (clone / "studies" / line[line.index("](") + 2:-1]).read_text(encoding="utf-8")
        html_lines.append(line)
    charts.write(clone / "docs" / "studies" / f"{NAME}.html", charts.to_html(html_lines, href, TITLE))

    # the list of studies: add this one, keep the others as they are
    index = clone / "studies" / "README.md"
    if f"({NAME}.md)" not in index.read_text(encoding="utf-8"):
        charts.write(index, index.read_text(encoding="utf-8").rstrip() + "\n" + BLURB + "\n")
    page = clone / "docs" / "studies" / "README.html"
    if f"{NAME}.html" not in page.read_text(encoding="utf-8"):
        edit(page, "</li></ul>", f'</li><li><strong><a href="{NAME}.html">{TITLE}</a></strong>: the relic\'s two halves '
             "tested separately in the game engine, on the same decks.</li></ul>", f"{NAME}.html")
    # the front pages' list of studies
    for path, mark, old, new in (
            (clone / "README.md", "(studies/snecko-eye.md)", "\n\n## [Event Guides]",
             f" And [whether Snecko Eye is good for the draw or the random costs](studies/{NAME}.md).\n\n## [Event Guides]"),
            (clone / "docs" / "index.html", "studies/snecko-eye.html", "colorless card to take from Neow.</li></ul>",
             f'colorless card to take from Neow, or <a href="studies/{NAME}.html">whether Snecko Eye is good for the draw or '
             "the random costs</a>.</li></ul>")):
        text = path.read_text(encoding="utf-8")
        if mark not in text and text.count(old) == 1:
            path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")
    for f in ("snecko_games.py", "snecko_study.py", "snecko_data.py"):
        shutil.copyfile(HERE / f, clone / "code" / f)
    shutil.copyfile(HERE.parent.parent / "engine-patches" / "patch_snecko_study.py", clone / "code" / "patch_snecko_study.py")
    readme = clone / "code" / "README.md"
    if "snecko_games.py" not in readme.read_text(encoding="utf-8"):
        edit(readme, "## Differences from the images in this repo", """## Ad-hoc study: Snecko Eye's two halves

Needs the [Apotheosis repo](https://github.com/StS-Apotheosis/Apotheosis) at v1.2.0, a Rust toolchain and a GPU. The
engine is changed in a copy, only to hand out one half of the relic.

```
python patch_snecko_study.py <copy of Apotheosis>      # then build it: cargo build --release -p sts-py --features rng-fix
python snecko_games.py find --data data --index index --out work/sites --parts 20
python snecko_games.py run --sites work/sites --out work/fights --mode fight --n 4000 --ckpt pi3c10.pt
python snecko_games.py run --sites work/sites --out work/runs --mode run --n 4000 --arms none,draw,confuse,full --ckpt pi3c10.pt
python snecko_data.py --db apotheosis.duckdb --out work/screens.parquet
python snecko_games.py find --data data --index index --out work/sites_took --parts 20 --took work/screens.parquet
python snecko_games.py run --sites work/sites_took --out work/took_runs --mode run --n 4000 --arms none,draw,confuse,full --ckpt pi3c10.pt
python snecko_study.py sums --fights work/fights --runs work/runs --took work/took_runs --screens work/screens.parquet --out work/snecko.json
python snecko_study.py build .. --sums work/snecko.json
```

## Differences from the images in this repo""", "## Ad-hoc study: Snecko Eye")
    print(f"built studies/{NAME}.md")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("sums")
    s.add_argument("--fights", default="work/fights")
    s.add_argument("--runs", default="work/runs")
    s.add_argument("--screens", default="work/screens.parquet")
    s.add_argument("--costs", default="work/costs.json")
    s.add_argument("--took", default="work/took_runs")
    s.add_argument("--data", default="data")
    s.add_argument("--out", default="work/snecko.json")
    b = sub.add_parser("build")
    b.add_argument("clone")
    b.add_argument("--sums", default="work/snecko.json")
    a = ap.parse_args()
    {"sums": sums, "build": build}[a.cmd](a)


if __name__ == "__main__":
    main()
