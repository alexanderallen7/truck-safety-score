"""Which reported mileage counts, and what a few impossible numbers do to the crash rate per mile."""
import numpy as np
import pandas as pd
import pytest

from tss import checks, fair_test


def test_mileage_counts_only_between_the_two_limits():
    f = pd.DataFrame({"trucks": [2.0] * 6, "miles": [1_998, 2_000, 90_000, 400_000, 400_002, np.nan]})
    assert checks.mileage_group(f).index.tolist() == [1, 2, 3]


def test_one_impossible_number_moves_the_rate_only_when_there_are_no_limits(monkeypatch):
    # Forty companies on each list. One on the government's list says its truck went five million miles.
    keep = pd.DataFrame({"trucks": [1.0] * 80, "later": [1.0] * 80, "miles": [50_000.0] * 79 + [5_000_000.0]})

    class Lists:
        def part(self, m):
            return np.array([0.0] * 40 + [1.0] * 40) if m == "current" else np.array([1.0] * 40 + [0.0] * 40)

    monkeypatch.setattr(fair_test, "contest", lambda g, methods: (Lists(), keep))
    r = checks.lists_per_mile(keep)
    free = r["no_limits"]
    assert (r["companies"], free["companies"], r["over_a_million"]["companies"]) == (79, 80, 1)
    assert r["methods"]["current"]["per_mile"] == r["methods"]["trees"]["per_mile"] == pytest.approx(1 / 50_000)
    assert free["methods"]["trees"]["per_mile"] == pytest.approx(1 / 50_000)
    assert free["methods"]["current"]["per_mile"] == pytest.approx(40 / (39 * 50_000 + 5_000_000))
    assert r["over_a_million"]["part_of_miles"] == pytest.approx(5_000_000 / (79 * 50_000 + 5_000_000))
