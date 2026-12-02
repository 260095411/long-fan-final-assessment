# Field notes — two walks

## Walk 1: one street, six positions, three dates

The sheet `contact-sheets/route-points-1-to-3.png` shows points 1–3 in route order. The titles carry the capture date that came back with the metadata: **2025‑04, 2024‑07, 2019‑03**.

- Point 1 is the newest: a main road, a bus, a Subway sign, a small kiosk. The shopfront is in use.
- Point 2 is nine months older. It is not the same kind of view: a car park behind a low wall with a canopy of bicycle racks.
- Point 3 is five years older than point 1. It is a fenced yard in front of a low shed with air-conditioning units on the wall.

Walking the same street in the interface, the images join without a seam. In the record, they are 2019, 2024 and 2025, next to each other. **The continuity is a property of the navigation, not of the captures.**

What this does not show: whether the road changed, or only the camera position changed. A date on a panorama says when that panorama was taken; it does not say the street was different on that day.

## Walk 2: seven addresses, twenty-three panoramas, no dates

`facilities.csv` holds seven addresses: four in the Docklands cluster, one in Slough, one near Brick Lane, one further west. `02_fetch_panoramas.py` would ask for one panorama per address; the folder already holds 23 files, returned earlier in one session.

The files kept their order (`pano-01` … `pano-23`) and lost their dates. `panorama-log.csv` lists all 23 with an empty `capture_date`. `03_make_contact_sheet.py` therefore labels every one of them **"date not recorded"**.

I kept the empty column instead of filling it in, because filling it would be inventing the one field the sheet is supposed to test.

## What the exteriors show

- A fenced yard with a low shed and wall-mounted air-conditioning: the building reads as industrial, not as infrastructure. There is no sign.
- A car park with a bicycle-rack canopy: the neighbours are cars and bikes, not servers.
- Blank walls and roller shutters: the façade gives nothing about what happens inside.

Two observations follow, and one does not:

1. **Observed:** these are ordinary industrial buildings with addresses, fences and neighbours.
2. **Observed:** the panoramas cannot show power, water, noise, or how much of the site is in use.
3. **Not established:** that any one of these addresses is a working data centre. The address came from a map tag, and a tag is a claim made by a contributor, not a record of operation.

## The comparison I would make next

The two walks fail in opposite ways. The route has dates and no continuity of place; the facilities have place and no dates. A useful next step is to request the facility panoramas again with the log switched on, then sort the sheet by date instead of by address. Only then can the two walks be read together: what is near what, and when each view was taken.
