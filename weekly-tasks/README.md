# Weekly tasks — why these five

These are five tasks I produced during the unit (Weeks 3–7), copied here unaltered apart from removing
build junk (`__pycache__`, `.vscode`). Together they trace the path from *an interaction becoming a
record* to *a record becoming a rule* — which is the path the final prototype follows through an age gate.

| Week | Folder | What I did | Why it matters to the final project |
|---|---|---|---|
| 3 | `week-3` | Built a click recorder that writes each interaction as JSON/CSV (`record-clicks.js`), parsed it in Python (`analyse-log.py`) and wrote up what the log could and could not show (`observations.md`) | This is the mechanism an age gate hides: an event becomes a row with a timestamp. Doing it by hand showed me that the record is created *before* the interface tells you anything about it. |
| 4 | `week-4` | Indexed the 25 hops of the three age-gate chains in an archive workbook (`age-gate-hops.xlsx`), built an in-memory SQLite database and ran five queries (`build_archive.py`, `queries.sql`) | Archives classify before they describe. The age-gate dataset has the same property: the only fields it keeps are decision, method and timestamp — the person's own account is never a field. |
| 5 | `week-5` | Data walk: located seven facilities, pulled Street View panoramas along a route, and compared capture dates in Python (`01`–`04` scripts, `facilities.csv`, `route-points.csv`, contact sheets) | Infrastructure has an address. The evaluator in the prototype is not a cloud — it is a building with a retention policy. |
| 6 | `week-6` | Built one Flask news-search app in four stages: search → sorting → relevance score → date and text filters (`app.py`, `news_client.py`) | Ranking is a rule with coefficients. An age estimate is the same operation applied to a face instead of a headline. |
| 7 | `week-7` | Read three websites in Action / Collection / Server stages; Python writes the record (`make_journey.py`, `result/journey.json`) and the page renders nine views | The two-view structure of my prototype comes directly from this exercise: default view, then a reworked view that reveals what the first one left invisible. |

## Why not Week 1, 2, 8 or 9

Week 1–2 were set-up exercises (publish a page, install Anaconda) and Week 8–9 were prototype tutorials
built on the unit's example repositories. They did not produce a dataset or an argument of my own, so
they would not show how the final project was arrived at.

## Where the originals live

Unchanged originals remain at `Term-1/Critical-Coding-Practices/week3task` … `week7task` in this repository.
These copies exist so the submitted folder is self-contained.
