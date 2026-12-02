"""Step 2 — read facilities.csv, ask for a panorama at each address, keep a log.

Run:
    python 02_fetch_panoramas.py

The key is read at run time and never written to a file. Two calls per address:
  1. metadata  -> is there a panorama, when was it captured, which panorama id
  2. image     -> the image for that id, saved as street-view/pano-NN.jpg

Output: street-view/pano-NN.jpg plus panorama-log.csv
"""

import csv
import getpass
from pathlib import Path

import requests

HERE = Path(__file__).parent
FACILITIES = HERE / "facilities.csv"
LOG = HERE / "panorama-log.csv"
IMAGES = HERE / "street-view"
IMAGES.mkdir(exist_ok=True)

META_URL = "https://maps.googleapis.com/maps/api/streetview/metadata"
IMAGE_URL = "https://maps.googleapis.com/maps/api/streetview"

# heading 90 looks east; 0 is north, 180 south, 270 west.
HEADING = 90
SIZE = "640x640"
FOV = 90


def ask_metadata(lat, lon, key):
    response = requests.get(
        META_URL,
        params={"location": f"{lat},{lon}", "key": key},
        timeout=30,
    )
    response.raise_for_status()
    return response.json()


def ask_image(pano_id, key):
    response = requests.get(
        IMAGE_URL,
        params={
            "pano": pano_id,
            "size": SIZE,
            "heading": HEADING,
            "pitch": 0,
            "fov": FOV,
            "return_error_code": "true",
            "key": key,
        },
        timeout=30,
    )
    response.raise_for_status()
    if not response.headers.get("Content-Type", "").startswith("image/"):
        raise RuntimeError("the image request did not return an image")
    return response.content


def main():
    key = getpass.getpass("Google Maps API key: ")

    with FACILITIES.open(newline="", encoding="utf-8") as file:
        facilities = list(csv.DictReader(file))

    log_rows = []
    for index, facility in enumerate(facilities, start=1):
        lat, lon = float(facility["lat"]), float(facility["lon"])
        meta = ask_metadata(lat, lon, key)

        status = meta.get("status", "UNKNOWN")
        if status != "OK":
            print(f"{index:02d}  {facility['name']}  no panorama ({status})")
            continue

        image = ask_image(meta["pano_id"], key)
        filename = IMAGES / f"pano-{index:02d}.jpg"
        filename.write_bytes(image)

        log_rows.append({
            "index": index,
            "name": facility["name"],
            "capture_date": meta.get("date", "not recorded"),
            "pano_id": meta.get("pano_id", ""),
            "requested_lat": lat,
            "requested_lon": lon,
            "panorama_lat": meta.get("location", {}).get("lat", ""),
            "panorama_lon": meta.get("location", {}).get("lng", ""),
            "file": filename.name,
        })
        print(f"{index:02d}  {facility['name']}  {meta.get('date', 'not recorded')}  saved")

    with LOG.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "index", "name", "capture_date", "pano_id",
            "requested_lat", "requested_lon", "panorama_lat", "panorama_lon", "file",
        ])
        writer.writeheader()
        writer.writerows(log_rows)

    print(f"{len(log_rows)} panoramas saved, log written to {LOG.name}")


if __name__ == "__main__":
    main()
