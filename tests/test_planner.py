import itertools

import numpy as np
import pytest

from tss import planner

GAP = 1e-3      # how close to the best possible plan the solver has to prove it is


def problem(seed, n=2500, **kw):
    rng = np.random.default_rng(seed)
    trucks = np.minimum(np.ceil(rng.lognormal(2, 1.8, n)), 20_000)
    state = rng.choice(["TX", "CA", "OH", "RI", "WY", "TN"], n)
    return planner.Problem(trucks * rng.gamma(2, 0.01, n), trucks, state, total=0.05, **kw)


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
    p.total_hours, p.state_hours = 150.0, np.where(np.array(p.states) == "TX", 110.0, 90.0)
    best = max((p.reached(np.array(pick)) for pick in itertools.product([False, True], repeat=n)
                if p.meets_limits(np.array(pick))), default=0)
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
