"""Which companies to visit with a fixed amount of inspector time.

Each company is visited or not. The plan reaches the most expected crashes it can while keeping inside the total
hours, inside what each state can do, and giving every fleet-size group a minimum share of the hours. It's a
mixed-integer program solved with HiGHS.
"""
import csv

import numpy as np
from scipy import sparse
from scipy.optimize import Bounds, LinearConstraint, milp

from tss.stage import INPUTS

GROUPS = ["1 to 4", "5 to 19", "20 to 99", "100 to 999", "1,000 or more"]
GROUP_ENDS = [4, 19, 99, 999]

# Median labor hours in the 2008-09 field test (UMTRI evaluation, tables 55 to 57). Investigations of any other kind,
# under 2% of them, get the focused time. How hours change with fleet size isn't published, so HOURS is an assumption.
MEDIAN_HOURS = 16.88        # a full visit on site, which is what the planner plans
BY_KIND = {"full_on_site": MEDIAN_HOURS, "focused_on_site": 11.75, "off_site": 8.50, "other": 11.75}
HOURS = {
    "grows with fleet size": [12, 17, 24, 40, 80],
    "the same for everyone": [MEDIAN_HOURS] * 5,
    "grows twice as fast": [12, 22, 40, 80, 200],
}


def group(trucks):
    return np.searchsorted(GROUP_ENDS, np.asarray(trucks), side="left")


def last_year():
    """Investigations by state and kind in fiscal 2026."""
    with open(INPUTS / "investigations_by_state.csv", encoding="utf-8") as f:
        return {r["state"]: {k: int(v) for k, v in r.items() if k != "state"} for r in csv.DictReader(f)}


def hours_by_state():
    """Inspector hours each state spent last year, from how many investigations of each kind it did."""
    return {s: sum(r[k] * h for k, h in BY_KIND.items()) for s, r in last_year().items()}


class Problem:
    """expected: crashes expected at each company. room: how far over last year's hours a state can go. floor: the share
    of the hours every fleet-size group gets, or half of its companies if that takes less."""

    def __init__(self, expected, trucks, state, hours="grows with fleet size", total=1.0, room=0.25, floor=0.1):
        self.expected = np.asarray(expected, float)
        self.group = group(trucks)
        done = hours_by_state()
        self.states = sorted(done)
        at = {s: i for i, s in enumerate(self.states)}
        self.state = np.array([at.get(s, -1) for s in state])
        self.hours = np.asarray(HOURS[hours], float)[self.group]
        spent = np.array([done[s] for s in self.states], float)
        self.total_hours = total * spent.sum()
        self.state_hours = None if room is None else total * (1 + room) * spent
        self.floor = floor
        self.n = len(self.expected)

    def least(self):
        """Hours each fleet-size group has to get."""
        here = self.state >= 0
        return np.minimum(self.floor * self.total_hours, np.bincount(self.group[here], self.hours[here], 5) / 2)

    def lists(self):
        """Companies that compete with each other one for one: the same visit time and, if states have limits, the same state."""
        return self.group if self.state_hours is None else self.state * 10 + self.group

    def candidates(self):
        """Companies that could be in the best plan, list by list from most expected crashes to fewest. Every visit on a
        list takes the same time, so only the top matters, down to the most visits there could ever be room for."""
        key = self.lists()
        order = np.lexsort((-self.expected, key))
        order = order[self.state[order] >= 0]
        first = np.searchsorted(key[order], key[order])
        room = np.full(self.n, self.total_hours)
        if self.state_hours is not None:
            room = np.minimum(room, self.state_hours[self.state])
        return order[np.arange(len(order)) - first <= room[order] // self.hours[order]]

    def constraints(self, c):
        at = np.arange(len(c))
        rows = [LinearConstraint(sparse.csr_array(self.hours[c][None, :]), -np.inf, self.total_hours)]
        if self.state_hours is not None:
            a = sparse.csr_array((self.hours[c], (self.state[c], at)), shape=(len(self.states), len(c)))
            rows.append(LinearConstraint(a, -np.inf, self.state_hours))
        if self.floor:
            a = sparse.csr_array((self.hours[c], (self.group[c], at)), shape=(5, len(c)))
            rows.append(LinearConstraint(a, self.least(), np.inf))
        return rows

    def highs(self, c, low, high, whole, **options):
        return milp(-self.expected[c], constraints=self.constraints(c), integrality=np.full(len(c), int(whole)),
                    bounds=Bounds(low, high), options=options)

    def solve(self, gap=1e-4, seconds=120, near=6, nodes=20_000):
        """Two solves with HiGHS. With companies allowed to count in part it's quick, and nothing can do better than that
        answer. It also shows where each list stops, so the whole-company version only has to decide the companies near
        those stops. self.bound is the first answer, which holds for every company, near a stop or not. The search stops
        at a number of steps, so the same inputs give the same plan on a slow day; the seconds are only a backstop."""
        c = self.candidates()
        relaxed = self.highs(c, 0, 1, False)
        if relaxed.x is None:
            raise RuntimeError(f"no plan found: {relaxed.message}")
        self.bound = -relaxed.fun
        key = self.lists()[c]
        first = np.searchsorted(key, key)
        rank = np.arange(len(c)) - first
        which = np.unique(key, return_inverse=True)[1]
        stop = np.bincount(which, relaxed.x)[which]
        while True:
            low, high = (rank < stop - near).astype(float), (rank < stop + near).astype(float)
            r = self.highs(c, low, high, True, mip_rel_gap=gap, node_limit=nodes, time_limit=seconds)
            self.work = {"nodes": r.mip_node_count, "finished": r.status == 0}
            if r.x is not None:
                break
            if high.all() and not low.any():
                raise RuntimeError(f"no plan found: {r.message}")
            near *= 4
        picked = np.zeros(self.n, bool)
        picked[c[r.x > 0.5]] = True
        return picked

    def down_the_list(self, score):
        """What an office would do with a ranked list: take the next company that still fits, group floors first."""
        picked = np.zeros(self.n, bool)
        left = self.total_hours
        state_left = None if self.state_hours is None else self.state_hours.copy()
        need = self.least()
        order = np.argsort(-np.asarray(score, float), kind="stable")
        order = order[self.state[order] >= 0]
        # The groups with the longest visits get their floor first, while states still have room for them.
        for g in (4, 3, 2, 1, 0, None):
            for i in order if g is None else order[self.group[order] == g]:
                h = self.hours[i]
                if left < self.hours.min() or (g is not None and need[g] <= 0):
                    break
                if picked[i] or h > left or (state_left is not None and h > state_left[self.state[i]]):
                    continue
                picked[i] = True
                left -= h
                if g is not None:
                    need[g] -= h
                if state_left is not None:
                    state_left[self.state[i]] -= h
        return picked

    def meets_limits(self, picked):
        hours = self.hours[picked]
        ok = hours.sum() <= self.total_hours + 1e-6
        if self.state_hours is not None:
            ok &= bool((np.bincount(self.state[picked], hours, len(self.states)) <= self.state_hours + 1e-6).all())
        if self.floor:
            ok &= bool((np.bincount(self.group[picked], hours, 5) >= self.least() - 1e-6).all())
        return bool(ok)

    def reached(self, picked):
        return float(self.expected[picked].sum())
