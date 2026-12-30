"""The held-back month. Freeze every method first, then score October 2026.

    python -m tss.october freeze      writes docs/freeze.json, once
    python -m tss.october             scores the month, and refuses if a method has changed since the freeze
"""
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone

from tss import checks, fair_test
from tss.raw import FREEZE
from tss.stage import ROOT, connect

METHOD_FILES = ["src/tss/chosen.json", "src/tss/models.py", "src/tss/forecast.py", "src/tss/history.py", "src/tss/contest.py",
                "src/tss/score.py", "sql/features.sql", "inputs/violation_weights.csv", "inputs/approved_violation_groups.csv"]


def fingerprint():
    """One SHA-256 over the model settings, the inputs they read, the picking rule and both scores. The code that cuts the
    saved files down (raw.py, stage.py), runs a date (checks.py) and adds up the shares (fair_test.py) isn't in it."""
    paths = [ROOT / p for p in METHOD_FILES] + sorted((ROOT / "sql").glob("*score/*.sql"))
    h = hashlib.sha256()
    for p in paths:
        h.update(p.relative_to(ROOT).as_posix().encode() + b"\0" + p.read_bytes().replace(b"\r\n", b"\n") + b"\0")
    return h.hexdigest()


def git(*words):
    return subprocess.run(["git", *words], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


def freeze():
    if FREEZE.exists():
        raise SystemExit("already frozen")
    if git("status", "--porcelain"):
        raise SystemExit("commit everything first")
    FREEZE.write_text(json.dumps({"frozen_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "commit": git("rev-parse", "HEAD"),
                                  "methods_sha256": fingerprint()}, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(FREEZE.read_text())


def unchanged():
    return json.loads(FREEZE.read_text())["methods_sha256"] == fingerprint()


def run(db):
    if not unchanged():
        raise SystemExit("a method has changed since docs/freeze.json was written")
    out = {}
    for name, filed in (("all", False), ("filed", True)):
        f = checks.main_group(checks.snapshot(db, "october", filed_only=filed))
        out[name] = fair_test.result(f, checks.METHODS)
        checks.say(f"October 2026, {name}", out[name])
    fair_test.save("october", out)
    return out


if __name__ == "__main__":
    freeze() if sys.argv[1:] == ["freeze"] else run(connect())
