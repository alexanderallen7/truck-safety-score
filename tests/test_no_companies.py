"""Nothing in the repository, its history or the site can point to a company, a truck or a person."""
import json
import re
import subprocess

import pytest

from tss.stage import ROOT

LOOKS_LIKE = {
    "a company number": re.compile(r"\b(?:US)?DOT(?:[ _]?(?:number|no\.?|#))?[ :=#\"']{1,4}\d{4,8}\b", re.I),
    "a docket number": re.compile(r"\b(?:MC|MX|FF)[- #]{1,2}\d{5,7}\b"),
    # 17 characters, the ninth a check digit (0 to 9 or X) and the last four digits. Without those two rules, some of the
    # violation codes in inputs/ match, since they can be 17 characters too.
    "a VIN": re.compile(r"\b(?=[A-Z0-9]*[A-Z])[A-HJ-NPR-Z0-9]{8}[0-9X][A-HJ-NPR-Z0-9]{4}\d{4}\b"),
    "a phone number": re.compile(r"(?<![\d.])(?:\(\d{3}\) ?|\d{3}[-. ])\d{3}[-. ]\d{4}(?![\d.])"),
    "an email address": re.compile(r"\b[\w.+-]+@[\w-]+\.[a-z]{2,}\b", re.I),
}
TABLES = (".parquet", ".csv", ".db", ".duckdb", ".xlsx", ".feather", ".pkl", ".gz", ".zip")
ALLOWED_TABLES = {"inputs/approved_violation_groups.csv", "inputs/investigations_by_state.csv", "inputs/violation_weights.csv"}
NOT_TEXT = (".woff2", ".png", ".jpg", ".ico")


def git(*words, text=None):
    return subprocess.run(["git", *words], cwd=ROOT, capture_output=True, input=text, check=True).stdout


def found(text):
    hits = {what: {m.group() for m in pattern.finditer(text)} for what, pattern in LOOKS_LIKE.items()}
    return {what: sorted(h)[:5] for what, h in hits.items() if h}


def everything_ever_committed():
    """path and text of every version of every file, plus the commit messages."""
    names = dict(line.split(" ", 1) for line in git("rev-list", "--objects", "--all").decode().splitlines() if " " in line)
    out, at = git("cat-file", "--batch", text="\n".join(names).encode() + b"\n"), 0
    for sha, path in names.items():
        end = out.index(b"\n", at)
        kind, size = out[at:end].decode().split()[1:]
        body, at = out[end + 1:end + 1 + int(size)], end + 2 + int(size)
        if kind == "blob" and not path.endswith(NOT_TEXT):
            yield f"{path} ({sha[:8]})", body.decode("utf-8", "replace")
    yield "commit messages", git("log", "--all", "--format=%B").decode()


def files_now():
    for path in git("ls-files", "--cached", "--others", "--exclude-standard").decode().splitlines():
        if (ROOT / path).is_file():
            yield path


def test_nothing_ever_committed_looks_like_an_identifier():
    assert {name: hits for name, text in everything_ever_committed() if (hits := found(text))} == {}


def test_no_file_looks_like_it_holds_an_identifier():
    assert {p: hits for p in files_now() if not p.endswith(NOT_TEXT) and (hits := found((ROOT / p).read_text("utf-8", "replace")))} == {}


# A company number on its own is six or seven digits with no comma. These are the ones that aren't: a year and month, a
# date, a round number from the rules, and two made-up ones in the tests. Saved totals are counts, so they're checked by name.
BARE = re.compile(r"(?<![\w.,#-])\d{6,8}(?![\w.,-]*\d)(?!\w)")
COUNTS = ("results/", "docs/data_manifest.json", "RESULTS.md")


def bare_numbers(text):
    return {x for x in BARE.findall(text) if not re.fullmatch(r"20[0-3]\d(0[1-9]|1[0-2])([0-3]\d)?", x) and int(x) % 10_000 and x not in ("123456", "1234567")}


def test_no_bare_number_could_be_a_company():
    assert {name: hits for name, text in everything_ever_committed() if not name.startswith(COUNTS) and (hits := bare_numbers(text))} == {}
    assert {p: hits for p in files_now() if not p.endswith(NOT_TEXT) and not p.startswith(COUNTS) and (hits := bare_numbers((ROOT / p).read_text("utf-8", "replace")))} == {}
    assert bare_numbers("company = " + "76543" + "21") and not bare_numbers("on 20261229, over 160000 miles")


def test_saved_totals_have_no_field_for_a_company():
    def names(value):
        if isinstance(value, dict):
            yield from value
            for v in value.values():
                yield from names(v)
        elif isinstance(value, list):
            for v in value:
                yield from names(v)

    bad = re.compile(r"(^|_)(dot|dot_number|company|company_id|vin|plate|docket|phone|email|address|street|zip|legal_name|dba)$", re.I)
    for path in (ROOT / "results").rglob("*.json"):
        assert [k for k in names(json.loads(path.read_text("utf-8"))) if bad.search(k)] == [], path.name


def test_the_only_tables_are_the_published_rules():
    ever = {line.split(" ", 1)[1] for line in git("rev-list", "--objects", "--all").decode().splitlines() if " " in line}
    assert {p for p in ever | set(files_now()) if p.endswith(TABLES)} <= ALLOWED_TABLES


def test_raw_files_and_private_notes_are_ignored():
    for path in ("data/raw/x.parquet", "data/work/snap_main.parquet", "private/acceptance.json"):
        assert subprocess.run(["git", "check-ignore", "-q", path], cwd=ROOT).returncode == 0, path


# Built from pieces so this file passes its own scan.
@pytest.mark.parametrize("what, text", [
    ("a company number", "USDOT " + "1234567"), ("a company number", '"dot_number": ' + "76543"), ("a docket number", "MC-" + "123456"),
    ("a VIN", "1XKAD49X" + "04J000000"), ("a phone number", "(555) " + "555-0100"), ("an email address", "someone@" + "example.com")])
def test_the_scan_catches_made_up_ones(what, text):
    assert what in found(text)
