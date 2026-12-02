# Week 5 — two walks, one contradiction

**Stack 2: Infrastructure, Tools and Code.** The workshop made two moves: request Street View panoramas along a short route and compare their capture dates, then look at data centres as buildings with an address. This folder keeps both, with my own addresses and my own scripts.

## What is here

| File | What it does |
|---|---|
| `facilities.csv` | Seven addresses I picked, with coordinates and the OpenStreetMap type and id |
| `01_fetch_facilities.py` | Overpass query for data-centre tags in one fixed bounding box; rewrites `facilities.csv` |
| `02_fetch_panoramas.py` | Reads `facilities.csv`, asks for metadata then an image per address, writes `street-view/pano-NN.jpg` and `panorama-log.csv` |
| `03_make_contact_sheet.py` | Puts every panorama on one sheet with its capture date, or "date not recorded" |
| `04_fetch_route.py` | The other walk: three addresses on one street, metadata then image, writes `street-view-route/` and `route-log.csv` |
| `street-view/pano-01.jpg` … `pano-23.jpg` | 23 panoramas already returned |
| `panorama-log.csv` | The log for those 23 files. **The dates are empty**: the images survived, the metadata did not |
| `route-points.csv` | The three points on the Peckham Road walk, with their capture dates |
| `contact-sheets/route-points-1-to-3.png` | The first three route points with dates burned into the image |
| `contact-sheets/route-points-4-to-6.png` | The next three |
| `field-notes.md` | What the images show, and what they cannot show |

## How to run it

```sh
python 01_fetch_facilities.py       # no key, rewrites facilities.csv
python 02_fetch_panoramas.py        # asks for a Google key at run time
python 03_make_contact_sheet.py     # builds contact-sheet.png
python 04_fetch_route.py            # the street walk; independent of 01–03
```

`02` and `04` ask for the key at run time through `getpass`, so the key is not stored in the file or in the log. Do not commit a key.

## The contradiction this folder is about

The route points are three positions on one street, looked at in the same session. Their dates are **2025-04, 2024-07 and 2019-03**. Walking the street feels continuous; the images are five years apart at the ends of it. The continuity is produced by the interface, not by the captures.

The facility panoramas were requested in one afternoon, but their dates were not written down. `panorama-log.csv` now has 23 rows and 23 empty date columns. That is the same problem in the other direction: the sheet can show the buildings, and it cannot say when they were photographed. Re-running `02_fetch_panoramas.py` with a key rebuilds the log, which is the only reliable fix — the dates cannot be recovered from the files.

## What the buildings show

Across the seven addresses the exteriors look like ordinary industrial or commercial units: fenced yards, roller shutters, air-conditioning units, a car park, a blank wall. Two things follow from that.

- **Scale is not visible from the street.** A shed with a fence can be a data centre; a car park can sit next to one. Nothing on the outside tells you how much power or water is involved.
- **The costs are local and the service is not.** The building has an address and neighbours; the users of the service do not. Reading the images can establish adjacency, not consumption.

The figures for electricity, water and noise are not in these images. They are in planning and environmental documents, and those are the sources a walk cannot replace.
