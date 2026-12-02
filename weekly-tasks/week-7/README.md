# Week 7 — three sites, three stages

**Stack 2: Infrastructure, Tools and Code.** Three websites, each read in the same three stages: Action, Collection, Server. Python writes the record, the page reads it, and nine templates hold the evidence.

## Files

| File | What it does |
|---|---|
| `make_journey.py` | The three site records: counts, lists of fields, cookie purposes, parties; writes `result/journey.json` |
| `result/journey.json` | The generated record — do not edit by hand, re-run the script |
| `result/journey.js` | The same record written as a script, so the page also opens by double-clicking |
| `index.html` | Header, two rows of three buttons, one shared panel, nine `<template>` blocks |
| `style.css` | Serif page, panel with a blue rule, meter bars, tables |
| `script.js` | Loads the JSON, swaps the panel, keeps `aria-pressed` and `aria-current` in step |

## Run

```sh
python make_journey.py
python -m http.server 8000
```

Open <http://127.0.0.1:8000/>. Double-clicking also works now, because `make_journey.py` writes
`result/journey.js` next to the JSON and the page falls back to it when `fetch` is blocked on `file://`.

## The three sites

1. **A pub chain's booking page** — booking a table for four. The age confirmation sits inside the booking form.
2. **A supermarket's checkout** — one bottle of wine. Payment is blocked until a date of birth is entered, one step earlier than payment.
3. **A regulator's guidance page** — the section on proportionate age assurance. No form, no login.

The stages ask different questions of each site:

- **Action:** what I had to do to get the page to answer.
- **Collection:** what was asked for or stored, and which of it was on by default.
- **Server:** who answered the requests, and who named them.

## Nine views, three numbers

The comparison that matters is across the three sites, not down one column:

| | Booking page | Checkout | Guidance page |
|---|---|---|---|
| Form fields | 4 | 5 | 0 |
| Cookies | 5 | 8 | 2 |
| On by default | 4 | 0 (session only) | 2 |
| Parties contacted | 3 | 4 | 2 |

The booking page and the guidance page collect similar numbers of cookies and contact similar numbers of parties. The difference is what is **on before you choose**: four of five purposes on the booking page, one of one purpose on the guidance page.

The checkout has the most parties and the most cookies, and its age check can call a photo-estimation vendor — **the only place where a photograph becomes part of the decision.** That is the one item in the table that changes what a refusal is based on.

## Technical notes

- `journey.json` holds `domain`, `url_label`, `visited`, `totals`, and a `stages` array of three objects, each with `name`, `text` and `evidence`. The evidence fields differ by stage, which is why the page does not build the visuals from the JSON; it keeps them in templates.
- The template ids follow the workshop's naming: `site-0-step-0` through `site-2-step-2`.
- Numbers are hand-tallied from one visit per site. Nothing was scraped and no page was logged in, so the counts are a reading, not a measurement. The visited date is stored in the JSON so the reading can be dated.
