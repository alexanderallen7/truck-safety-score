"""The whole path from records to forecasts, on an invented world."""
from datetime import date

import numpy as np
import pandas as pd
import pytest

from tss import forecast, history, look_ahead, made_up, models, raw, stage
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


def test_the_check_run_on_the_real_records_works_on_made_up_ones(world):
    folder, _ = world
    records, fleets, early = (look_ahead.stage(s, folder, builders=BUILDERS) for s in look_ahead.STAGES)
    zero = [records["forecasts_moved"], records["scores_moved"], fleets["filed_forecasts_moved"]]
    assert all(v == 0 for part in zero for k, v in part.items() if k not in ("companies", "in_both"))
    assert early["moved_when_the_past_is_scrambled"]["trees"] > 100
    assert not (folder / "scrambled").exists()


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


def test_ticket_results_and_crash_inspections_change_what_counts(world, db, tmp_path):
    day = date(2025, 10, 1)
    made_up.save(pd.DataFrame({"inspection_id": [1, 2], "company": [5, 5], "day": pd.to_datetime([day, day]), "known": pd.to_datetime([day, day]),
                               "level": [1, 1], "placarded": False, "tank": False, "after_crash": [False, True]}), tmp_path / "inspections.parquet")
    row = {"counts_from": pd.NaT, "violation_group": "g", "disqualifying": False, "dismissed": False, "lesser": False,
           "court_day": pd.Timestamp("2025-11-01")}
    made_up.save(pd.DataFrame([
        {**row, "inspection_id": 1, "code": "A", "category": "driver_fitness", "new_category": "driver_fitness", "weight": 8, "oos": True},
        {**row, "inspection_id": 1, "code": "B", "category": "driver_fitness", "new_category": "driver_fitness", "weight": 8, "oos": True, "dismissed": True},
        {**row, "inspection_id": 1, "code": "C", "category": "driver_fitness", "new_category": "driver_fitness", "weight": 8, "oos": True, "lesser": True},
        {**row, "inspection_id": 2, "code": "D", "category": "vehicle_maintenance", "new_category": "vehicle_maintenance", "weight": 4, "oos": True},
        {**row, "inspection_id": 2, "code": "E", "category": "driver_fitness", "new_category": "driver_fitness", "weight": 5, "oos": False},
    ]), tmp_path / "violations.parquet")
    made_up.save(pd.DataFrame({"company": [5], "day": pd.to_datetime([day]), "known": pd.to_datetime([day]), "hurt": True, "spill": False,
                               "not_preventable": False}), tmp_path / "crashes.parquet")
    folder, _ = world
    pd.read_parquet(folder / "companies.parquet").head(1).assign(company=5).to_parquet(tmp_path / "companies.parquet")
    count = lambda when: {(r[0], r[1], bool(r[2])) for r in (raw.score_tables(db, when, tmp_path), db.execute("select code, weight, oos from violations").fetchall())[1]}
    assert count(date(2025, 12, 1)) == {("A", 8, True), ("C", 1, False), ("E", 5, False)}
    assert count(date(2025, 10, 15)) == {("A", 8, True), ("B", 8, True), ("C", 8, True), ("E", 5, False)}     # before the court ruled


def test_folds_keep_a_company_together():
    ids = np.arange(1, 10_001)
    assert (models.folds(ids) == models.folds(ids[::-1])[::-1]).all()
    assert np.bincount(models.folds(ids)).min() > 1800


def test_no_model_sees_a_state_or_an_owner(world, db):
    folder, _ = world
    x = models.table(history.features(db, AS_OF, folder))
    for word in ("state", "country", "owner", "us_based", "business", "company", "status", "authority", "filed"):
        assert not [c for c in x if word in c and c != "states_seen"], word
