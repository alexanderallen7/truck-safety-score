"""Which companies to visit with a fixed amount of inspector time.

Each company is visited or not. The plan reaches the most expected crashes it can while keeping inside the total
hours, inside what each state can do, and giving every fleet-size group a minimum share of the visits. It's a
mixed-integer program solved with HiGHS.
"""
import csv

import numpy as np
from scipy import sparse
from scipy.optimize import Bounds, LinearConstraint, milp

from tss.stage import INPUTS

GROUPS = ["1 to 4", "5 to 19", "20 to 99", "100 to 999", "1,000 or more"]
GROUP_ENDS = [4, 19, 99, 999]

# Median labor hours for an onsite comprehensive investigation in the 2008-09 field test: 16.88 (UMTRI evaluation,
# table 57). That is the published number. How it changes with fleet size isn't published, so these are assumptions.
MEDIAN_HOURS = 16.88
HOURS = {
    "grows with fleet size": [12, 17, 24, 40, 80],
    "the same for everyone": [MEDIAN_HOURS] * 5,
    "grows twice as fast": [12, 22, 40, 80, 200],
}


def group(trucks):
    return np.searchsorted(GROUP_ENDS, np.asarray(trucks), side="left")


def visits_by_state():
    with open(INPUTS / "investigations_by_state.csv", encoding="utf-8") as f:
        return {r["state"]: int(r["investigations"]) for r in csv.DictReader(f)}


class Problem:
    """expected: crashes expected at each company. room: how far over last year's visits a state can go."""

    def __init__(self, expected, trucks, state, hours="grows with fleet size", total=1.0, room=0.25, floor=0.1):
        self.expected = np.asarray(expected, float)
        self.group = group(trucks)
        done = visits_by_state()
        self.states = sorted(done)
        at = {s: i for i, s in enumerate(self.states)}
        self.state = np.array([at.get(s, -1) for s in state])
        self.hours = np.asarray(HOURS[hours], float)[self.group]
        last_year = np.array([done[s] for s in self.states], float) * MEDIAN_HOURS
        self.total_hours = total * last_year.sum()
        self.state_hours = None if room is None else total * (1 + room) * last_year
        self.floor = floor
        self.n = len(self.expected)

    def candidates(self):
        """Companies that could be in the best plan. In one state and size group every visit takes the same time, so
        only the top of each list matters, down to the most visits there could ever be room for."""
        keep = np.zeros(self.n, bool)
        order = np.lexsort((-self.expected, self.group, self.state))
        order = order[self.state[order] >= 0]
        key = self.state[order] * 10 + self.group[order]
        starts = np.flatnonzero(np.r_[True, key[1:] != key[:-1]])
        for a, b in zip(starts, np.r_[starts[1:], len(order)]):
            i = order[a]
            room = self.total_hours if self.state_hours is None else min(self.total_hours, self.state_hours[self.state[i]])
            keep[order[a:min(b, a + int(room // self.hours[i]) + 1)]] = True
        return np.flatnonzero(keep)

    def constraints(self, c):
        m = len(c)
        rows = [LinearConstraint(self.hours[c][None, :], -np.inf, self.total_hours)]
        if self.state_hours is not None:
            a = sparse.csr_array((self.hours[c], (self.state[c], np.arange(m))), shape=(len(self.states), m))
            rows.append(LinearConstraint(a, -np.inf, self.state_hours))
        if self.floor:
            # visits in the group minus floor x all visits is at least zero
            a = sparse.csr_array((np.ones(m), (self.group[c], np.arange(m))), shape=(5, m)).toarray() - self.floor
            rows.append(LinearConstraint(a, 0, np.inf))
        return rows

    def solve(self, gap=1e-4, seconds=60):
        c = self.candidates()
        r = milp(-self.expected[c], constraints=self.constraints(c), integrality=np.ones(len(c)), bounds=Bounds(0, 1),
                 options={"mip_rel_gap": gap, "time_limit": seconds})
        if r.x is None:
            raise RuntimeError(f"no plan found: {r.message}")
        picked = np.zeros(self.n, bool)
        picked[c[r.x > 0.5]] = True
        self.bound = -r.mip_dual_bound
        return picked

    def down_the_list(self, score):
        """What an office would do with a ranked list: take the next company that still fits, group floors first."""
        picked = np.zeros(self.n, bool)
        left = self.total_hours
        state_left = None if self.state_hours is None else self.state_hours.copy()
        order = np.argsort(-np.asarray(score, float), kind="stable")
        order = order[self.state[order] >= 0]

        def take(i):
            nonlocal left
            h = self.hours[i]
            if picked[i] or h > left or (state_left is not None and h > state_left[self.state[i]]):
                return False
            picked[i] = True
            left -= h
            if state_left is not None:
                state_left[self.state[i]] -= h
            return True

        if self.floor:
            # Give each group its share of a target number of visits first. The target is found by trying smaller
            # ones until the finished list meets every floor.
            target = int(self.total_hours / self.hours.mean())
            while target > 0:
                picked[:] = False
                left = self.total_hours
                state_left = None if self.state_hours is None else self.state_hours.copy()
                need = np.full(5, int(np.ceil(self.floor * target)))
                for i in order:
                    if need[self.group[i]] > 0 and take(i):
                        need[self.group[i]] -= 1
                for i in order:
                    if left < self.hours.min() or picked.sum() >= target:
                        break
                    take(i)
                if self.meets_limits(picked):
                    return picked
                target = int(target * 0.97)
        for i in order:
            if left < self.hours.min():
                break
            take(i)
        return picked

    def meets_limits(self, picked):
        ok = self.hours[picked].sum() <= self.total_hours + 1e-6
        if self.state_hours is not None:
            ok &= bool((np.bincount(self.state[picked], self.hours[picked], len(self.states)) <= self.state_hours + 1e-6).all())
        if self.floor and picked.any():
            ok &= bool((np.bincount(self.group[picked], minlength=5) >= self.floor * picked.sum() - 1e-9).all())
        return bool(ok)

    def reached(self, picked):
        return float(self.expected[picked].sum())
