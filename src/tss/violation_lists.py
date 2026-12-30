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


# The approved version's list is from June 2022, so codes added since then have no group in it. They get the group of
# the code that starts the most like theirs, except for these, where that lands on something unrelated.
BY_HAND = {
    "392.2-LCDLR": ("driver_fitness", "Restriction or No Endorsement"),
    "392.2-LCDLRN": ("driver_fitness", "Restriction or No Endorsement"),
    "392.2-NCDLR": ("driver_fitness", "Restriction or No Endorsement"),
    "392.2-SLLML": ("unsafe_driving", "Failing to Maintain Lane"),
    "393.17B2LSLDMWR": ("vehicle_maintenance_driver", "Lighting - Driver Observed"),
    "393.3-SV": ("vehicle_maintenance_driver", "Driver Visibility Obstructed"),
    "396.3A1E-PNCNB": ("vehicle_maintenance", "Brakes"),
    "396.7-CDMMNU": ("vehicle_maintenance_driver", "Coupling Device"),
    "396.7-CDPHNU": ("vehicle_maintenance_driver", "Coupling Device"),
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
                   "Y" if disqualifies else "N", " ".join(str(what).split()), "agency's list"]


def newer_rows(now, approved):
    """Codes the score uses today that are newer than the approved version's list."""
    def alike(a, b):
        return next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
    have = {row[1] for row in approved}
    for _, key, code, _, _, _, what in now:
        if key in have:
            continue
        if code in BY_HAND:
            category, group = BY_HAND[code]
            like = next(r for r in approved if (r[0], r[3]) == (category, group))
            yield [category, key, code, group, like[4], what, "placed by hand"]
        else:
            like = max(approved, key=lambda r: alike(r[1], key))
            yield [like[0], key, code, like[3], like[4], what, f"closest code, {like[2]}"]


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
                ["category", "plain_code", "code", "weight", "violation_group", "counts_from", "description"],
                list(current_rows()))
    approved = list(approved_rows())
    write("approved_violation_groups.csv",
          ["category", "plain_code", "code", "violation_group", "disqualifying", "description", "source"],
          approved + list(newer_rows(now, approved)))


if __name__ == "__main__":
    main()
