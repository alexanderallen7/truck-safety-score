"""Build the pages from results/results.json into _site. python -m tss.site

A page asks for a number by name. The build stops if a name isn't registered, or if a finished page shows a number
that isn't. --stand-in fills missing numbers with made-up ones, for looking at the layout, and says so on every page.
"""
import argparse
import itertools
import re
import shutil
import sys

import jinja2

from tss import parts, pictures, register, results
from tss.stage import ROOT

SITE = ROOT / "site"
OUT = ROOT / "_site"
URL = "https://alexanderallen7.github.io/truck-safety-score/"
REPO = "https://github.com/alexanderallen7/truck-safety-score"
PAPERS = {"README.md": ROOT / "README.md", "model_card.md": ROOT / "docs" / "model_card.md"}
PAGES = {"index": "The finding", "today": "How the score does today", "planner": "Inspection planner", "pricing": "Pricing example", "method": "Method and limits"}
METHODS = {"current": "Government's score", "approved": "Approved new version", "simple": "Simple rule", "glm": "GLM", "trees": "Boosted trees"}


class Numbers:
    """n("main.trees.share") is the text to show. n.value(...) is the number behind it, for the length of a bar."""

    def __init__(self, rows, stand_in=False):
        self.rows, self.stand_in, self.missing = rows, stand_in, set()

    def row(self, key):
        if key not in self.rows:
            if not self.stand_in:
                raise KeyError(f"no number is registered as {key}")
            self.missing.add(key)
            return {"text": "00", "value": 0.3}
        return self.rows[key]

    def __call__(self, key):
        return self.row(key)["text"]

    def value(self, key):
        return self.row(key)["value"]


def factors(rows):
    """The rating factors and their levels, as the pricing page lists them."""
    out, i = [], 1
    while f"price.f{i}.name" in rows:
        levels, j = [], 1
        while f"price.f{i}.l{j}.level" in rows:
            k = f"price.f{i}.l{j}"
            levels.append({"key": k, "level": rows[f"{k}.level"]["text"], "value": rows[f"{k}.relativity"]["value"], "base": rows[f"{k}.range"]["text"] == ""})
            j += 1
        out.append({"id": f"f{i}", "name": rows[f"price.f{i}.name"]["text"], "levels": levels})
        i += 1
    return out


def plans(rows):
    """What the planner page shows for each setting, keyed by the four choices. Text comes from the registry."""
    out = {}
    for i, choice in enumerate(itertools.product(*(range(len(v)) for v in parts.GRID.values()))):
        keys = [f"planner.grid{i}.{x}" for x in ("visits", "share", "s1", "s5", "s20", "s100", "s1000")]
        out["-".join(map(str, choice))] = [rows[k]["text"] if k in rows else "00" for k in keys]
    return out


def typed_in(template):
    """Numbers written straight into a page's source, outside anything the registry fills in."""
    text = re.sub(r"\{#.*?#\}|\{%.*?%\}|\{\{.*?\}\}", " ", template, flags=re.S)
    p = results.Visible()
    p.feed(re.sub(r"```.*?```|`[^`]*`|<code>.*?</code>", " ", text, flags=re.S))
    return results.numbers_in(" ".join(p.text))


def papers(n):
    """The README and the model card, as text."""
    env = jinja2.Environment(loader=jinja2.FileSystemLoader(SITE / "docs"), undefined=jinja2.StrictUndefined, trim_blocks=True, keep_trailing_newline=True)
    return {name: env.get_template(name).render(n=n, methods=METHODS, url=URL) for name in PAPERS}


def build(rows, out=OUT, stand_in=False, write_papers=True):
    env = jinja2.Environment(loader=jinja2.FileSystemLoader(SITE / "pages"), undefined=jinja2.StrictUndefined, autoescape=True,
                             trim_blocks=True, lstrip_blocks=True)
    n = Numbers(rows, stand_in)
    env.globals.update(n=n, methods=METHODS, pages=PAGES, stand_in=stand_in, url=URL, repo=REPO, factors=factors(rows), examples=register.EXAMPLES, plans=plans(rows), grid=parts.GRID, start=parts.START, css=jinja2.utils.markupsafe.Markup((SITE / "style.css").read_text("utf-8")))
    if out.exists():
        shutil.rmtree(out)
    out.mkdir()
    shutil.copytree(SITE / "fonts", out / "fonts")
    made, wrong = [], {}
    for page in PAGES:
        if not (SITE / "pages" / f"{page}.html").exists():
            if stand_in:
                continue
            raise FileNotFoundError(f"site/pages/{page}.html")
        html = env.get_template(f"{page}.html").render(page=page)
        (out / f"{page}.html").write_text(html, encoding="utf-8", newline="\n")
        made.append(page)
        if not stand_in and (unknown := results.unknown_numbers(html, rows, html=True)):
            wrong[page] = unknown
    if not stand_in:
        pictures.share(n, out / "share.png")
        for name, page in papers(n).items():
            if write_papers:
                PAPERS[name].write_text(page, encoding="utf-8", newline="\n")
            if unknown := results.unknown_numbers(page, rows):
                wrong[name] = unknown
        if write_papers:
            (ROOT / "docs" / "finding.svg").write_text(pictures.chart(n, METHODS), encoding="utf-8", newline="\n")
    if wrong:
        raise SystemExit(f"numbers on a page that aren't in RESULTS.md: {wrong}")
    return made, sorted(n.missing)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--stand-in", action="store_true")
    stand_in = a.parse_args().stand_in
    rows = results.load() if results.FILE.exists() or not stand_in else {}
    made, missing = build(rows, stand_in=stand_in)
    print(f"built {', '.join(made)}" + (f". STAND-IN numbers for {len(missing)} names" if stand_in else ""))


if __name__ == "__main__":
    sys.exit(main())
