# Week 3 — from a click to a row

**Stack 1: Data and Archives.** The workshop asked how an interaction becomes data. This folder does that with my own material rather than a set example: the drawing is one I made in the Week 2 p5.js exercise, and the clicks are recorded on top of it.

## What is here

| File | What it does |
|---|---|
| `index.html` | The drawing, four marked regions, a table of the last eight rows |
| `styles.css` | Layout and the table |
| `record-clicks.js` | Turns a click into `part`, `x`, `y`, `time` and `image_width`, and keeps the rows in this browser |
| `analyse-log.py` | Reads the saved JSON or CSV and prints counts, time range and a spatial summary |
| `example-log.json` | 30 rows exported from the page, kept so the Python script has something to read |
| `observations.md` | What the log shows and what it leaves out |
| `assets/my-week-2-drawing.png` | The drawing, made in p5.js in Week 2 |

## How to run it

1. Open `index.html` in a browser. No server and no install are needed.
2. Click the drawing. Each click adds one row.
3. Press **Save JSON** or **Save CSV**. The file lands in your Downloads folder.
4. Move that file next to `analyse-log.py`, then run:

```sh
python analyse-log.py interaction-log.json
```

Opening the folder with VS Code Live Server also works; all paths are relative.

## Why the record looks like this

- Four fields plus one measurement. `part` is a label I added; `x` and `y` are the click position as a fraction of the image, so the row survives a resize; `time` is ISO 8601 in UTC; `image_width` records how wide the drawing was when I clicked, because the same fraction means different pixels on different screens.
- **No name, no device, no page address.** The row says what was clicked, not who clicked. That keeps this folder free of personal data, and it also means the log cannot answer questions about a person.
- A click outside the four regions is labelled `background` rather than dropped. Dropping it would make the four regions look like the whole image.

## Two choices I made

1. **Regions, not buttons.** The workshop example logs button presses, where the target is unambiguous. A drawing has no buttons, so I had to define the targets myself as percentage boxes. Those boxes are visible in the page as dashed outlines, so the definition is not hidden from the person clicking.
2. **Browser storage first, files second.** Rows sit in local storage until exported. The page therefore works offline, and the record is also easy to lose: clearing the browser deletes it. The export button exists because of that limit.

## What this week changed in how I think about an age gate

An age gate is a page where one bit leaves the screen. Building this log made the first half of that clear: a record is made from a decision about which fields exist. The second half — what happens after the file is saved — is what the gate hides.
