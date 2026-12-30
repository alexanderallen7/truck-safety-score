"""The whole path from records to forecasts, on an invented world."""
from datetime import date

import numpy as np
import pandas as pd
import pytest

from tss import forecast, history, made_up, models, raw, stage
from tss.contest import Contest, band

AS_OF = date(2025, 12, 1)
BUILDERS = {
    "simple": lambda x: models.SimpleRule(20),
    "glm": lambda x: models.GLM(20),
    "trees": lambda x: models.Trees(models.base_columns(x), rounds=40, min_data_in_leaf=30),
}


@pytest.fixture(scope="module")
def world(tmp_path_factory):
    folder = tmp_path_factory.mktemp("world")
    return folder, made_up.world(folder)


@pytest.fixture(scope="module")
def db():
    return stage.connect("2GB", 4)


def test_scrambling_the_future_moves_no_forecast(world, db, tmp_path):
    folder, _ = world
    changed = made_up.scramble(folder, tmp_path, AS_OF)
    assert min(changed.values()) > 100
    before, after = (forecast.make(db, AS_OF, BUILDERS, f) for f in (folder, tmp_path))
    pd.testing.assert_frame_equal(before, after, check_exact=True)
    a, b = (history.scores(db, AS_OF, f)[["company", "flagged", "over", "new_over"]] for f in (folder, tmp_path))
    pd.testing.assert_frame_equal(a, b, check_exact=True)


def test_scrambling_the_past_does_move_them(world, db, tmp_path):
    folder, _ = world
    made_up.scramble(folder, tmp_path, date(2025, 6, 1))
    before, after = (forecast.make(db, AS_OF, BUILDERS, f) for f in (folder, tmp_path))
    both = before.merge(after, on="company", suffixes=("", "_after"))
    for name in BUILDERS:
        assert (both[name] != both[f"{name}_after"]).mean() > 0.5


def test_fleet_sizes_filed_later_dont_reach_the_strict_forecast(world, db, tmp_path):
    folder, _ = world
    changed = made_up.scramble(folder, tmp_path, AS_OF, companies_filed_later=True)
    assert changed["companies"] > 100
    before, after = (forecast.make(db, AS_OF, BUILDERS, f, filed_only=True) for f in (folder, tmp_path))
    pd.testing.assert_frame_equal(before, after, check_exact=True)


def test_every_method_finds_the_hidden_risk(world, db):
    folder, truth = world
    f = history.snapshot(db, AS_OF, folder)
    y = forecast.crash_counts(history.outcomes(db, AS_OF, date(2026, 10, 1), folder), f.company)
    c = Contest(f.trucks, y, f.flagged, band(f.trucks))
    made = forecast.make(db, AS_OF, BUILDERS, folder)
    assert (made.company == f.company).all()
    c.order("coin", np.random.default_rng(3).random(len(f)))
    for name in BUILDERS:
        c.order(name, made[name])
        assert c.share(name) > c.share("coin")
    c.order("truth", truth.set_index("company").risk[f.company])
    assert c.share("truth") > c.share("glm")


def test_held_back_crashes_cant_be_read(world, db, monkeypatch, tmp_path):
    folder, _ = world
    monkeypatch.setattr(raw, "FREEZE", tmp_path / "freeze.json")
    with pytest.raises(PermissionError):
        raw.later_crashes(db, date(2026, 10, 1), date(2026, 11, 1), folder)
    (tmp_path / "freeze.json").write_text("{}")
    raw.later_crashes(db, date(2026, 10, 1), date(2026, 11, 1), folder)
    assert len(db.fetchdf()) > 0


def test_a_record_counts_only_after_it_arrives(world, db):
    folder, _ = world
    raw.score_tables(db, AS_OF, folder)
    kept = db.execute("select count(*) from inspections").fetchone()[0]
    dated = db.execute(f"""select count(*) from {raw.folder_file(folder, 'inspections')}
                           where day < date '{AS_OF}' and day >= date '{AS_OF}' - interval 24 month""").fetchone()[0]
    assert 0 < kept < dated


def test_folds_keep_a_company_together():
    ids = np.arange(1, 10_001)
    assert (models.folds(ids) == models.folds(ids[::-1])[::-1]).all()
    assert np.bincount(models.folds(ids)).min() > 1800


def test_no_model_sees_a_state_or_an_owner(world, db):
    folder, _ = world
    x = models.table(history.features(db, AS_OF, folder))
    for word in ("state", "country", "owner", "us_based", "business", "company", "status", "authority", "filed"):
        assert not [c for c in x if word in c and c != "states_seen"], word
