# Week 4 — from a set of hops to a queryable table

**Stack 1: Data and Archives.** The workshop loaded an archive workbook and turned it into SQL tables. I did the same operations on a dataset I had already documented myself: the 25 hops of the three age-gate chains I followed earlier this term.

## What is in the archive

`age-gate-hops.xlsx` has two sheets.

**`hops` — 25 rows, one per hop**

| Column | Meaning |
|---|---|
| `method` | `selfie`, `document` or `card` |
| `view` | `deployed` or `reworked` |
| `hop` | position in the chain, starting at 1 |
| `from_party` / `to_party` | who sends to whom |
| `sent` | what is named as leaving the sender |
| `returned` | what comes back |
| `kept_by` | who keeps a record after the hop |
| `retention` | how long the record is said to be kept |
| `source` | the document the row is based on |

**`summary` — 6 rows, one per method and view**, with the number of hops, distinct parties and parties that keep a record.

## What the code does

```sh
python build_archive.py
```

`build_archive.py` does three things in order:

1. builds the two sheets from a list of rows in the file and writes `age-gate-hops.xlsx`;
2. loads both sheets into an in-memory SQLite database;
3. runs five queries and prints their output.

Nothing is downloaded and no key is needed. The queries are also kept as plain SQL in `queries.sql` if you want to run them in another client.

## The five queries

1. **Hops per method.** The card chain has five hops, the other two have four. The extra hop is the bank's code challenge, which is the one step a visitor cannot skip and cannot see coming.
2. **Who keeps a record.** In the deployed arrangements the service keeps a record at six hops; the estimation provider, the checking company, the payment processor and the issuing bank keep one each.
3. **What leaves the visitor's device.** Card details on hop 1, a document and a selfie on hop 2, frames of a face on hop 2. The first hop of the selfie chain is just an ordinary page request, which is easy to forget because it looks like nothing.
4. **Keepers per arrangement.** Deployed: 10 keeping hops out of 13. Reworked: 9 out of 12. The credential does not remove record-keeping; it moves it.
5. **Retention that names a limit.** Only two rows state a bound — the checking company's 30 days and the token's validity window. Everything else says "no stated period", which is a fact about the documents, not about the practice.

## What the structure makes easy, and what it hides

- **Countable, not weighted.** A query can count hops and keepers. It cannot say whether keeping a card number for the life of an account is worse than keeping a face for 30 days. The table has no severity column, and adding one would mean inventing a scale.
- **`kept_by = 'service'` flattens very different records.** Meta's pass/fail, Steam's stored card and a wallet's token all sit in the same cell. The query answers "who", not "what".
- **The `source` column is load-bearing.** Remove it and the table becomes assertions. That is why it is a column and not a footnote.
- **`reworked` is not a different dataset.** It is the same 12 hops rearranged. Counting both arrangements together would double-count the gate; the `view` column exists so they can be separated.

## What I changed after running the queries

My first version of the `summary` sheet counted rows, not parties. Query 2 showed that "who keeps a record" is the interesting question, so I added `keepers` and made the second sheet count distinct parties instead of rows.
