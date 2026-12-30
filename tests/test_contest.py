import numpy as np
import pytest

from tss.contest import BAND_ENDS, Contest, band, interval


def test_bands_end_where_the_plan_says():
    assert [int(b) for b in band(np.array([1, 2, 3, 4, 5, 6, 2500, 2501]))] == [0, 1, 2, 3, 3, 4, 13, 14]
    assert len(BAND_ENDS) + 1 == 15


def make(seed=0, n=4000):
    rng = np.random.default_rng(seed)
    trucks = rng.integers(1, 400, n)
    risk = rng.gamma(2, 1, n)
    crashes = rng.poisson(trucks * risk * 0.01)
    c = Contest(trucks, crashes, rng.random(n) < 0.2, band(trucks))
    c.order("truth", risk)
    c.order("backward", -risk)
    c.order("coin", rng.random(n))
    return c


def test_every_method_gets_the_same_trucks_in_every_band():
    c = make()
    given = np.bincount(c.cells, c.size * c.flagged)
    for name in ("truth", "backward", "coin"):
        assert np.bincount(c.cells, c.size * c.part(name)) == pytest.approx(given)


def test_the_same_holds_in_a_resample():
    c = make()
    w = np.random.default_rng(5).poisson(1, c.n).astype(float)
    given = np.bincount(c.cells, c.size * c.flagged * w)
    for name in ("truth", "coin"):
        assert np.bincount(c.cells, c.size * c.part(name, w) * w) == pytest.approx(given)


def test_knowing_the_risk_helps_and_a_coin_flip_gets_its_fair_share():
    c = make()
    coin = c.share("coin")
    assert c.share("truth") > coin + 0.1 > c.share("backward") + 0.2
    assert coin == pytest.approx(c.size[c.flagged].sum() / c.size.sum(), abs=0.03)


def test_only_the_last_company_in_a_band_is_split():
    c = make()
    p = c.part("truth")
    split = (p > 0) & (p < 1)
    assert np.bincount(c.cells, split).max() <= 1


def test_a_worked_example():
    # One band. The current score flags the 4-truck company, so everyone else gets 4 trucks.
    c = Contest([4, 2, 3, 5], [1, 2, 6, 0], [True, False, False, False], [0, 0, 0, 0])
    c.order("m", [0.1, 0.9, 0.8, 0.2])
    # 2 trucks from the first company and 2 of the 3 trucks at the next one
    assert c.part("m") == pytest.approx([0, 1, 2 / 3, 0])
    assert c.share("m") == pytest.approx((2 + 4) / 9)
    assert c.share("current") == pytest.approx(1 / 9)


def test_a_missing_score_stops_the_run():
    c = Contest([1, 1], [0, 1], [True, False], [0, 0])
    with pytest.raises(ValueError):
        c.order("m", [1, float("nan")])


def test_draws_are_paired_and_repeatable():
    c = make(n=1000)
    a, b = c.draws(["current", "truth"], 50), c.draws(["current", "truth"], 50)
    assert (a == b).all()
    low, high = interval(a[:, 1] - a[:, 0])
    assert low < c.share("truth") - c.share("current") < high


def test_the_fast_resampling_gives_the_same_answer_as_the_plain_one():
    rng = np.random.default_rng(12)
    n = 4000
    size = np.ceil(rng.lognormal(1.5, 1.5, n))
    c = Contest(size, rng.poisson(size * 0.05), rng.random(n) < 0.1, band(size) * 10 + rng.integers(0, 6, n))
    c.order("a", rng.random(n))
    c.order("b", size * rng.random(n))
    fast = c.draws(["current", "a", "b"], 40, seed=5)
    for i, row in enumerate(fast):
        w = np.bincount(np.random.default_rng([5, i]).integers(0, n, n), minlength=n).astype(float)
        assert row == pytest.approx([c.share(name, w) for name in ("current", "a", "b")], abs=1e-9)


def test_chance_is_what_random_lists_get_on_average():
    rng = np.random.default_rng(21)
    n = 3000
    size = np.ceil(rng.lognormal(1, 1, n))
    c = Contest(size, rng.poisson(size * 0.1), rng.random(n) < 0.2, band(size))
    for i in range(60):
        c.order(str(i), rng.random(n))
    assert np.mean([c.share(str(i)) for i in range(60)]) == pytest.approx(c.by_chance(), abs=0.01)


def test_small_cells_need_the_picks_held():
    """Four companies to a cell: remade picks sit below the lead, held picks surround it."""
    rng = np.random.default_rng(3)
    n = 12_000
    size = np.ceil(rng.lognormal(1.5, 1.3, n))
    risk = rng.lognormal(0, 0.8, n) * 0.03
    poor = risk * rng.lognormal(0, 1.5, n)
    c = Contest(size, rng.poisson(size * risk), poor > np.quantile(poor, 0.8), rng.integers(0, n // 4, n))
    c.order("good", risk * rng.lognormal(0, 0.4, n))
    lead = c.share("good") - c.share("current")
    remade, held = (np.diff(f(["current", "good"], 200), axis=1).mean() for f in (c.draws, c.draws_with_picks_held))
    assert abs(held - lead) < 0.002
    assert remade < lead - 0.005
