"""The methods that compete with the government's score.

Each one learns from a snapshot of companies and the crashes that followed it, then gives every company in another
snapshot an expected number of crashes per truck. Nothing about a company's state, country or owner goes in.
"""
import numpy as np
import pandas as pd
import statsmodels.api as sm

from tss.stage import CARGO

FOLDS = 5


def folds(company, k=FOLDS):
    """A company always lands in the same fold, on any date."""
    x = np.asarray(company, dtype=np.uint64)
    x = (x ^ (x >> np.uint64(15))) * np.uint64(0x9E3779B97F4A7C15)
    return ((x >> np.uint64(40)) % np.uint64(k)).astype(int)


# ------------------------------------------------------------------ simple rule

def simple_rule(crashes, trucks, average, k):
    """Past crashes per truck, pulled toward the average. k is how many average trucks to add."""
    return (crashes + k * average) / (trucks + k)


class SimpleRule:
    def __init__(self, k=20, crashes="crashes_2"):
        self.k, self.crashes = k, crashes

    def fit(self, x, y):
        self.average = x[self.crashes].sum() / x.trucks.sum()
        return self

    def predict(self, x):
        average = x[self.crashes].sum() / x.trucks.sum()
        return simple_rule(x[self.crashes], x.trucks, average, self.k).to_numpy()


# ------------------------------------------------------------------ what the models see

def table(f):
    """Rates and shares built from the counts in sql/features.sql."""
    n, trucks = f.inspections.clip(lower=1), f.trucks
    vehicles = (f.tractors + f.coaches + f.straight + f.other).clip(lower=1)
    x = pd.DataFrame(index=f.index)
    x["trucks"] = trucks
    x["drivers_per_truck"] = (f.drivers / trucks).clip(upper=20)
    x["cdl_share"] = (f.cdl_drivers / f.drivers.clip(lower=1)).clip(upper=1)
    x["far_share"] = f.drivers_far / (f.drivers_far + f.drivers_near).clip(lower=1)
    x["tractor_share"] = f.tractors / vehicles
    x["straight_share"] = f.straight / vehicles
    x["bus_share"] = (f.coaches + f.other) / vehicles
    x["trailers_per_truck"] = (f.trailers / trucks).clip(upper=20)
    x["age"] = f.age.clip(lower=0)
    x["for_hire"] = f.classdef.str.contains("AUTHORIZED FOR HIRE").astype(int)
    x["private"] = f.classdef.str.contains("PRIVATE PROPERTY").astype(int)
    x["hazmat_registered"] = f.hazmat_registered.astype(int)
    for c in CARGO:
        x[f"crgo_{c}"] = f[f"crgo_{c}"].astype(int)

    x["inspections"] = f.inspections
    x["inspections_per_truck"] = f.inspections / trucks
    x["vehicle_inspections_per_truck"] = f.vehicle_inspections / trucks
    x["traffic_stops_per_truck"] = f.traffic_stops / trucks
    x["traffic_stop_share"] = f.traffic_stops / n
    x["station_share"] = f.at_station / n
    x["night_share"] = f.at_night / n
    x["level_1_share"] = f.level_1 / n
    x["level_3_share"] = f.level_3 / n
    x["placarded_share"] = f.placarded_inspections / n
    x["states_seen"] = f.states_seen
    x["clean_share"] = f.clean_inspections / n
    x["driver_oos_rate"] = f.driver_oos_inspections / f.driver_inspections.clip(lower=1)
    x["vehicle_oos_rate"] = f.vehicle_oos_inspections / f.vehicle_inspections.clip(lower=1)
    x["driver_violations_per_inspection"] = f.driver_violations / n
    x["vehicle_violations_per_inspection"] = f.vehicle_violations / f.vehicle_inspections.clip(lower=1)
    for c in ("unsafe_driving", "hours_of_service", "vehicle_maintenance", "driver_fitness",
              "controlled_substances", "hazardous_materials"):
        x[f"points_{c}"] = f[f"points_{c}"] / n
    x["unsafe_driving_per_truck"] = f.with_unsafe_driving / trucks
    x["hours_of_service_per_truck"] = f.with_hours_of_service / trucks

    x["crashes_1"] = f.crashes_1
    x["crashes_1_per_truck"] = f.crashes_1 / trucks
    x["crashes_2"] = f.crashes_1 + f.crashes_2
    x["crashes_2_per_truck"] = x.crashes_2 / trucks
    x["crashes_hurt_per_truck"] = f.crashes_hurt / trucks

    # Tried one at a time. docs/tried.md says which stayed.
    x["crashes_5"] = x.crashes_2 + f.crashes_3 + f.crashes_4_5
    x["crashes_5_per_truck"] = x.crashes_5 / trucks
    x["crashes_older_per_truck"] = (f.crashes_3 + f.crashes_4_5) / trucks
    x["crashes_recent"] = f.crashes_recent
    x["crashes_recent_per_truck"] = f.crashes_recent / trucks
    x["trucks_seen"] = f.trucks_seen
    x["trucks_seen_per_truck"] = f.trucks_seen / trucks
    x["inspections_recent_per_truck"] = f.inspections_recent / trucks
    x["inspections_90_share"] = f.inspections_90 / n
    x["after_crash_per_truck"] = f.after_crash / trucks
    x["miles_per_truck"] = (f.miles / trucks).where(f.miles > 0)
    return x


TRIED_LATER = ["crashes_5", "crashes_5_per_truck", "crashes_older_per_truck", "crashes_recent", "crashes_recent_per_truck",
               "trucks_seen", "trucks_seen_per_truck", "inspections_recent_per_truck", "inspections_90_share",
               "after_crash_per_truck", "miles_per_truck"]


def base_columns(x):
    return [c for c in x.columns if c not in TRIED_LATER]


# ------------------------------------------------------------------ GLM

def cut(values, edges, labels):
    return pd.Categorical.from_codes(np.searchsorted(edges, np.asarray(values, float), side="right"), labels)


def factors(x, average, k, crashes="crashes_2", years=1):
    """Rating factors in bands, the way an insurer files them. The first level listed in BASE is the 1.00."""
    past = simple_rule(x[crashes], x.trucks, average, k) / average
    f = pd.DataFrame(index=x.index)
    f["Past crashes, against the average"] = cut(past, [0.6, 0.8, 0.95, 1.1, 1.4, 1.8, 2.5, 4],
        ["under 0.6", "0.6 to 0.8", "0.8 to 0.95", "0.95 to 1.1", "1.1 to 1.4", "1.4 to 1.8", "1.8 to 2.5", "2.5 to 4", "4 or more"])
    f["Inspections per truck"] = cut(x.inspections_per_truck, [0.1, 0.25, 0.5, 1, 2, 4],
        ["under 0.1", "0.1 to 0.25", "0.25 to 0.5", "0.5 to 1", "1 to 2", "2 to 4", "4 or more"])
    f["Trucks"] = cut(x.trucks, [1.5, 4.5, 19.5, 99.5, 999.5],
        ["1", "2 to 4", "5 to 19", "20 to 99", "100 to 999", "1,000 or more"])
    f["Share that are tractors"] = cut(x.tractor_share, [0.01, 0.5, 0.9],
        ["none", "up to half", "half to 90%", "90% or more"])
    f["Drivers per truck"] = cut(x.drivers_per_truck, [0.8, 1.05, 1.5],
        ["under 0.8", "0.8 to 1.05", "1.05 to 1.5", "1.5 or more"])
    f["Years since registering"] = cut(x.age, [2, 5, 10, 20],
        ["under 2", "2 to 5", "5 to 10", "10 to 20", "20 or more"])
    f["Unsafe driving violations per truck"] = cut(x.unsafe_driving_per_truck, [1e-9, 0.1, 0.3, 0.8],
        ["none", "up to 0.1", "0.1 to 0.3", "0.3 to 0.8", "0.8 or more"])
    f["Driver put out of service"] = cut(x.driver_oos_rate, [1e-9, 0.05, 0.12, 0.3],
        ["never", "up to 5%", "5 to 12%", "12 to 30%", "30% or more"])
    f["Vehicle put out of service"] = cut(x.vehicle_oos_rate, [1e-9, 0.15, 0.3, 0.5],
        ["never", "up to 15%", "15 to 30%", "30 to 50%", "50% or more"])
    f["Inspections from a traffic stop"] = cut(x.traffic_stop_share, [1e-9, 0.15, 0.4],
        ["none", "up to 15%", "15 to 40%", "40% or more"])
    f["Type of work"] = np.select([x.bus_share >= 0.5, x.for_hire == 1], ["buses", "freight for hire"], "own freight and other")
    f["Type of work"] = pd.Categorical(f["Type of work"], ["freight for hire", "own freight and other", "buses"])
    f["Refrigerated freight"] = pd.Categorical(np.where(x.crgo_coldfood | x.crgo_meat, "yes", "no"), ["no", "yes"])
    f["Containers"] = pd.Categorical(np.where(x.crgo_intermodal, "yes", "no"), ["no", "yes"])
    f["Cars and trucks towed or hauled"] = pd.Categorical(np.where(x.crgo_motoveh | x.crgo_drivetow, "yes", "no"), ["no", "yes"])
    return f


BASE = {
    "Past crashes, against the average": "0.8 to 0.95", "Inspections per truck": "0.5 to 1", "Trucks": "5 to 19",
    "Share that are tractors": "90% or more", "Drivers per truck": "0.8 to 1.05", "Years since registering": "5 to 10",
    "Unsafe driving violations per truck": "none", "Driver put out of service": "never",
    "Vehicle put out of service": "never", "Inspections from a traffic stop": "none", "Type of work": "freight for hire",
    "Refrigerated freight": "no", "Containers": "no", "Cars and trucks towed or hauled": "no",
}


class GLM:
    """Poisson, or negative binomial when spread is given, with log trucks as the offset."""

    def __init__(self, k=20, spread=None, crashes="crashes_2", drop=()):
        self.k, self.spread, self.crashes, self.drop = k, spread, crashes, tuple(drop)

    def design(self, x):
        f = factors(x, self.average, self.k, self.crashes).drop(columns=list(self.drop))
        d = {"const": np.ones(len(x))}
        for name in f:
            codes = f[name]
            for level in codes.cat.categories:
                if level != BASE[name]:
                    d[f"{name}|{level}"] = (codes == level).to_numpy(float)
        return pd.DataFrame(d, index=x.index)

    def fit(self, x, y):
        self.average = x[self.crashes].sum() / x.trucks.sum()
        d = self.design(x)
        self.empty = [c for c in d if d[c].sum() == 0]
        d = d.drop(columns=self.empty)
        family = sm.families.NegativeBinomial(alpha=self.spread) if self.spread else sm.families.Poisson()
        self.result = sm.GLM(np.asarray(y, float), d, family=family, offset=np.log(x.trucks)).fit()
        return self

    def predict(self, x):
        """Expected crashes per truck."""
        d = self.design(x)
        return np.exp(d[self.result.params.index].to_numpy() @ self.result.params.to_numpy())


# ------------------------------------------------------------------ boosted trees

LGB = dict(objective="poisson", learning_rate=0.07, num_leaves=31, min_data_in_leaf=300, feature_fraction=0.7,
           bagging_fraction=0.7, bagging_freq=1, lambda_l2=0.0, verbosity=-1, num_threads=4, seed=7,
           deterministic=True, force_row_wise=True)


class Trees:
    """LightGBM with a Poisson objective. The log of trucks goes in as the starting score, so it learns a rate."""

    def __init__(self, columns, rounds=200, **settings):
        self.columns, self.rounds, self.settings = list(columns), rounds, {**LGB, **settings}

    def fit(self, x, y):
        import lightgbm as lgb
        self.start = np.log(np.sum(y) / x.trucks.sum())
        data = lgb.Dataset(x[self.columns], np.asarray(y, float), init_score=np.log(x.trucks) + self.start,
                           free_raw_data=True)
        self.model = lgb.train(self.settings, data, self.rounds)
        return self

    def predict(self, x):
        """Expected crashes per truck."""
        return np.exp(self.model.predict(x[self.columns], raw_score=True, num_threads=4) + self.start)
