#!/usr/bin/env python3
"""Parse Czasy.xlsx into the clean data.json the visualization consumes.

Usage:
    python build_data.py                 # reads ../Czasy.xlsx
    python build_data.py path/to/Czasy.xlsx

Spreadsheet layout (sheet "Arkusz1"):
    Lp | A start | A finish | A Lap | N Start | N Finish | N Lap | Car switch | notes

    - "A Lap" / "N Lap" are Art's / Niko's lap times, stored as time-of-day.
    - A time of 00:00.000 means the lap was NOT recorded (only one car had a
      camera) and is skipped.
    - Cars: by default Art drives the MX-5 and Niko the Focus RS. On laps where
      "Car switch" == "yes" they swap (Niko -> MX-5, Art -> Focus RS).
"""
import json
import sys
from pathlib import Path

import openpyxl


def to_seconds(t):
    """time-of-day -> seconds, treating 00:00.000 as 'missing' (None)."""
    if t is None:
        return None
    s = t.hour * 3600 + t.minute * 60 + t.second + t.microsecond / 1e6
    return None if s == 0 else round(s, 3)


def build(xlsx_path: Path):
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    ws = wb["Arkusz1"]
    records = []
    for row in list(ws.iter_rows(values_only=True))[1:]:  # skip header
        lp = row[0]
        if lp is None:
            continue
        switched = bool(row[7]) and str(row[7]).strip().lower() == "yes"
        art_car = "Focus RS" if switched else "MX-5"
        niko_car = "MX-5" if switched else "Focus RS"

        art = to_seconds(row[3])
        niko = to_seconds(row[6])
        if art is not None:
            records.append({"lap": lp, "driver": "Art", "car": art_car, "time": art})
        if niko is not None:
            records.append({"lap": lp, "driver": "Niko", "car": niko_car, "time": niko})
    return records


def main():
    xlsx_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / ".." / "Czasy.xlsx"
    records = build(xlsx_path)
    out = Path(__file__).parent / "data.json"
    out.write_text(json.dumps(records, indent=2), encoding="utf-8")
    print(f"Wrote {len(records)} records to {out}")


if __name__ == "__main__":
    main()
