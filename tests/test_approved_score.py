"""The approved version of the score. Page numbers are in the SQL files."""
from datetime import date

import pytest

from tss import score

NEW = "new_flags"
HOS = "hours_of_service"


@pytest.fixture
def worked_example(fleet):
    """Foundational Document, table 9: the middles are 5 and 13 inspections, and a measure of 1.41 is the 51st
    percentile in one group and the 73rd in the other."""
    fleet.company(1)
    fleet.score()                      # makes every table the last step reads
    db = fleet.db
    for name in score.NEW_CATEGORIES:
        db.execute(f"delete from new_measured_{name}")
    for start, events, step, at in ((1000, 5, 1, 51), (2000, 13, 2, 73)):
        for i in range(101):
            fleet.company(start + i)
            db.execute("insert into new_measured_hours_of_service values (?,?,?,1,?,true,true,false)",
                       [start + i, 1.41 * i / at, events, step])
    for events in (4, 5, 8, 9, 10, 13, 40):
        fleet.company(events, us_based=False)              # so the example isn't in its own ranking
        db.execute("insert into new_measured_hours_of_service values (?,1.41,?,1,?,true,true,false)",
                   [events, events, 1 if events <= 10 else 2])
    score.run_file(db, "new_score/percentiles.sql")
    return lambda events: db.execute("select percentile from new_percentiles where company = ?", [events]).fetchone()[0]


@pytest.mark.parametrize("inspections, percentile", [(9, 62), (10, 65), (8, 59)])
def test_the_governments_worked_example(worked_example, inspections, percentile):
    assert round(worked_example(inspections)) == percentile


@pytest.mark.parametrize("inspections, percentile", [(5, 51), (13, 73), (4, 51), (40, 73)])
def test_at_and_past_the_middles(worked_example, inspections, percentile):
    assert worked_example(inspections) == pytest.approx(percentile)


@pytest.mark.parametrize("found, points", [
    ([("A", False, False)], 1),
    ([("A", True, False)], 2),
    ([("A", False, False), ("A", True, False), ("A", False, False)], 2),      # a group counts once
    ([("A", False, False), ("B", True, False)], 3),
])
def test_groups_and_weights(fleet, found, points):
    fleet.company(1)
    fleet.inspect(1, new=[(HOS, *row) for row in found])
    fleet.score()
    assert fleet.get(HOS, 1, table=NEW) == points


def test_unsafe_driving_doubles_for_disqualifying_and_not_for_out_of_service(fleet):
    for n, row in ((1, (True, False)), (2, (False, True))):
        fleet.company(n, trucks=1)
        fleet.inspect(n, new=[("unsafe_driving", "A", *row)])
    fleet.score()
    assert fleet.get("unsafe_driving", 1, table=NEW) == 1 * 3
    assert fleet.get("unsafe_driving", 2, table=NEW) == 2 * 3


def test_the_cap_of_30_is_gone(fleet):
    fleet.company(1)
    fleet.inspect(1, new=[(HOS, str(i), True, False) for i in range(20)])
    fleet.score()
    assert fleet.get(HOS, 1, table=NEW) == 40


@pytest.mark.parametrize("combination, per_truck, factor", [
    (True, 200_001, 1.6), (True, 250_000, 1.6), (True, 250_001, 1), (False, 250_000, 3), (False, 250_001, 1)])
def test_use_factor_reaches_250_000_miles(fleet, combination, per_truck, factor):
    fleet.company(1, trucks=1, combination=combination, miles=per_truck)
    fleet.score()
    assert fleet.db.execute("select weighted_trucks from new_exposure").fetchone()[0] == pytest.approx(factor)


def test_a_violation_in_the_last_year_is_needed_even_on_the_latest_inspection(fleet):
    fleet.company(1)
    for _ in range(3):
        fleet.inspect(1, day=date(2025, 9, 1), found=[(HOS, "X", 5, False)], new=[(HOS, "A", False, False)])
    fleet.score()
    assert fleet.get(HOS, 1, "percentile") is not None                # the score in use keeps it
    assert fleet.get(HOS, 1, "percentile", table=NEW) is None


def test_driver_fitness_ranks_straight_and_combination_fleets_apart(fleet):
    for n, combination in ((1, True), (2, True), (3, False), (4, False)):
        fleet.company(n, combination=combination)
        for _ in range(5):
            fleet.inspect(n, new=[("driver_fitness", str(i), False, False) for i in range(n)])
    fleet.score()
    assert [fleet.get("driver_fitness", n, "percentile", NEW) for n in (1, 2, 3, 4)] == [0, 100, 0, 100]


@pytest.mark.parametrize("tanks, segment", [(2, 2), (3, 1), (6, 1)])
def test_hazmat_ranks_tank_companies_apart(fleet, tanks, segment):
    fleet.company(1)
    for i in range(6):
        fleet.inspect(1, placarded=True, tank=i < tanks, new=[("hazardous_materials", "A", False, False)])
    fleet.score()
    assert fleet.db.execute("select segment from new_measured_hazardous_materials").fetchone()[0] == segment


def test_new_cutoffs(fleet):
    fleet.company(1)
    fleet.company(2, passenger=True)
    fleet.company(3, permit=True)
    for n in (1, 2, 3):
        fleet.inspect(n, placarded=n == 3, new=[(c, "A", False, False) for c in ("driver_fitness", "hazardous_materials")])
    fleet.score()
    assert [fleet.get("driver_fitness", n, "cutoff", NEW) for n in (1, 2, 3)] == [90, 75, 85]
    assert fleet.get("hazardous_materials", 3, "cutoff", NEW) == 90
