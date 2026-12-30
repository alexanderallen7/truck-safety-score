"""Why the rebuilt Unsafe Driving measure differs from the published one.

The score divides by the average of three fleet sizes: today's, six months ago's and 18 months ago's. Only today's is
published. If that's the whole difference, then every published measure must come from some whole number of trucks
added up over those dates. This looks for that number. A company registered in the past 18 months has only two dates. Because a small measure is matched by some whole number
no matter what, the same search is run with the violation points of a different company, to show how often it
works by luck.
"""
import numpy as np

from tss.stage import saved

MOST = 900       # three dates of up to 300 trucks


def use_factor(combination, per_truck):
    with np.errstate(invalid="ignore"):
        big = np.where(per_truck < 80000, 1, np.where(per_truck <= 160000, 1 + (per_truck - 80000) / 133333.0, 1.6))
        small = np.where(per_truck < 20000, 1, np.where(per_truck <= 60000, per_truck / 20000.0, 3))
        out = np.where(combination[:, None], big, small)
        return np.where(np.isnan(per_truck) | (per_truck > 200000), 1, out)


def explained(points, published, miles, combination, dates):
    """Whether some whole number of truck-dates gives exactly the published figure, which is cut off at two decimals."""
    ok = np.zeros(len(points), bool)
    for a in range(0, len(points), 5000):
        s = slice(a, a + 5000)
        average = np.round(np.arange(1, MOST + 1)[None, :] / dates[s, None], 2)        # the agency rounds it to two decimals
        measure = points[s, None] / (average * use_factor(combination[s], miles[s, None] / average))
        ok[s] = (np.abs(np.floor(measure * 100 + 1e-6) / 100 - published[s, None]) < 1e-6).any(axis=1)
    return ok


def check(db, seed=7):
    """After answer_key.run on the agency's input: counts of companies matched, explained, and explained by luck."""
    f = db.execute(f"""
        with found as (
            select inspection_id, least(sum(weight), 30) as points
            from (select inspection_id, code, max(weight) as weight from violations where category = 'unsafe_driving' group by all)
            group by all
        ), totals as (
            select company, sum(points * time_weight) as points
            from dated_inspections join found using (inspection_id) where level in (1, 2, 3, 6) group by all
        )
        select company, theirs, same, points, trucks_now, miles, combination, case when young then 2 else 3 end as dates
        from compared join totals using (company) join companies using (company)
        left join (select try_cast(dot_number as bigint) as company,
                          strptime(add_date, '%d-%b-%y')::date > (select as_of from run) - interval 18 month as young from {saved('sms_companies')}) using (company)
        where category = 'unsafe_driving' and theirs > 0 order by company""").df()
    a = f[~f.same & (f.trucks_now <= MOST / 3)]
    yes = explained(a.points.to_numpy(), a.theirs.to_numpy(), a.miles.to_numpy(), a.combination.to_numpy(), a.dates.to_numpy())
    mixed = np.random.default_rng(seed).permutation(a.points.to_numpy())
    luck = explained(mixed, a.theirs.to_numpy(), a.miles.to_numpy(), a.combination.to_numpy(), a.dates.to_numpy())
    sharp = a.theirs.to_numpy() >= 1
    return {"companies": len(f), "same": int(f.same.sum()), "tested": len(a), "explained": int(yes.sum()), "by_luck": int(luck.sum()),
            "tested_one_or_more": int(sharp.sum()), "explained_one_or_more": int(yes[sharp].sum()), "by_luck_one_or_more": int(luck[sharp].sum())}
