"""Build a small archive from the age-gate chains in my final project, then query it.

The rows are documented hops: what one party sent to the next, what came back, who kept a
record and for how long. Sources are named per row so a query result can be traced back.

Running this file does three things:
  1. writes age-gate-hops.xlsx with two sheets
  2. loads both sheets into an in-memory SQLite database
  3. prints the five queries in run_queries.py
"""

import sqlite3
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
XLSX = HERE / "age-gate-hops.xlsx"

# method / view / hop / from / to / sent / returned / kept_by / retention / source
ROWS = [
    ("selfie", "deployed", 1, "visitor", "service", "request: IP address, user agent, URL", "the page", "service", "server logs, no stated period", "HTTP headers"),
    ("selfie", "deployed", 2, "service", "estimation provider", "a short sequence of selfie frames, plus the threshold", "an estimated age or a threshold result", "estimation provider", "image deleted after the estimate", "Yoti, age estimation"),
    ("selfie", "deployed", 3, "estimation provider", "service", "age estimate or threshold result", "pass or fail", "service", "account record, no stated period", "platform age-gate documentation"),
    ("selfie", "deployed", 4, "service", "visitor", "one screen", "pass or fail", "none", "not applicable", "platform age-gate documentation"),

    ("selfie", "reworked", 1, "visitor", "service", "request", "the page", "service", "server logs, no stated period", "HTTP headers"),
    ("selfie", "reworked", 2, "visitor", "wallet app", "a selfie, once, when the credential is issued", "a reusable age token", "wallet app", "held by the user, not the service", "Yoti, reusable digital ID"),
    ("selfie", "reworked", 3, "wallet app", "service", "a token: the result plus when and how it was checked", "valid or invalid", "service", "token validity window", "Yoti, age tokens"),
    ("selfie", "reworked", 4, "service", "visitor", "entry or refusal", "one screen", "none", "not applicable", "Yoti, age tokens"),

    ("document", "deployed", 1, "visitor", "service", "request", "the page", "service", "server logs, no stated period", "HTTP headers"),
    ("document", "deployed", 2, "service", "checking company", "a photo of the document and a selfie", "pass or fail, sometimes a date of birth", "checking company", "up to 30 days", "Meta, age verification announcement"),
    ("document", "deployed", 3, "checking company", "service", "pass or fail", "pass or fail", "service", "account record, no stated period", "platform age-gate documentation"),
    ("document", "deployed", 4, "service", "visitor", "one screen", "pass or fail", "none", "not applicable", "platform age-gate documentation"),

    ("document", "reworked", 1, "visitor", "service", "request", "the page", "service", "server logs, no stated period", "HTTP headers"),
    ("document", "reworked", 2, "visitor", "wallet app", "a document and a selfie, once, at issuance", "a reusable credential", "wallet app", "held by the user", "Yoti, reusable digital ID"),
    ("document", "reworked", 3, "wallet app", "service", "a credential: over 18, scope, expiry", "valid or invalid", "service", "the result only", "Yoti, age tokens"),
    ("document", "reworked", 4, "service", "visitor", "entry or refusal", "one screen", "none", "not applicable", "Yoti, age tokens"),

    ("card", "deployed", 1, "visitor", "service", "card number, expiry, billing address", "a form, then a wait", "service", "card on file, if the check passes", "Steam, age verification FAQ"),
    ("card", "deployed", 2, "service", "payment processor", "card details and a one-pound authorisation", "an authorisation request", "payment processor", "authorisation record", "Steam, age verification FAQ"),
    ("card", "deployed", 3, "payment processor", "issuing bank", "an authorisation request", "a code challenge or an approval", "issuing bank", "bank record, no stated period", "Steam, age verification FAQ"),
    ("card", "deployed", 4, "issuing bank", "service", "approval or refusal", "a stored card", "service", "card kept while the account is open", "Steam, age verification FAQ"),
    ("card", "deployed", 5, "service", "visitor", "one screen", "pass or fail, never a date of birth", "none", "not applicable", "Steam, age verification FAQ"),

    ("card", "reworked", 1, "visitor", "service", "request", "the page", "service", "server logs, no stated period", "HTTP headers"),
    ("card", "reworked", 2, "visitor", "wallet app", "a card, once, when the credential is issued", "a reusable credential", "wallet app", "held by the user", "Yoti, reusable digital ID"),
    ("card", "reworked", 3, "wallet app", "service", "a credential: over 18, scope, expiry", "valid or invalid", "service", "the result only", "Yoti, age tokens"),
    ("card", "reworked", 4, "service", "visitor", "entry or refusal", "one screen", "none", "not applicable", "Yoti, age tokens"),
]

COLUMNS = ["method", "view", "hop", "from_party", "to_party", "sent", "returned", "kept_by", "retention", "source"]


def build_frames():
    hops = pd.DataFrame(ROWS, columns=COLUMNS)

    # A second sheet: one row per method and view, with counts derived from the hops.
    summary = (hops.groupby(["method", "view"])
                   .agg(hops=("hop", "max"),
                        parties=("to_party", lambda values: len(set(values))),
                        keepers=("kept_by", lambda values: len({v for v in values if v != "none"}))
                   )
                   .reset_index())
    return hops, summary


def write_workbook(hops, summary):
    with pd.ExcelWriter(XLSX, engine="openpyxl") as writer:
        hops.to_excel(writer, sheet_name="hops", index=False)
        summary.to_excel(writer, sheet_name="summary", index=False)


def load_database(hops, summary):
    conn = sqlite3.connect(":memory:")
    hops.to_sql("hops", conn, index=False, if_exists="replace")
    summary.to_sql("summary", conn, index=False, if_exists="replace")
    return conn


def main():
    hops, summary = build_frames()
    write_workbook(hops, summary)

    conn = load_database(hops, summary)
    print("tables:", [row[0] for row in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")])
    print("hops:", conn.execute("SELECT COUNT(*) FROM hops").fetchone()[0])
    print()

    # Query 1: how many hops per method, in the deployed arrangement?
    print("1. hops per method (deployed)")
    for row in conn.execute("""
        SELECT method, MAX(hop) AS hops
        FROM hops
        WHERE view = 'deployed'
        GROUP BY method
        ORDER BY hops DESC
    """):
        print("  ", row)

    # Query 2: which parties keep a record, and how often does a chain name one?
    print("\n2. parties that keep a record (deployed)")
    for row in conn.execute("""
        SELECT kept_by, COUNT(*) AS times
        FROM hops
        WHERE view = 'deployed' AND kept_by <> 'none'
        GROUP BY kept_by
        ORDER BY times DESC
    """):
        print("  ", row)

    # Query 3: what leaves the visitor's device, by method?
    print("\n3. data named in the first hop out of the visitor's device")
    for row in conn.execute("""
        SELECT method, sent
        FROM hops
        WHERE from_party = 'visitor' AND hop <= 2 AND view = 'deployed'
        ORDER BY method, hop
    """):
        print("  ", row)

    # Query 4: how the two arrangements change the number of keepers.
    print("\n4. keepers per arrangement")
    for row in conn.execute("""
        SELECT view, SUM(CASE WHEN kept_by <> 'none' THEN 1 ELSE 0 END) AS keeping_hops,
               COUNT(*) AS total_hops
        FROM hops
        GROUP BY view
    """):
        print("  ", row)

    # Query 5: rows whose retention is stated in days or explicitly bounded.
    print("\n5. retention that names a limit")
    for row in conn.execute("""
        SELECT method, view, kept_by, retention
        FROM hops
        WHERE retention LIKE '%day%' OR retention LIKE '%window%'
        ORDER BY method, view, hop
    """):
        print("  ", row)

    conn.close()
    print(f"\nwritten: {XLSX.name}")


if __name__ == "__main__":
    main()
