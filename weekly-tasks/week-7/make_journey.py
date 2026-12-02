"""Week 7 — build the journey record for three websites.

Each website is read in three stages:
    0 Action    what I did on the page
    1 Collection what the page asked for or left behind
    2 Server    who the page talks to, and who owns them

Run:  python make_journey.py
Writes: result/journey.json
"""

import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULT = ROOT / "result" / "journey.json"
VISITED = date(2026, 11, 24).isoformat()

# Counts are from one visit each, logged by hand. Nothing here is scraped.
SITES = [
    {
        "domain": "a pub chain's booking page",
        "url_label": "bookings, chain site",
        "action": {
            "text": "I tried to book a table for four on a Friday evening. The booking form asked for a date, a time, "
                    "a party size and an age confirmation before it showed any availability.",
            "steps": 4,
            "fields": ["date", "time", "party size", "age confirmation"],
            "note": "The age check sat inside the booking form, not on a separate page.",
        },
        "collection": {
            "text": "Before the form was usable, a cookie banner offered two choices: accept all, or open a settings "
                    "panel. The panel listed five purposes; four were switched on by default.",
            "cookies": 5,
            "default_on": 4,
            "purposes": [
                ("Strictly necessary", 1, True),
                ("Analytics", 1, True),
                ("Advertising", 1, True),
                ("Personalisation", 1, True),
                ("Social plugins", 1, False),
            ],
            "note": "The only purpose switched off by default was the one that loads other companies' scripts.",
        },
        "server": {
            "text": "Three companies received requests from the page. The booking engine belongs to a reservations "
                    "vendor; the tag manager belongs to an advertising platform; the fonts come from a third party.",
            "parties": 3,
            "rows": [
                ("reservations vendor", "booking engine", "chain's booking provider"),
                ("advertising platform", "tag manager and analytics", "group marketing"),
                ("font host", "web fonts", "none stated"),
            ],
            "note": "The age confirmation is checked by the booking engine, so the vendor, not the pub, holds the answer.",
        },
    },
    {
        "domain": "a supermarket's checkout",
        "url_label": "online grocery checkout",
        "action": {
            "text": "I added one age-restricted item, a bottle of wine, and went to the checkout. The basket blocked "
                    "payment until a date of birth was entered.",
            "steps": 5,
            "fields": ["delivery postcode", "date of birth", "delivery slot", "payment card", "contact number"],
            "note": "The block appeared in the basket, before the payment step.",
        },
        "collection": {
            "text": "The checkout set eight cookies before payment: four for the basket and session, one for the "
                    "delivery slot, two for measurement, one for a payment fraud check.",
            "cookies": 8,
            "default_on": 0,
            "purposes": [
                ("Basket and session", 4, True),
                ("Delivery slot", 1, True),
                ("Measurement", 2, True),
                ("Fraud check", 1, True),
            ],
            "note": "Basket and session cookies are needed to keep the basket; they are not a consent choice.",
        },
        "server": {
            "text": "Four parties were involved: the supermarket's own checkout, the payment processor, the address "
                    "lookup service and the age-estimation check that ran when the date of birth looked implausible.",
            "parties": 4,
            "rows": [
                ("supermarket", "checkout and account", "the retailer"),
                ("payment processor", "card authorisation", "retailer's contract"),
                ("address lookup", "postcode to address", "retailer's contract"),
                ("age estimation", "photo check on request", "identity vendor"),
            ],
            "note": "The photo check is only offered when the date of birth is rejected; the choice is not explained.",
        },
    },
    {
        "domain": "a regulator's guidance page",
        "url_label": "guidance, public body",
        "action": {
            "text": "I opened the guidance on age assurance and read the section on what counts as proportionate. "
                    "There was no form and no login.",
            "steps": 3,
            "fields": [],
            "note": "A static page: the only interaction is scrolling and following links.",
        },
        "collection": {
            "text": "The page set two cookies, both for measurement, and loaded no advertising scripts. The banner "
                    "offered reject as prominently as accept.",
            "cookies": 2,
            "default_on": 2,
            "purposes": [
                ("Measurement", 2, True),
            ],
            "note": "Two cookies, one purpose, no default-on advertising — the opposite of the booking page.",
        },
        "server": {
            "text": "One analytics provider and the public body's own content server answered the requests. "
                    "No third-party advertising domain appeared.",
            "parties": 2,
            "rows": [
                ("public body", "content", "the regulator"),
                ("analytics provider", "measurement", "public sector contract"),
            ],
            "note": "Guidance about age checks is published on a page that itself collects very little.",
        },
    },
]


def build_report(site, index):
    stages = []
    for step, name in enumerate(("Action", "Collection", "Server")):
        key = name.lower()
        evidence = dict(site[key])
        evidence.pop("text")
        stages.append({
            "step": step,
            "name": name,
            "text": site[key]["text"],
            "evidence": evidence,
        })

    totals = {
        "action_steps": site["action"]["steps"],
        "fields": len(site["action"]["fields"]),
        "cookies": site["collection"]["cookies"],
        "default_on": site["collection"]["default_on"],
        "parties": site["server"]["parties"],
    }

    return {
        "site": index,
        "domain": site["domain"],
        "url_label": site["url_label"],
        "visited": VISITED,
        "totals": totals,
        "stages": stages,
    }


def main():
    reports = [build_report(site, index) for index, site in enumerate(SITES)]
    RESULT.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(reports, indent=2, ensure_ascii=False)
    RESULT.write_text(payload, encoding="utf-8")

    # The same record as a plain script, so the page also opens by double-clicking,
    # where fetch() is blocked by the browser's file:// rules.
    fallback = RESULT.with_suffix(".js")
    fallback.write_text("window.JOURNEY = " + payload + ";\n", encoding="utf-8")

    for report in reports:
        print(f"{report['domain']}: {report['totals']}")
    print("written:", RESULT, "and", fallback.name)


if __name__ == "__main__":
    main()
