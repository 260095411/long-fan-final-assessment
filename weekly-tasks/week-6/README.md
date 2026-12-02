# Week 6 — a news desk in four stages

**Stack 2: Infrastructure, Tools and Code.** The workshop opened one API and kept adding one behaviour at a time: search, then sort, then relevance, then filters. This folder is one Flask app that keeps all four stages reachable, so each addition can be compared with the one before it.

## Files

| File | What it does |
|---|---|
| `app.py` | Flask routes: `/` and `/stage-1` … `/stage-4`, plus `/api/news` |
| `news_client.py` | NewsAPI call, scoring, three sorts, date range and six text filters |
| `templates/index.html` | One form; the sort row appears from stage 2, the filter rows from stage 4 |
| `static/app.js` | Builds the query, fetches the JSON, renders the list |
| `static/style.css` | Layout: a newspaper-ish list with a score badge |
| `requirements.txt` | Flask, requests |

## Run

```sh
pip install -r requirements.txt
set NEWS_API_KEY=your_key      # PowerShell: $env:NEWS_API_KEY="your_key"
python app.py
```

Then open <http://127.0.0.1:5000/>. Use the four stage links at the top to compare.

## The four stages

1. **Search.** One `q` box, a result count of 20/50/100. Everything comes back newest first; the API decides that, not the page.
2. **Two sorts.** By date (newest first) or by title (A–Z). The sort is applied to the page that was already fetched, not to the whole archive.
3. **Relevance.** Each article gets a score: a query term in the title counts 5, in the description 3, in the body 1. Score is the default order, so the list stops matching the API's order.
4. **Filters.** A date range and six boxes: topic includes/excludes, place includes/excludes, source includes/excludes. Commas separate terms; within a box any term can match, between boxes all must pass.

## What the stages show

- The page never has the archive; it has **one page of results**, and sorts and filters only rearrange that page. `20 of 20 returned articles shown` is the honest maximum.
- Relevance is a **rule I wrote**, not a property of the article. The weights are in `news_client.py` as a dictionary and can be changed in one line; the ranking changes with them.
- Filters **remove** articles silently. The status line says how many survived, which is the only visible record of the removal.
- The API's own relevance ranking is thrown away at stage 3. Two rankings, one visible.

## Notes

- The key is read from the environment only. Nothing is written to disk, and the free tier allows one page per request.
- If the key is missing, `/api/news` returns 502 with the message "Set NEWS_API_KEY before starting the app." — the page shows it rather than failing silently.
- `date` sorting uses the `publishedAt` string, not a parsed date. It works for the ISO format the API returns; a different format would sort as text.
