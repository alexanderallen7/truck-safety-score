"""Every number the site and the README show, with a name. RESULTS.md is written from here.

A page asks for a number by its name, so it can't quote one that isn't registered. After the pages are built, every
number a reader can see is looked up again, and the build stops if one isn't here.
"""
import json
import re
from decimal import ROUND_HALF_UP, Decimal
from html.parser import HTMLParser

from tss.stage import ROOT

FILE = ROOT / "results" / "results.json"
PAGE = ROOT / "RESULTS.md"
ABOUT = {
    "data": "what was downloaded", "key": "the rebuilt score against the published one", "main": "the main test",
    "dates": "the other forecast dates", "october": "October 2026, held back until the methods were frozen",
    "size": "the main test by fleet size", "check": "the ways the result could be wrong", "category": "the current score, one category at a time",
    "wrong": "companies picked that had no crash afterward", "miles": "the same contest with miles in place of trucks",
    "plan": "the analysis plan", "planner": "the inspection planner", "price": "the pricing example",
    "model": "the models", "rule": "rules and settings that were fixed, and dates", "run": "the rebuild", "source": "numbers from other people's work",
}


def rounded(value, digits):
    """An exact half rounds away from zero, the way a browser does it."""
    return float(Decimal(repr(float(value))).quantize(Decimal(1).scaleb(-digits), rounding=ROUND_HALF_UP)) + 0.0


def whole(v):
    return f"{int(rounded(v, 0)):,}"


def number(v, digits=2):
    return f"{rounded(v, digits):,.{digits}f}"


def percent(v, digits=1):
    return f"{rounded(v * 100, digits):.{digits}f}%"


def points(v, digits=1):
    return f"{rounded(v * 100, digits):.{digits}f}"


def millions(v, digits=2):
    return f"{rounded(v / 1e6, digits):.{digits}f} million"


class Registry:
    def __init__(self):
        self.rows = {}

    def add(self, key, value, text=None, note=""):
        if key in self.rows:
            raise KeyError(f"{key} is registered twice")
        if key.split(".")[0] not in ABOUT:
            raise KeyError(f"{key} doesn't start with a known group")
        text = str(value) if text is None else text
        self.rows[key] = {"value": value, "text": text, "note": note}
        return text

    def save(self):
        FILE.parent.mkdir(exist_ok=True)
        FILE.write_text(json.dumps(self.rows, indent=1, default=float) + "\n", encoding="utf-8", newline="\n")
        PAGE.write_text(self.markdown(), encoding="utf-8", newline="\n")

    def markdown(self):
        out = ["# Results", "", "Every number on the site and in the README. The code writes this file, and the site build stops if a page",
               "shows a number that isn't here. Exact values are in [results/results.json](results/results.json).", ""]
        for group, about in ABOUT.items():
            rows = {k: v for k, v in self.rows.items() if k.split(".")[0] == group}
            if rows:
                out += [f"## {group}", "", f"{about[0].upper()}{about[1:]}.", "", "| Name | Shown as | What it is |", "|---|---|---|"]
                out += [f"| `{k}` | {v['text']} | {v['note']} |" for k, v in rows.items()] + [""]
        return "\n".join(out)


def load():
    return json.loads(FILE.read_text(encoding="utf-8"))


# ------------------------------------------------------------------ checking the pages

NUMBER = re.compile(r"(?<![\w.#/-])[-+]?\$?\d[\d,]*(?:\.\d+)?%?")


class Visible(HTMLParser):
    """The text a reader can see, including chart labels, alt text and descriptions."""
    SKIP = {"script", "style", "template"}

    def __init__(self):
        super().__init__()
        self.text, self.depth = [], 0

    def handle_starttag(self, tag, attrs):
        self.depth += tag in self.SKIP
        a = dict(attrs)
        self.text += [a[k] for k in ("alt", "aria-label", "title") if a.get(k)]
        if tag == "meta" and a.get("name", a.get("property", "")).split(":")[-1] in ("description", "title"):
            self.text.append(a.get("content") or "")

    def handle_endtag(self, tag):
        self.depth -= tag in self.SKIP

    def handle_data(self, data):
        if not self.depth:
            self.text.append(data)


def numbers_in(text):
    return {n.lstrip("+-$").rstrip("%").rstrip(",") for n in NUMBER.findall(text.replace("\u2212", "-").replace("\u2013", " to "))}


def unknown_numbers(text, rows, html=False):
    if html:
        p = Visible()
        p.feed(text)
        text = " ".join(p.text)
    known = set()
    for row in rows.values():
        known |= numbers_in(row["text"])
    return sorted(numbers_in(text) - known)
