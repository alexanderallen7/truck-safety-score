"""Each rule of the score in use, tested at its edges. Page numbers are in the SQL files."""
from datetime import date

import pytest

HOS = "hours_of_service"
LOG = (HOS, "3958A", 5, False)
LOG_OOS = (HOS, "3958A", 5, True)
NOV_1 = date(2026, 11, 1)          # inside six months of November 27, 2026


# --- time weights ---------------------------------------------------------------------------------------------
@pytest.mark.parametrize("day, weight", [
    (date(2026, 11, 27), 3),       # the day of the run
    (date(2026, 5, 28), 3),        # last day that counts three times
    (date(2026, 5, 27), 2),        # exactly six months back
    (date(2025, 11, 28), 2),       # last day that counts twice
    (date(2025, 11, 27), 1),       # exactly a year back
    (date(2024, 11, 28), 1),       # last day that counts at all
    (date(2024, 11, 27), None),    # exactly two years back
    (date(2026, 11, 28), None),    # after the run
])
def test_time_weight(fleet, day, weight):
    fleet.company(1)
    fleet.inspect(1, day=day)
    fleet.score()
    got = fleet.db.execute("select time_weight from dated_inspections").fetchall()
    assert got == ([] if weight is None else [(weight,)])


def test_newer_inspections_weigh_more(fleet):
    fleet.company(1)
    fleet.inspect(1, day=date(2026, 11, 1), found=[LOG])       # 5 points x 3
    fleet.inspect(1, day=date(2025, 6, 1))                     # clean, weight 1
    fleet.score()
    assert fleet.get(HOS, 1) == pytest.approx(5 * 3 / (3 + 1))


# --- counting violations --------------------------------------------------------------------------------------
def test_same_violation_twice_counts_once(fleet):
    fleet.company(1)
    fleet.inspect(1, found=[LOG, LOG])
    fleet.score()
    assert fleet.get(HOS, 1) == 5


def test_two_different_violations_both_count(fleet):
    fleet.company(1)
    fleet.inspect(1, found=[LOG, (HOS, "3953A", 7, False)])
    fleet.score()
    assert fleet.get(HOS, 1) == 12


def test_out_of_service_adds_two_once(fleet):
    fleet.company(1)
    fleet.inspect(1, found=[LOG_OOS, LOG_OOS, LOG])
    fleet.score()
    assert fleet.get(HOS, 1) == 7


@pytest.mark.parametrize("category, level, adds", [
    ("hours_of_service", 3, 2), ("driver_fitness", 3, 2), ("vehicle_maintenance", 5, 2),
    ("controlled_substances", 3, 0),
])
def test_where_out_of_service_adds(fleet, category, level, adds):
    fleet.company(1)
    fleet.inspect(1, level=level, found=[(category, "X", 4, True)])
    fleet.score()
    assert fleet.get(category, 1) == 4 + adds


def test_unsafe_driving_adds_nothing_for_out_of_service(fleet):
    fleet.company(1, trucks=1)
    fleet.inspect(1, found=[("unsafe_driving", "X", 4, True)])
    fleet.score()
    assert fleet.get("unsafe_driving", 1) == 4 * 3


def test_cap_of_30_comes_before_the_time_weight(fleet):
    fleet.company(1, trucks=1)
    fleet.inspect(1, found=[("unsafe_driving", str(i), 10, False) for i in range(4)])
    fleet.score()
    assert fleet.get("unsafe_driving", 1) == 30 * 3


def test_cap_is_kept_apart_by_category(fleet):
    fleet.company(1)
    fleet.inspect(1, found=[(HOS, str(i), 10, False) for i in range(3)] + [("driver_fitness", "Y", 8, False)])
    fleet.score()
    assert fleet.get(HOS, 1) == 30
    assert fleet.get("driver_fitness", 1) == 8


# --- which inspections count ----------------------------------------------------------------------------------
@pytest.mark.parametrize("category, levels", [
    ("hours_of_service", {1, 2, 3, 6}), ("driver_fitness", {1, 2, 3, 6}), ("vehicle_maintenance", {1, 2, 5, 6}),
    ("unsafe_driving", {1, 2, 3, 6}), ("hazardous_materials", {1, 2, 5, 6}),
])
def test_inspection_levels(fleet, category, levels):
    for level in range(1, 8):
        fleet.company(level, trucks=1)
        fleet.inspect(level, level=level, placarded=True, found=[(category, "X", 4, False)])
    fleet.score()
    assert {n for n in range(1, 8) if fleet.get(category, n)} == levels


def test_controlled_substances_takes_other_levels_only_with_a_violation(fleet):
    fleet.company(1)
    fleet.inspect(1, level=1)
    fleet.inspect(1, level=5)                                                          # clean, so left out
    fleet.inspect(1, level=5, found=[("controlled_substances", "3925A", 10, False)])   # counts
    fleet.score()
    assert fleet.get("controlled_substances", 1) == pytest.approx(10 / 2)


def test_hazmat_needs_a_placarded_load(fleet):
    fleet.company(1)
    fleet.inspect(1, placarded=False, found=[("hazardous_materials", "X", 4, False)])
    fleet.inspect(1, placarded=True, found=[("hazardous_materials", "X", 6, False)])
    fleet.score()
    assert fleet.get("hazardous_materials", 1) == 6


# --- trucks and miles ----------------------------------------------------------------------------------------
def test_average_of_three_fleet_sizes(fleet):
    fleet.company(1, trucks=4, trucks_6=2, trucks_18=3)
    fleet.inspect(1, found=[("unsafe_driving", "X", 6, False)])
    fleet.score()
    assert fleet.get("unsafe_driving", 1) == pytest.approx(6 * 3 / 3)


@pytest.mark.parametrize("combination, per_truck, factor", [
    (True, 79_999, 1), (True, 80_000, 1), (True, 120_000, 1 + 40_000 / 133_333), (True, 160_000, 1 + 80_000 / 133_333),
    (True, 160_001, 1.6), (True, 200_000, 1.6), (True, 200_001, 1), (True, None, 1),
    (False, 19_999, 1), (False, 20_000, 1), (False, 40_000, 2), (False, 60_000, 3), (False, 60_001, 3),
    (False, 200_000, 3), (False, 200_001, 1), (False, None, 1),
])
def test_use_factor(fleet, combination, per_truck, factor):
    fleet.company(1, trucks=1, combination=combination, miles=per_truck)
    fleet.score()
    assert fleet.db.execute("select weighted_trucks from exposure").fetchone()[0] == pytest.approx(factor)


# --- crashes -------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("hurt, spill, weight", [(False, False, 1), (True, False, 2), (False, True, 2), (True, True, 3)])
def test_crash_weights(fleet, hurt, spill, weight):
    fleet.company(1, trucks=1)
    fleet.crash(1, hurt=hurt, spill=spill)
    fleet.score()
    assert fleet.get("crash", 1) == weight * 3


def test_crashes_ruled_not_preventable_are_left_out(fleet):
    fleet.company(1, trucks=1)
    fleet.crash(1)
    fleet.crash(1, not_preventable=True)
    fleet.score()
    assert fleet.get("crash", 1, "events") == 1


# --- enough data --------------------------------------------------------------------------------------------
def ranked_peers(fleet, category, level=1, count=10, **kw):
    """Twenty plain companies to be ranked against, numbered from 100."""
    for n in range(100, 120):
        fleet.company(n)
        for i in range(count):
            found = [(category, str(j), 1, False) for j in range(1 + n % 7)]
            fleet.inspect(n, level=level, found=found, **kw)


@pytest.mark.parametrize("category, needed", [("hours_of_service", 3), ("vehicle_maintenance", 5), ("driver_fitness", 5),
                                              ("hazardous_materials", 5), ("unsafe_driving", 3)])
def test_inspections_needed_for_a_percentile(fleet, category, needed):
    ranked_peers(fleet, category, placarded=True)
    for company, count in ((1, needed - 1), (2, needed)):
        fleet.company(company)
        for _ in range(count):
            fleet.inspect(company, placarded=True, found=[(category, "X", 9, False)])
    fleet.score()
    assert fleet.get(category, 1, "percentile") is None
    assert fleet.get(category, 2, "percentile") is not None


def test_enough_inspections_but_too_few_with_a_violation(fleet):
    ranked_peers(fleet, HOS)
    fleet.company(1)
    for found in ([LOG], [LOG], [], [], []):
        fleet.inspect(1, found=found)
    fleet.score()
    assert fleet.get(HOS, 1, "percentile") is None


def test_one_controlled_substances_violation_is_enough(fleet):
    fleet.company(1)
    fleet.inspect(1, found=[("controlled_substances", "X", 10, False)])
    fleet.score()
    assert fleet.get("controlled_substances", 1, "percentile") is not None


def test_two_crashes_are_needed(fleet):
    for company, count in ((1, 1), (2, 2), (3, 2)):
        fleet.company(company, trucks=company)
        for _ in range(count):
            fleet.crash(company)
    fleet.score()
    assert fleet.get("crash", 1, "percentile") is None
    assert fleet.get("crash", 2, "percentile") == 100


# --- old violations -----------------------------------------------------------------------------------------
def test_old_violations_drop_the_percentile_unless_on_the_latest_inspection(fleet):
    ranked_peers(fleet, HOS)
    old = date(2025, 9, 1)
    fleet.company(1)
    fleet.company(2)
    for company in (1, 2):
        for _ in range(3):
            fleet.inspect(company, day=old, found=[LOG])
    fleet.inspect(1, day=NOV_1)                                # a clean one since
    fleet.score()
    assert fleet.get(HOS, 1, "percentile") is None
    assert fleet.get(HOS, 2, "percentile") is not None


def test_unsafe_driving_has_no_latest_inspection_rule(fleet):
    ranked_peers(fleet, "unsafe_driving")
    fleet.company(1)
    for _ in range(3):
        fleet.inspect(1, day=date(2025, 9, 1), found=[("unsafe_driving", "X", 5, False)])
    fleet.score()
    assert fleet.get("unsafe_driving", 1, "percentile") is None


# --- percentiles --------------------------------------------------------------------------------------------
def test_percentiles_run_from_0_to_100_in_order(fleet):
    for n in range(1, 6):
        fleet.company(n)
        for _ in range(3):
            fleet.inspect(n, found=[(HOS, "X", n, False)])
    fleet.score()
    assert [fleet.get(HOS, n, "percentile") for n in range(1, 6)] == [0, 25, 50, 75, 100]


def test_groups_are_ranked_apart(fleet):
    for n, count in ((1, 10), (2, 10), (3, 11), (4, 11)):
        fleet.company(n)
        for _ in range(count):
            fleet.inspect(n, found=[(HOS, "X", n, False)])
    fleet.score()
    assert [fleet.get(HOS, n, "percentile") for n in range(1, 5)] == [0, 100, 0, 100]


@pytest.mark.parametrize("combination, counts, groups", [
    (True, [3, 8, 9, 21, 22, 57, 58, 149, 150], [1, 1, 2, 2, 3, 3, 4, 4, 5]),
    (False, [3, 4, 5, 8, 9, 18, 19, 49, 50], [11, 11, 12, 12, 13, 13, 14, 14, 15]),
])
def test_unsafe_driving_groups(fleet, combination, counts, groups):
    for n, count in enumerate(counts):
        fleet.company(n, combination=combination)
        for _ in range(count):
            fleet.inspect(n, found=[("unsafe_driving", "X", 1, False)])
    fleet.score()
    got = fleet.db.execute("select peer_group from measured_unsafe_driving order by company").fetchall()
    assert [g for (g,) in got] == groups


@pytest.mark.parametrize("combination, counts, groups", [
    (True, [2, 3, 4, 6, 7, 16, 17, 45, 46], [1, 1, 2, 2, 3, 3, 4, 4, 5]),
    (False, [2, 3, 4, 5, 8, 9, 26, 27], [11, 12, 12, 13, 13, 14, 14, 15]),
])
def test_crash_groups(fleet, combination, counts, groups):
    for n, count in enumerate(counts):
        fleet.company(n, combination=combination)
        for _ in range(count):
            fleet.crash(n)
    fleet.score()
    got = fleet.db.execute("select peer_group from measured_crash order by company").fetchall()
    assert [g for (g,) in got] == groups


def test_foreign_and_local_companies_are_placed_and_not_ranked(fleet):
    for n in range(1, 4):
        fleet.company(n)
        for _ in range(3):
            fleet.inspect(n, found=[(HOS, "X", n * 2, False)])            # measures 2, 4, 6
    for n, kw in ((10, dict(us_based=False)), (11, dict(interstate=False))):
        fleet.company(n, **kw)
        for _ in range(3):
            fleet.inspect(n, found=[(HOS, "X", 5, False)])                # between 4 and 6
    fleet.score()
    assert [fleet.get(HOS, n, "percentile") for n in (1, 2, 3)] == [0, 50, 100]
    assert [fleet.get(HOS, n, "percentile") for n in (10, 11)] == [50, 50]


def test_unsafe_driving_of_250_goes_to_100_and_out_of_the_ranking(fleet):
    for n, trucks in ((1, 10), (2, 5), (3, 0.3)):
        fleet.company(n, trucks=trucks)
        for _ in range(3):
            fleet.inspect(n, found=[("unsafe_driving", "X", 10, False)])
    fleet.score()
    assert fleet.get("unsafe_driving", 3) >= 250
    assert [fleet.get("unsafe_driving", n, "percentile") for n in (1, 2, 3)] == [0, 100, 100]


# --- cutoffs -----------------------------------------------------------------------------------------------
def test_cutoffs_by_kind_of_company(fleet):
    fleet.company(1)
    fleet.company(2, passenger=True)
    fleet.company(3, permit=True)
    for n in (1, 2, 3):
        for _ in range(3):
            fleet.inspect(n, found=[LOG])
    fleet.score()
    assert [fleet.get(HOS, n, "cutoff") for n in (1, 2, 3)] == [65, 50, 60]


@pytest.mark.parametrize("recent, old, plain, is_hazmat", [
    (1, 1, 0, True), (2, 0, 0, True), (0, 2, 0, False), (1, 0, 0, False), (1, 1, 38, True), (1, 1, 39, False),
])
def test_who_gets_the_hazmat_cutoff(fleet, recent, old, plain, is_hazmat):
    fleet.company(1)
    for _ in range(recent):
        fleet.inspect(1, placarded=True)
    for _ in range(old):
        fleet.inspect(1, day=date(2025, 6, 1), placarded=True)
    for _ in range(plain):
        fleet.inspect(1)
    fleet.score()
    assert (fleet.db.execute("select count(*) from hazmat_companies").fetchone()[0] == 1) is is_hazmat


def test_flag_is_at_or_over_the_cutoff(fleet):
    for n in range(0, 21):                                             # percentiles 0, 5, 10 ... 100
        fleet.company(n)
        for _ in range(3):
            fleet.inspect(n, found=[(HOS, "X", n + 1, False)])
    fleet.score()
    assert fleet.get(HOS, 13, "percentile") == pytest.approx(65)
    assert fleet.get(HOS, 13, "flagged") is True
    assert fleet.get(HOS, 12, "flagged") is False
