"""Step 1 — find data centres in a fixed bounding box, through the Overpass API.

The box covers two areas I walk through often: the cluster around the Docklands
and the Slough trading estates. Change BBOX to move the query.

Run:
    python 01_fetch_facilities.py

Writes facilities.csv next to this file. No key is needed.
"""

import csv
from pathlib import Path

import requests

HERE = Path(__file__).parent
OUT = HERE / "facilities.csv"

# south, west, north, east
BBOX = (51.44, -0.72, 51.56, -0.02)

OVERPASS = "https://overpass-api.de/api/interpreter"

QUERY = f"""
[out:json][timeout:90];
(
  node["telecom"="data_center"]({BBOX[0]},{BBOX[1]},{BBOX[2]},{BBOX[3]});
  way["telecom"="data_center"]({BBOX[0]},{BBOX[1]},{BBOX[2]},{BBOX[3]});
  node["building"="data_center"]({BBOX[0]},{BBOX[1]},{BBOX[2]},{BBOX[3]});
  way["building"="data_center"]({BBOX[0]},{BBOX[1]},{BBOX[2]},{BBOX[3]});
);
out center;
"""


def get_elements():
    response = requests.post(
        OVERPASS,
        data={"data": QUERY},
        headers={"User-Agent": "week5-data-walk/1.0"},
        timeout=120,
    )
    response.raise_for_status()
    payload = response.json()
    if payload.get("remark"):
        raise RuntimeError(payload["remark"])
    return payload.get("elements", [])


def to_rows(elements):
    rows = []
    for element in elements:
        tags = element.get("tags", {})
        point = element if element["type"] == "node" else element.get("center", {})
        lat, lon = point.get("lat"), point.get("lon")
        if lat is None or lon is None:
            continue
        rows.append({
            "name": tags.get("name", "Unnamed"),
            "lat": lat,
            "lon": lon,
            "osm_type": element["type"],
            "osm_id": element["id"],
        })
    return rows


def main():
    elements = get_elements()
    rows = to_rows(elements)
    if not rows:
        raise SystemExit("nothing returned — widen BBOX")

    # Two records can describe the same site (a node and a building). Keep both
    # but sort by name so duplicates sit next to each other and are easy to spot.
    rows.sort(key=lambda row: (row["name"].lower(), row["osm_type"]))

    with OUT.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["name", "lat", "lon", "osm_type", "osm_id"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"{len(rows)} records written to {OUT.name}")
    for row in rows[:5]:
        print(f"  {row['name']}  {row['lat']:.5f}, {row['lon']:.5f}")


if __name__ == "__main__":
    main()
