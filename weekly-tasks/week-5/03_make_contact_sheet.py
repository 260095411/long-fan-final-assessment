"""Step 3 — put the panoramas on one sheet, with the capture date under each.

Run:
    python 03_make_contact_sheet.py

Reads street-view/*.jpg and, if it exists, panorama-log.csv for the dates.
Images without a date are labelled "date not recorded" rather than left blank:
the missing date is part of what the sheet is meant to show.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import pandas as pd

HERE = Path(__file__).parent
IMAGES = HERE / "street-view"
LOG = HERE / "panorama-log.csv"
OUT = HERE / "contact-sheet.png"

COLUMNS = 6
THUMB = (4.2, 3.4)


def dates_by_file():
    if not LOG.exists():
        return {}
    log = pd.read_csv(LOG)
    if "file" not in log.columns:
        return {}
    dates = {}
    for _, row in log.iterrows():
        value = row.get("capture_date")
        if pd.isna(value) or str(value).strip() == "":
            dates[row["file"]] = "date not recorded"
        else:
            dates[row["file"]] = str(value)
    return dates


def main():
    files = sorted(IMAGES.glob("*.jpg"))
    if not files:
        raise SystemExit("no images in street-view/")

    dates = dates_by_file()
    rows = (len(files) + COLUMNS - 1) // COLUMNS

    fig, axes = plt.subplots(rows, COLUMNS, figsize=(COLUMNS * THUMB[0], rows * THUMB[1]))
    axes = axes.ravel() if rows * COLUMNS > 1 else [axes]

    for ax, path in zip(axes, files):
        ax.imshow(mpimg.imread(path))
        ax.set_axis_off()
        label = dates.get(path.name, "date not recorded")
        ax.set_title(f"{path.stem}  ·  {label}", fontsize=9, loc="left")

    for ax in axes[len(files):]:
        ax.set_axis_off()

    fig.suptitle("Street View panoramas around the addresses in facilities.csv", fontsize=12, x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.97))
    fig.savefig(OUT, dpi=110)
    print(f"written: {OUT.name} ({len(files)} images)")


if __name__ == "__main__":
    main()
