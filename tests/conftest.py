"""Small made-up fleets for testing the scoring rules one at a time."""
from datetime import date

import duckdb
import pytest

AS_OF = date(2026, 11, 27)


class Fleet:
    """Builds the five tables the rules read, a row at a time."""

    def __init__(self):
        self.db = duckdb.connect()
        self.db.execute(f"""
            create table run as select date '{AS_OF}' as as_of;
            create table inspections (inspection_id bigint, company bigint, day date, level int, placarded bool, tank bool);
            create table violations (inspection_id bigint, category varchar, code varchar, weight int, oos bool);
            create table new_violations (inspection_id bigint, category varchar, violation_group varchar, oos bool, disqualifying bool);
            create table crashes (company bigint, day date, hurt bool, spill bool, not_preventable bool);
            create table companies (company bigint, trucks_now double, trucks_6 double, trucks_18 double, combination bool,
                                    miles double, us_based bool, interstate_or_hazmat bool, passenger bool, hazmat_permit bool);
        """)
        self.next_id = 1

    def company(self, company, trucks=10, trucks_6=None, trucks_18=None, combination=True, miles=None,
                us_based=True, interstate=True, passenger=False, permit=False):
        self.db.execute("insert into companies values (?,?,?,?,?,?,?,?,?,?)",
                        [company, trucks, trucks_6, trucks_18, combination, miles, us_based, interstate, passenger, permit])

    def inspect(self, company, day=date(2026, 11, 1), level=1, found=(), placarded=False, tank=False, new=()):
        """found: (category, code, weight, oos). new: (category, group, oos, disqualifying)."""
        i = self.next_id
        self.next_id += 1
        self.db.execute("insert into inspections values (?,?,?,?,?,?)", [i, company, day, level, placarded, tank])
        for row in found:
            self.db.execute("insert into violations values (?,?,?,?,?)", [i, *row])
        for row in new:
            self.db.execute("insert into new_violations values (?,?,?,?,?)", [i, *row])
        return i

    def crash(self, company, day=date(2026, 11, 1), hurt=False, spill=False, not_preventable=False):
        self.db.execute("insert into crashes values (?,?,?,?,?)", [company, day, hurt, spill, not_preventable])

    def score(self):
        from tss import score
        score.current(self.db)
        score.approved(self.db)
        return self

    def get(self, category, company, column="measure", table="flags"):
        row = self.db.execute(f"select {column} from {table} where category = ? and company = ?",
                              [category, company]).fetchone()
        return row[0] if row else None


@pytest.fixture
def fleet():
    return Fleet()
