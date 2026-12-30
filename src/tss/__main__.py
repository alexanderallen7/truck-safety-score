"""One command for everything.

    python -m tss build     every table and page from the saved data
    python -m tss site      the pages from the committed totals, which is all GitHub can do

The methods' settings aren't chosen again here. They were fixed on the earlier period before the main test was run, and
docs/tried.md has that work (python -m tss.tune).
"""
import json
import sys
import time

import psutil

from tss import guard
from tss.fair_test import save
from tss.october import FREEZE

STEPS = [("raw", "cut the saved files down"), ("check_key", "match the published score"), ("checks main", "main test"),
         ("checks checks", "every check"), ("checks dates", "the other dates"), ("october", "October 2026"),
         ("parts", "categories, wrong picks, planner and pricing")]


def memory(pid):
    """What the step and anything it started have in memory, in the units Windows shows."""
    try:
        p = psutil.Process(pid)
        return sum(q.memory_info().rss for q in [p, *p.children(recursive=True)]) / 2**30
    except psutil.NoSuchProcess:
        return 0.0


def step(name):
    peak = [0.0]
    t = time.time()
    code, lowest = guard.run([sys.executable, "-W", "ignore::FutureWarning", "-m", *f"tss.{name}".split()], every=1.0,
                             look=lambda pid: peak.__setitem__(0, max(peak[0], memory(pid))))
    if code:
        raise SystemExit(f"{name} " + ("was stopped because the disk is low" if code == guard.LOW_DISK else f"failed with exit code {code}"))
    return {"step": name, "seconds": round(time.time() - t), "peak_gb": round(peak[0], 1), "lowest_free_gb": round(lowest, 1)}


def build():
    done = []
    for name, what in STEPS:
        if name == "october" and not FREEZE.exists():
            continue
        done.append(step(name))
        print(f"-- {what}: {done[-1]}", flush=True)
    save("run", {"steps": done, "seconds": sum(d["seconds"] for d in done), "peak_gb": max(d["peak_gb"] for d in done)})
    pages()
    print(json.dumps({"minutes": round(sum(d["seconds"] for d in done) / 60, 1), "peak_gb": max(d["peak_gb"] for d in done)}))


def pages():
    for name in ("register", "site"):
        step(name)


if __name__ == "__main__":
    {"build": build, "site": pages}[sys.argv[1] if len(sys.argv) > 1 else "build"]()
