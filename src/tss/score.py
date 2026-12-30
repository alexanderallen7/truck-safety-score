"""Run the scoring rules in sql/ on whatever five tables are in the database."""
from pathlib import Path

SQL = Path(__file__).resolve().parents[2] / "sql"

CATEGORIES = ["unsafe_driving", "crash", "hours_of_service", "vehicle_maintenance",
              "controlled_substances", "driver_fitness", "hazardous_materials"]
NEW_CATEGORIES = ["unsafe_driving", "crash", "hours_of_service", "vehicle_maintenance",
                  "vehicle_maintenance_driver", "driver_fitness", "hazardous_materials"]


def run_file(db, path):
    db.execute((SQL / path).read_text(encoding="utf-8"))


def current(db):
    """Score everyone with the version in use. Leaves a table called flags."""
    for name in ["setup", *CATEGORIES, "percentiles", "flags"]:
        run_file(db, f"score/{name}.sql")


def approved(db):
    """Score everyone with the approved version. Needs current() first. Leaves new_flags."""
    for name in ["setup", *NEW_CATEGORIES, "percentiles", "flags"]:
        run_file(db, f"new_score/{name}.sql")
