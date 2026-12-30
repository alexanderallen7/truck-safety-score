"""The monthly record, run from start to finish on made-up companies."""
import json
from datetime import date

import pandas as pd
import pytest

from tss import made_up, models, month, raw, stage

FIRST = date(2026, 8, 1)
BUILDERS = {"simple": lambda x: models.SimpleRule(20), "glm": lambda x: models.GLM(20),
            "trees": lambda x: models.Trees(models.base_columns(x), rounds=30, min_data_in_leaf=30)}


@pytest.fixture(scope="module")
def setup(tmp_path_factory):
    base = tmp_path_factory.mktemp("month")
    made_up.world(base / "world")
    db = stage.connect("2GB", 4)
    how = dict(folder=base / "world", public=base / "record", private=base / "lists")
    assert month.save(db, FIRST, today=date(2026, 8, 2), builders=BUILDERS, data_day="2026-08-02", **how) == "saved"
    return base, db, how


def test_what_goes_public_has_no_companies_in_it(setup):
    base, _, _ = setup
    record = json.loads((base / "record" / "2026-08.json").read_text())
    rows = pd.read_csv(base / "lists" / "2026-08.csv")
    assert record["companies"] == len(rows) and record["grade"] is None
    assert "company" not in json.dumps(record).replace("companies", "")
    assert all(g["companies"] >= month.FEW for g in record["by_fleet_size"])


def test_every_method_picks_the_same_trucks(setup):
    rows = pd.read_csv(setup[0] / "lists" / "2026-08.csv")
    want = (rows.current * rows.trucks).sum()
    for m in ("approved", "simple", "glm", "trees"):
        assert (rows[m] * rows.trucks).sum() == pytest.approx(want, abs=0.01)


def test_a_saved_month_is_never_written_over(setup):
    base, db, how = setup
    before = (base / "record" / "2026-08.json").read_bytes()
    assert month.save(db, FIRST, today=date(2026, 8, 20), builders=BUILDERS, **how) == "already saved"
    assert (base / "record" / "2026-08.json").read_bytes() == before


def test_a_month_that_is_over_cant_be_forecast(setup):
    _, db, how = setup
    with pytest.raises(ValueError):
        month.save(db, date(2026, 7, 1), today=date(2026, 8, 2), builders=BUILDERS, **how)


def test_grading_waits_checks_the_fingerprint_and_happens_once(setup, tmp_path, monkeypatch):
    base, db, how = setup
    monkeypatch.setattr(raw, "FREEZE", tmp_path / "freeze.json")
    path, saved = base / "lists" / "2026-08.csv", (base / "lists" / "2026-08.csv").read_bytes()
    assert month.grade(db, FIRST, data_day="2026-12-29", **how).startswith("too early")
    path.write_bytes(saved.replace(b"1", b"2", 1))
    with pytest.raises(ValueError):
        month.grade(db, FIRST, data_day="2026-12-30", **how)
    path.write_bytes(saved)
    assert month.grade(db, FIRST, data_day="2026-12-30", **how) == "graded"
    g = json.loads((base / "record" / "2026-08.json").read_text())["grade"]
    assert g["crash_records"] > 0 and g["share"]["trees"] > 0
    assert month.grade(db, FIRST, data_day="2027-01-30", **how) == "already graded"


def test_cleaning_up_keeps_the_scoring_files_and_never_touches_the_study(tmp_path):
    raw_folder, work_folder = tmp_path / "2027-02-01", tmp_path / "work_2027-02-01"
    raw_folder.mkdir(), work_folder.mkdir()
    for name in ("sms_companies.parquet", "companies.parquet", "inspections.parquet", "manifest.json"):
        (raw_folder / name).write_text("x")
    month.tidy("2027-02-01", raw_folder, work_folder)
    assert sorted(p.name for p in raw_folder.iterdir()) == ["companies.parquet", "manifest.json", "sms_companies.parquet"]
    assert not work_folder.exists()
    with pytest.raises(ValueError):
        month.tidy(month.STUDY, tmp_path / month.STUDY, tmp_path / f"work_{month.STUDY}")
