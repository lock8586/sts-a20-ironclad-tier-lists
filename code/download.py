"""Download every part of the dataset (StS-Apotheosis/Greedy5M-001, CC BY 4.0) and check each file against the part's
PREP.json sha256s. Run with sts-trace's Python (it has huggingface_hub):

    python -I download.py --root data [--parts p0,p1] [--no-policy]

--no-policy skips policy.parquet (by far the largest file; nothing here uses it). Resumable.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
import time
from pathlib import Path

REPO = "StS-Apotheosis/Greedy5M-001"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(1 << 22):
            h.update(chunk)
    return h.hexdigest()


def verify(part_dir: Path, policy: bool) -> list[str]:
    """The files of the part that are missing or do not match PREP.json (empty: the part is good)."""
    prep = json.loads((part_dir / "PREP.json").read_text())
    bad = []
    for name, want in prep["files"].items():
        if name == "policy.parquet" and not policy:
            continue
        p = part_dir / name
        if not p.is_file() or p.stat().st_size != want["bytes"] or sha256(p) != want["sha256"]:
            bad.append(name)
    return bad


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True, help="parts go to ROOT/<part>/")
    ap.add_argument("--parts", default="all", help="all, or comma-separated part names")
    ap.add_argument("--no-policy", action="store_true")
    ap.add_argument("--min-free-pct", type=float, default=20.0, help="stop when the disk falls under this % free")
    a = ap.parse_args()
    from huggingface_hub import list_repo_files, snapshot_download

    root = Path(a.root)
    root.mkdir(parents=True, exist_ok=True)
    if a.parts == "all":
        files = list_repo_files(REPO, repo_type="dataset")
        parts = sorted({f.split("/")[0] for f in files if f.count("/") == 1 and f.endswith("/manifest.json")},
                       key=lambda s: int(s[1:]))
    else:
        parts = a.parts.split(",")
    todo = [p for p in parts if not (root / p / ".verified").exists()]
    print(f"{len(parts)} parts, {len(parts) - len(todo)} already verified, {len(todo)} to fetch", flush=True)
    t_start, done_bytes = time.time(), 0
    for i, p in enumerate(todo):
        du = shutil.disk_usage(root)
        if du.free / du.total * 100 < a.min_free_pct:
            print(f"STOP: disk under {a.min_free_pct}% free", flush=True)
            return 2
        pats = [f"{p}/*"] if not a.no_policy else [f"{p}/{n}" for n in ("PREP.json", "manifest.json", "games.parquet", "decisions.parquet")]
        t0 = time.time()
        for attempt in (1, 2, 3):
            try:
                snapshot_download(repo_id=REPO, repo_type="dataset", allow_patterns=pats, local_dir=str(root), max_workers=4)
                bad = verify(root / p, not a.no_policy)
            except Exception as e:  # network hiccup: retry
                print(f"{p}: attempt {attempt} error {e!r}", flush=True)
                time.sleep(30 * attempt)
                continue
            if not bad:
                break
            print(f"{p}: attempt {attempt} checksum mismatch {bad}; deleting and retrying", flush=True)
            for n in bad:
                (root / p / n).unlink(missing_ok=True)
        else:
            print(f"{p}: FAILED after 3 attempts", flush=True)
            continue
        (root / p / ".verified").write_text(time.strftime("%Y-%m-%dT%H:%M:%S"))
        size = sum(f.stat().st_size for f in (root / p).iterdir() if f.is_file())
        done_bytes += size
        rate = done_bytes / max(time.time() - t_start, 1)
        left = (len(todo) - i - 1) * size / max(rate, 1)
        print(f"{p}: ok {size / 1e6:.0f} MB in {time.time() - t0:.0f} s | {i + 1}/{len(todo)} | "
              f"{rate / 1e6:.1f} MB/s | ETA {left / 3600:.1f} h", flush=True)
    print("done", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
