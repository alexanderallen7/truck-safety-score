"""The pages, built from the committed totals into a scratch folder."""
import json
import re
from html.parser import HTMLParser

import pytest

from tss import register, results, site
from tss.stage import ROOT

NEVER = ["\u2014", "will crash", "caught", "deadly", "dangerous", " beat ", "beats", "leverage", "robust", "seamless", "ultimately", "moreover", "furthermore"]


@pytest.fixture(scope="module")
def pages(tmp_path_factory):
    out = tmp_path_factory.mktemp("site") / "_site"
    made, missing = site.build(results.load(), out, write_papers=False)
    assert missing == [] and set(made) == set(site.PAGES)
    return {p: (out / f"{p}.html").read_text("utf-8") for p in made}, out


class Outline(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.tags = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

    def all(self, tag):
        return [a for t, a in self.tags if t == tag]


def words(html):
    p = results.Visible()
    p.feed(html)
    return " ".join(" ".join(p.text).split())


def test_the_registry_matches_the_committed_totals():
    r = register.build()
    assert json.loads(json.dumps(r.rows, default=float)) == results.load()
    assert results.PAGE.read_text("utf-8") == r.markdown()


def test_the_readme_and_model_card_are_the_ones_the_build_writes():
    for name, text in site.papers(site.Numbers(results.load())).items():
        assert site.PAPERS[name].read_text("utf-8") == text, name


def test_a_result_is_never_typed_into_a_page():
    """A number in a page's source has to be a fixed setting, a date or somebody else's figure. Results come by name."""
    fixed = set()
    for k, row in results.load().items():
        if k.split(".")[0] in ("rule", "source") or k in ("price.one", "price.example_step"):
            fixed |= results.numbers_in(row["text"])
    for path in [*(site.SITE / "pages").glob("*.html"), *(site.SITE / "docs").glob("*.md")]:
        assert site.typed_in(path.read_text("utf-8")) <= fixed, path.name


def test_the_build_stops_on_a_number_that_isnt_registered(tmp_path):
    rows = results.load()
    del rows["main.trees.share"]
    with pytest.raises(KeyError):
        site.build(rows, tmp_path / "a", write_papers=False)
    assert results.unknown_numbers("<p>It was 987.6%</p>", results.load(), html=True) == ["987.6"]


def test_every_page_with_crash_numbers_says_they_dont_show_fault(pages):
    for name, html in pages[0].items():
        assert re.search(r"crash records? (doesn't|don't) (say who was at|show) fault", words(html), re.I), name


def test_words_the_project_stays_away_from(pages):
    texts = {**{k: words(v) for k, v in pages[0].items()}, **{p.name: p.read_text("utf-8") for p in site.PAPERS.values()}}
    assert {(name, w) for name, text in texts.items() for w in NEVER if w in f" {text.lower()} "} == set()


def test_each_page_has_what_a_browser_a_keyboard_and_a_shared_link_need(pages):
    built, out = pages
    titles = set()
    for name, html in built.items():
        o = Outline(html)
        assert len(o.all("h1")) == 1 and o.all("html")[0]["lang"] == "en" and len(o.all("main")) == 1, name
        ids = [a["id"] for _, a in o.tags if "id" in a]
        assert len(ids) == len(set(ids)), name
        assert {a["for"] for a in o.all("label")} == {a["id"] for a in o.all("select")}, name
        assert all("tabindex" in a and "aria-label" in a for t, a in o.tags if a.get("class") == "scroll"), name
        meta = {a.get("property") or a.get("name"): a.get("content") for a in o.all("meta")}
        assert 50 < len(meta["description"]) < 250 and meta["og:image"] == site.URL + "share.png", name
        assert meta["og:title"] and meta["og:url"].startswith(site.URL), name
        titles.add(re.search("<title>(.*?)</title>", html).group(1))
        assert site.REPO in [a["href"] for a in o.all("a")], name
        for a in o.all("a"):
            href = a["href"]
            assert href.startswith(("https://", "#")) or (out / href).exists(), (name, href)
        assert not [a for t in ("script", "img", "iframe") for a in o.all(t) if a.get("src", "").startswith("http")], name
    assert len(titles) == len(built)
    assert (out / "share.png").stat().st_size < 300_000


def test_what_needs_javascript_is_hidden_without_it(pages):
    for name, html in pages[0].items():
        o = Outline(html)
        assert bool(o.all("script")) == (name in ("planner", "pricing")), name
        if o.all("script"):
            assert any(a.get("id") == "try" and "hidden" in a for a in o.all("section")), name
            assert o.all("table"), name
            assert "[hidden]{display:none!important}" in html, name          # .form sets display, which would win otherwise


def test_the_home_page_is_light(pages):
    _, out = pages
    assert (out / "index.html").stat().st_size + sum(f.stat().st_size for f in (out / "fonts").glob("*.woff2")) < 300_000


def test_the_planner_page_has_an_answer_for_every_setting():
    rows = results.load()
    plans = site.plans(rows)
    sizes = [len(v) for v in site.parts.GRID.values()]
    assert len(plans) == sizes[0] * sizes[1] * sizes[2] * sizes[3]
    assert not [k for k, v in plans.items() if "00" in v]
    start = "-".join(str(v.index(site.parts.START[k])) for k, v in site.parts.GRID.items())
    assert plans[start][:2] == [rows["planner.best.visits"]["text"], rows["planner.best.share"]["text"]]
