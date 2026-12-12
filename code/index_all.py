"""Run index_part.py over every downloaded, verified part, a few at a time, resumably.

    python -I index_all.py --data data --out index --workers 3

A part is done when OUT/_done/<part> exists. A new part starts only while free memory is above --min-mem-gb (Linux; on
other systems the check is skipped). `touch OUT/STOP` finishes the running parts and exits.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def mem_available_gb() -> float:
    if not Path("/proc/meminfo").exists():
        return 99.0
    for line in Path("/proc/meminfo").read_text().splitlines():
        if line.startswith("MemAvailable:"):
            return int(line.split()[1]) / 1e6
    return 99.0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--threads", type=int, default=1, help="replay threads per part")
    ap.add_argument("--min-mem-gb", type=float, default=5.0)
    ap.add_argument("--expect", type=int, default=500, help="parts in the collection (exit when all are done)")
    ap.add_argument("--script", default="index_part.py", help="the per-part script to run, or index_potions.py")
    a = ap.parse_args()
    data, out = Path(a.data), Path(a.out)
    (out / "_done").mkdir(parents=True, exist_ok=True)
    (out / "_logs").mkdir(parents=True, exist_ok=True)
    running: dict[str, tuple[subprocess.Popen, float]] = {}
    fails: dict[str, int] = {}
    t_start, n_done0 = time.time(), len(list((out / "_done").iterdir()))
    while True:
        for p, (proc, t0) in list(running.items()):
            if proc.poll() is not None:
                del running[p]
                ok = proc.returncode == 0 and (out / "_done" / p).exists()
                if not ok:
                    fails[p] = fails.get(p, 0) + 1
                done = len(list((out / "_done").iterdir()))
                rate = (done - n_done0) / max(time.time() - t_start, 1)
                eta = (a.expect - done) / rate / 3600 if rate else float("nan")
                print(f"{time.strftime('%H:%M:%S')} {p}: {'ok' if ok else f'FAILED rc={proc.returncode}'} "
                      f"{time.time() - t0:.0f} s | {done}/{a.expect} done | ETA {eta:.1f} h", flush=True)
        done = {d.name for d in (out / "_done").iterdir()}
        if len(done) >= a.expect and not running:
            print("all parts indexed", flush=True)
            return 0
        if (out / "STOP").exists():
            if not running:
                print("stopped (OUT/STOP)", flush=True)
                return 0
        else:
            ready = sorted((d.name for d in data.iterdir() if (d / ".verified").exists()
                            and d.name not in done and d.name not in running and fails.get(d.name, 0) < 2),
                           key=lambda s: int(s[1:]))
            while ready and len(running) < a.workers and mem_available_gb() > a.min_mem_gb:
                p = ready.pop(0)
                logf = (out / "_logs" / f"{p}.log").open("w")
                proc = subprocess.Popen([sys.executable, "-I", str(HERE / a.script), "--part", str(data / p),
                                         "--out", str(out), "--threads", str(a.threads)], stdout=logf, stderr=subprocess.STDOUT)
                running[p] = (proc, time.time())
                time.sleep(20)  # (let its memory settle before judging room for the next)
            if not ready and not running and len(done) < a.expect:
                if all(fails.get(d.name, 0) >= 2 for d in data.iterdir() if d.is_dir() and d.name not in done
                       and (d / ".verified").exists()) and len(list(data.glob("p*/.verified"))) >= a.expect:
                    print(f"giving up on {sorted(p for p, n in fails.items() if n >= 2)}", flush=True)
                    return 1
        time.sleep(10)


if __name__ == "__main__":
    sys.exit(main())
