"""Read the click log exported by the page and turn it into a table.

Usage (from this folder):
    python analyse-log.py interaction-log.json
    python analyse-log.py interaction-log.csv

Both formats are accepted because the page can save either one.
"""

import csv
import json
import sys
from collections import Counter
from pathlib import Path


def load_rows(path: Path):
    if path.suffix.lower() == ".json":
        with path.open(encoding="utf-8") as file:
            return json.load(file)
    with path.open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    # CSV stores every value as text; numbers have to be converted back.
    for row in rows:
        row["x"] = float(row["x"])
        row["y"] = float(row["y"])
        row["image_width"] = int(row["image_width"])
    return rows


def summarise(rows):
    print(f"rows: {len(rows)}")
    if not rows:
        return

    print("first click:", rows[0]["time"])
    print("last click: ", rows[-1]["time"])

    by_part = Counter(row["part"] for row in rows)
    print("\nclicks by part")
    for part, count in by_part.most_common():
        share = count / len(rows) * 100
        print(f"  {part:<10} {count:>4}  {share:5.1f}%")

    # How far from the middle of the image were the clicks?
    inside = sum(1 for row in rows if 0.25 <= row["x"] <= 0.75 and 0.25 <= row["y"] <= 0.75)
    print(f"\nclicks inside the central quarter of the image: {inside}")

    # Gaps between consecutive clicks, in seconds.
    times = [row["time"] for row in rows]
    if len(times) > 1:
        print("time field is ISO 8601, so it sorts as text without parsing dates")


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("example-log.json")
    if not target.exists():
        raise SystemExit(f"file not found: {target}")
    summarise(load_rows(target))
