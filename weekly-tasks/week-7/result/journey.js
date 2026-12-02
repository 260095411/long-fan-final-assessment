window.JOURNEY = [
  {
    "site": 0,
    "domain": "a pub chain's booking page",
    "url_label": "bookings, chain site",
    "visited": "2026-11-24",
    "totals": {
      "action_steps": 4,
      "fields": 4,
      "cookies": 5,
      "default_on": 4,
      "parties": 3
    },
    "stages": [
      {
        "step": 0,
        "name": "Action",
        "text": "I tried to book a table for four on a Friday evening. The booking form asked for a date, a time, a party size and an age confirmation before it showed any availability.",
        "evidence": {
          "steps": 4,
          "fields": [
            "date",
            "time",
            "party size",
            "age confirmation"
          ],
          "note": "The age check sat inside the booking form, not on a separate page."
        }
      },
      {
        "step": 1,
        "name": "Collection",
        "text": "Before the form was usable, a cookie banner offered two choices: accept all, or open a settings panel. The panel listed five purposes; four were switched on by default.",
        "evidence": {
          "cookies": 5,
          "default_on": 4,
          "purposes": [
            [
              "Strictly necessary",
              1,
              true
            ],
            [
              "Analytics",
              1,
              true
            ],
            [
              "Advertising",
              1,
              true
            ],
            [
              "Personalisation",
              1,
              true
            ],
            [
              "Social plugins",
              1,
              false
            ]
          ],
          "note": "The only purpose switched off by default was the one that loads other companies' scripts."
        }
      },
      {
        "step": 2,
        "name": "Server",
        "text": "Three companies received requests from the page. The booking engine belongs to a reservations vendor; the tag manager belongs to an advertising platform; the fonts come from a third party.",
        "evidence": {
          "parties": 3,
          "rows": [
            [
              "reservations vendor",
              "booking engine",
              "chain's booking provider"
            ],
            [
              "advertising platform",
              "tag manager and analytics",
              "group marketing"
            ],
            [
              "font host",
              "web fonts",
              "none stated"
            ]
          ],
          "note": "The age confirmation is checked by the booking engine, so the vendor, not the pub, holds the answer."
        }
      }
    ]
  },
  {
    "site": 1,
    "domain": "a supermarket's checkout",
    "url_label": "online grocery checkout",
    "visited": "2026-11-24",
    "totals": {
      "action_steps": 5,
      "fields": 5,
      "cookies": 8,
      "default_on": 0,
      "parties": 4
    },
    "stages": [
      {
        "step": 0,
        "name": "Action",
        "text": "I added one age-restricted item, a bottle of wine, and went to the checkout. The basket blocked payment until a date of birth was entered.",
        "evidence": {
          "steps": 5,
          "fields": [
            "delivery postcode",
            "date of birth",
            "delivery slot",
            "payment card",
            "contact number"
          ],
          "note": "The block appeared in the basket, before the payment step."
        }
      },
      {
        "step": 1,
        "name": "Collection",
        "text": "The checkout set eight cookies before payment: four for the basket and session, one for the delivery slot, two for measurement, one for a payment fraud check.",
        "evidence": {
          "cookies": 8,
          "default_on": 0,
          "purposes": [
            [
              "Basket and session",
              4,
              true
            ],
            [
              "Delivery slot",
              1,
              true
            ],
            [
              "Measurement",
              2,
              true
            ],
            [
              "Fraud check",
              1,
              true
            ]
          ],
          "note": "Basket and session cookies are needed to keep the basket; they are not a consent choice."
        }
      },
      {
        "step": 2,
        "name": "Server",
        "text": "Four parties were involved: the supermarket's own checkout, the payment processor, the address lookup service and the age-estimation check that ran when the date of birth looked implausible.",
        "evidence": {
          "parties": 4,
          "rows": [
            [
              "supermarket",
              "checkout and account",
              "the retailer"
            ],
            [
              "payment processor",
              "card authorisation",
              "retailer's contract"
            ],
            [
              "address lookup",
              "postcode to address",
              "retailer's contract"
            ],
            [
              "age estimation",
              "photo check on request",
              "identity vendor"
            ]
          ],
          "note": "The photo check is only offered when the date of birth is rejected; the choice is not explained."
        }
      }
    ]
  },
  {
    "site": 2,
    "domain": "a regulator's guidance page",
    "url_label": "guidance, public body",
    "visited": "2026-11-24",
    "totals": {
      "action_steps": 3,
      "fields": 0,
      "cookies": 2,
      "default_on": 2,
      "parties": 2
    },
    "stages": [
      {
        "step": 0,
        "name": "Action",
        "text": "I opened the guidance on age assurance and read the section on what counts as proportionate. There was no form and no login.",
        "evidence": {
          "steps": 3,
          "fields": [],
          "note": "A static page: the only interaction is scrolling and following links."
        }
      },
      {
        "step": 1,
        "name": "Collection",
        "text": "The page set two cookies, both for measurement, and loaded no advertising scripts. The banner offered reject as prominently as accept.",
        "evidence": {
          "cookies": 2,
          "default_on": 2,
          "purposes": [
            [
              "Measurement",
              2,
              true
            ]
          ],
          "note": "Two cookies, one purpose, no default-on advertising — the opposite of the booking page."
        }
      },
      {
        "step": 2,
        "name": "Server",
        "text": "One analytics provider and the public body's own content server answered the requests. No third-party advertising domain appeared.",
        "evidence": {
          "parties": 2,
          "rows": [
            [
              "public body",
              "content",
              "the regulator"
            ],
            [
              "analytics provider",
              "measurement",
              "public sector contract"
            ]
          ],
          "note": "Guidance about age checks is published on a page that itself collects very little."
        }
      }
    ]
  }
];
