"""Step 4 — the other walk: ask for three positions on one street and keep their dates.

Run:
    python 04_fetch_route.py

The three positions are given as addresses, not coordinates, because that is how I
walked them: I did not write the latitude and longitude down. The metadata call
accepts an address, so the capture date still comes back, and the panorama's own
position is stored next to the address that was asked for.
"""

import csv
import getpass
from pathlib import Path

import requests

HERE = Path(__file__).parent
OUT = HERE / "street-view-route"
LOG = HERE / "route-log.csv"

ADDRESSES = [
    "45-65 Peckham Road, London",
    "Peckham Road at Southampton Way, London",
    "Peckham Road near Hanover Square, London",
]

METADATA = "https://maps.googleapis.com/maps/api/streetview/metadata"
IMAGE = "https://maps.googleapis.com/maps/api/streetview"


def main():
    key = getpass.getpass("Google Maps API key: ").strip()
    if not key:
        raise SystemExit("no key given")

    OUT.mkdir(exist_ok=True)
    rows = []

    for index, address in enumerate(ADDRESSES, start=1):
        response = requests.get(
            METADATA,
            params={"location": address, "key": key, "return_error_code": "true"},
            timeout=30,
        )
        if response.status_code != 200:
            print(f"{index}: request failed ({response.status_code})")
            continue

        meta = response.json()
        status = meta.get("status", "UNKNOWN")
        if status != "OK":
            print(f"{index}: {status} for {address}")
            rows.append({"index": index, "address": address, "status": status})
            continue

        pano = meta["pano_id"]
        capture = meta.get("date", "unknown")
        location = meta.get("location", {})

        image = requests.get(
            IMAGE,
            params={
                "pano": pano,
                "size": "640x400",
                "heading": 90,
                "pitch": 0,
                "fov": 90,
                "key": key,
                "return_error_code": "true",
            },
            timeout=30,
        )
        name = f"route-{index:02d}.jpg"
        if image.status_code == 200:
            (OUT / name).write_bytes(image.content)
        else:
            print(f"{index}: image failed ({image.status_code})")

        rows.append({
            "index": index,
            "address": address,
            "status": status,
            "capture_date": capture,
            "pano_id": pano,
            "pano_lat": location.get("lat", ""),
            "pano_lon": location.get("lng", ""),
            "copyright": meta.get("copyright", ""),
            "file": name if image.status_code == 200 else "",
        })
        print(f"{index}: {capture} — {address}")

    if rows:
        with LOG.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=sorted(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
        print(f"written: {LOG.name} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
