"""The fair contest: every method picks the same number of trucks in each fleet-size band.

The number is whatever the current score flags in that band. A method ranks the companies in a band and goes down
its list until it has that many trucks. The last company on a list counts in part, so the totals are equal.
"""
from concurrent.futures import ThreadPoolExecutor

import numpy as np

BAND_ENDS = [1, 2, 3, 5, 8, 12, 20, 35, 60, 100, 200, 500, 1000, 2500]
BIG_ENTRY = 60_000      # entries reporting more trucks than this are left out of the main result
DRAWS = 1000
SEED = 20261229
THREADS = 4


def band(trucks):
    return np.searchsorted(BAND_ENDS, trucks, side="left")


class Contest:
    """One group of companies on one date.

    size      what is being shared out: trucks, or miles for the second measure
    flagged   True where the current score flags the company
    crashes   crash records after the forecast date
    cells     the band, or band and state together, inside which totals are kept equal
    """

    def __init__(self, size, crashes, flagged, cells, seed=SEED):
        self.size = np.asarray(size, float)
        self.crashes = np.asarray(crashes, float)
        self.flagged = np.asarray(flagged, bool)
        self.cells = np.unique(np.asarray(cells), return_inverse=True)[1]
        self.n = len(self.size)
        self.k = self.cells.max() + 1 if self.n else 0
        self.shuffle = np.random.default_rng(seed).random(self.n)    # breaks ties without favoring anyone
        self.orders = {}

    def order(self, name, score):
        """Companies in the order this method would visit them, band by band."""
        score = np.asarray(score, float)
        if np.isnan(score).any():
            raise ValueError(f"{name} has no score for {np.isnan(score).sum()} companies")
        o = np.lexsort((self.shuffle, -score, self.cells))
        self.orders[name] = (o, np.searchsorted(self.cells[o], np.arange(self.k)))

    def part(self, name, weight=None):
        """How much of each company is picked, from 0 to 1. weight is how many times a resample drew it."""
        w = np.ones(self.n) if weight is None else weight
        if name == "current":
            return self.flagged.astype(float)
        budget = np.bincount(self.cells, self.size * w * self.flagged, self.k)
        o, starts = self.orders[name]
        size = self.size[o] * w[o]
        before = np.cumsum(size) - size
        before -= before[starts][self.cells[o]]
        with np.errstate(divide="ignore", invalid="ignore"):
            p = np.where(size > 0, (budget[self.cells[o]] - before) / size, 0)
        out = np.empty(self.n)
        out[o] = np.clip(p, 0, 1)
        return out

    def share(self, name, weight=None):
        w = np.ones(self.n) if weight is None else weight
        return float((self.part(name, w) * w * self.crashes).sum() / (w * self.crashes).sum())

    def by_chance(self):
        """The share a list drawn at random would have, with the same budget in every cell."""
        budget = np.bincount(self.cells, self.size * self.flagged, self.k)
        rate = np.bincount(self.cells, self.crashes, self.k) / np.maximum(np.bincount(self.cells, self.size, self.k), 1e-12)
        return float((budget * rate).sum() / self.crashes.sum())

    def measure(self, name):
        """Everything reported about one method's list."""
        p = self.part(name)
        picked = p > 0
        crashes, size = (p * self.crashes).sum(), (p * self.size).sum()
        return {
            "share": crashes / self.crashes.sum(), "crashes": crashes, "size": size, "rate": crashes / size,
            "companies": p.sum(), "companies_touched": int(picked.sum()),
            "with_a_crash": float((p * (self.crashes > 0)).sum() / p.sum()),
        }

    def draws(self, names, draws=DRAWS, seed=SEED):
        """Shares of later crashes in resamples of whole companies, with the picks made again each time.

        The same answer as share(name, weight), worked out faster: with the companies in list order, running totals
        of size and crashes say where each cell's budget runs out.
        """
        by_cell = np.argsort(self.cells, kind="stable")
        first = np.searchsorted(self.cells[by_cell], np.arange(self.k))
        lists = {}
        for name in names:
            if name != "current":
                o, starts = self.orders[name]
                lists[name] = (o, starts, self.size[o], self.crashes[o])
        flagged_size, flagged_crashes = (self.size * self.flagged)[by_cell], self.crashes * self.flagged

        def one(i):
            w = np.bincount(np.random.default_rng([seed, i]).integers(0, self.n, self.n), minlength=self.n).astype(float)
            everything = w @ self.crashes
            budget = np.add.reduceat(flagged_size * w[by_cell], first)
            row = []
            for name in names:
                if name == "current":
                    row.append((w @ flagged_crashes) / everything)
                    continue
                o, starts, size, crashes = lists[name]
                wo = w[o]
                s, c = size * wo, crashes * wo
                ends_s, ends_c = np.cumsum(s), np.cumsum(c)
                stop = ends_s[starts] - s[starts] + budget
                at = np.minimum(np.searchsorted(ends_s, stop), self.n - 1)         # the company where the budget runs out
                part = np.where(s[at] > 0, (stop - (ends_s[at] - s[at])) / np.where(s[at] > 0, s[at], 1), 0)
                got = ends_c[at] - c[at] + np.clip(part, 0, 1) * c[at] - (ends_c[starts] - c[starts])
                row.append(np.where(budget > 0, got, 0).sum() / everything)
            return row

        with ThreadPoolExecutor(THREADS) as pool:
            return np.array(list(pool.map(one, range(draws))))

    def draws_with_picks_held(self, names, draws=DRAWS, seed=SEED):
        """The same resamples with each method's picks left as they are.

        For cells with only a few companies. Remaking the picks there pulls every list toward the same companies, so
        the resamples sit below the lead they're meant to surround.
        """
        got = np.array([self.part(name) * self.crashes for name in names])
        out = []
        for i in range(draws):
            w = np.bincount(np.random.default_rng([seed, i]).integers(0, self.n, self.n), minlength=self.n)
            out.append(got @ w / (w @ self.crashes))
        return np.array(out)


def interval(values):
    low, high = np.percentile(values, [2.5, 97.5])
    return float(low), float(high)
