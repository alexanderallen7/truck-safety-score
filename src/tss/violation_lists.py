"""Turn the agency's two violation spreadsheets into the lookup tables in inputs/.

Run once, when the agency publishes a new version:  python -m tss.violation_lists
"""
import csv
import re
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "data" / "docs"
INPUTS = ROOT / "inputs"

# https://csa.fmcsa.dot.gov/Documents/SMS_AppendixA_ViolationsList.xlsx, version 3.21
CURRENT = {
    "Unsafe Driving": "unsafe_driving",
    "Hours-of-Service Compliance": "hours_of_service",
    "Vehicle Maintenance": "vehicle_maintenance",
    "Controlled Sub-Alcohol": "controlled_substances",
    "Hazardous Materials Compliance": "hazardous_materials",
    "Driver Fitness": "driver_fitness",
}
# https://csa.fmcsa.dot.gov/Documents/Prioritization-Preview-Violation-Groups-062822.xlsx, version 1.4
APPROVED = {
    "Unsafe Driving": "unsafe_driving",
    "HOS Compliance": "hours_of_service",
    "Vehicle Maintenance (VM)": "vehicle_maintenance",
    "VM Driver Observed": "vehicle_maintenance_driver",
    "HM Compliance": "hazardous_materials",
    "Driver Fitness": "driver_fitness",
}


def plain(code):
    """393.9A-LIL and 3939ALIL are the same violation, so keep only letters and digits."""
    return re.sub(r"[^A-Z0-9]", "", str(code).upper())


def version_dates(book):
    """The monthly run each version of the list took effect in."""
    out = {}
    for version, day, *_ in book["Version History"].iter_rows(values_only=True, min_row=4):
        found = re.fullmatch(r"(\d\d)/(\d\d)/(\d{4})", str(day or "").strip())
        if found:
            out[str(version)] = f"{found[3]}-{found[1]}-{found[2]}"
    return out


def current_rows():
    book = openpyxl.load_workbook(DOCS / "SMS_AppendixA_ViolationsList.xlsx")
    dates = version_dates(book)
    for sheet, category in CURRENT.items():
        for code, what, group, weight, _, comment, *_ in book[sheet].iter_rows(values_only=True, min_row=4):
            if not code or not str(weight).strip().isdigit():
                continue
            added = re.search(r"Added in (3\.[\d.]*\d)", str(comment or ""))
            yield [category, plain(code), str(code).strip(), int(weight), " ".join(str(group).split()),
                   dates.get(added[1], "") if added else "", " ".join(str(what).split())]


def approved_rows():
    book = openpyxl.load_workbook(DOCS / "Prioritization-Preview-Violation-Groups-062822.xlsx")
    for sheet, category in APPROVED.items():
        rows = book[sheet].iter_rows(values_only=True, min_row=3)
        for group, code, what, *rest in rows:
            if not code:
                continue
            disqualifies = category == "unsafe_driving" and str(rest[0]).strip().upper() == "Y"
            yield [category, plain(code), str(code).strip(), " ".join(str(group).split()),
                   "Y" if disqualifies else "N", " ".join(str(what).split())]


def write(name, header, rows):
    seen, kept = {}, []
    for row in rows:
        key = (row[0], row[1])
        if key in seen:
            if row[3] != seen[key][3]:
                print("two entries for", key, seen[key][2:4], row[2:4])
            continue
        seen[key] = row
        kept.append(row)
    with open(INPUTS / name, "w", newline="\n", encoding="utf-8") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(header)
        out.writerows(sorted(kept))
    print(name, len(kept), "violations")
    return kept


def main():
    INPUTS.mkdir(exist_ok=True)
    now = write("violation_weights.csv",
                ["category", "plain_code", "code", "weight", "violation_group", "counts_from", "description"], current_rows())
    new = write("approved_violation_groups.csv",
                ["category", "plain_code", "code", "violation_group", "disqualifying", "description"], approved_rows())
    a, b = {r[1] for r in now}, {r[1] for r in new}
    print(len(a - b), "codes in the score in use have no group in the approved version;", len(b - a), "the other way")
    print(sorted(a - b)[:60])
    print("groups", len({(r[0], r[3]) for r in new}))


if __name__ == "__main__":
    main()
