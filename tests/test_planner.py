import itertools

import numpy as np
import pytest

from tss import planner

GAP = 1e-3      # how close to the best possible plan the solver has to prove it is


def problem(seed, n=2500, **kw):
    rng = np.random.default_rng(seed)
    trucks = np.minimum(np.ceil(rng.lognormal(2, 1.8, n)), 20_000)
    state = rng.choice(["TX", "CA", "OH", "RI", "WY", "TN"], n)
    p = planner.Problem(trucks * rng.gamma(2, 0.01, n), trucks, state, **{"total": 0.2, **kw})
    # Only six states are in this world, so the hours are what those six did.
    done = planner.hours_by_state()
    p.total_hours = 0.2 * sum(done[s] for s in set(state))
    return p


@pytest.mark.parametrize("seed", [1, 2, 3])
@pytest.mark.parametrize("settings", [{}, {"floor": 0}, {"room": None}, {"room": 0.0, "floor": 0.05},
                                      {"hours": "grows twice as fast"}, {"hours": "the same for everyone"}])
def test_the_plan_is_at_least_as_good_as_going_down_the_list(seed, settings):
    p = problem(seed, **settings)
    plan = p.solve(gap=GAP)
    assert p.meets_limits(plan)
    for score in (p.expected, p.expected / p.hours):
        listed = p.down_the_list(score)
        assert p.meets_limits(listed) and listed.any()
        assert p.reached(plan) >= p.reached(listed) * (1 - GAP)


def test_against_every_possible_plan():
    rng = np.random.default_rng(4)
    n = 14
    trucks = rng.choice([2, 10, 50, 300, 2000], n)
    p = planner.Problem(rng.random(n), trucks, rng.choice(["TX", "WY"], n), floor=0.1)
    p.total_hours, p.state_hours = 220.0, np.where(np.array(p.states) == "TX", 160.0, 150.0)
    assert 0 < p.least().max() <= 22.0
    best = max((p.reached(np.array(pick)) for pick in itertools.product([False, True], repeat=n)
                if p.meets_limits(np.array(pick))), default=0)
    assert best > 0
    assert p.reached(p.solve(gap=0)) == pytest.approx(best)


def test_a_limit_can_only_cost_something():
    open_plan = problem(7, room=None, floor=0)
    tight = problem(7, room=0.0, floor=0.15)
    assert open_plan.reached(open_plan.solve(gap=GAP)) >= tight.reached(tight.solve(gap=GAP)) * (1 - GAP)


def test_leaving_out_companies_too_far_down_changes_nothing():
    p = problem(9, n=800)
    q = problem(9, n=800)
    q.candidates = lambda: np.flatnonzero(q.state >= 0)
    assert p.reached(p.solve(gap=1e-6)) == pytest.approx(q.reached(q.solve(gap=1e-6)), rel=1e-5)


def test_nothing_beats_the_ceiling_and_the_plan_is_close_to_it():
    p = problem(11)
    plan = p.reached(p.solve(gap=GAP))
    assert plan <= p.bound * (1 + 1e-9)
    assert plan >= p.bound * 0.98


def test_a_group_with_few_companies_doesnt_hold_the_rest_back():
    """A floor counted in visits once capped the whole plan at ten times the number of very large companies."""
    rng = np.random.default_rng(12)
    trucks = np.r_[np.full(5, 5000), rng.integers(1, 900, 3000)]
    p = planner.Problem(rng.random(3005), trucks, np.full(3005, "TX"), total=0.05, room=None)
    plan = p.solve(gap=GAP)
    assert p.hours[plan].sum() > 0.99 * p.total_hours
    assert (p.group[plan] == 4).sum() >= 3


def test_hours_follow_the_kind_of_investigation():
    """A focused visit takes 11.75 hours and an off-site one 8.50, so a state's hours aren't its count times a full visit."""
    ak = planner.last_year()["AK"]
    assert ak["investigations"] == ak["full_on_site"] + ak["focused_on_site"] + ak["off_site"] + ak["other"]
    assert planner.hours_by_state()["AK"] == pytest.approx(7 * 16.88 + 3 * 11.75 + 7 * 8.50)
    assert all(r["investigations"] == sum(r[k] for k in planner.BY_KIND) for r in planner.last_year().values())
