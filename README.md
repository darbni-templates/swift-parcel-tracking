# Swift Parcel tracking site

The site where customers follow their parcel, and the API shops and our staff use. It has been
live for two years: be careful with what already works.

## Run it

```
python -m venv .venv
.venv/bin/pip install -r requirements.txt      (Windows: .venv\Scripts\pip ...)
flask --app tracking run --debug
```

Open http://127.0.0.1:5000 and track SP100001 to SP100006 (the demo parcels, one in every stage).

## Test it

```
python -m pytest
```

Tests set the clock with the app's NOW setting (see tests/conftest.py): use `clock.now()`, never
`datetime.now()`.

## Where things are

| file | what it does |
|---|---|
| tracking/__init__.py | create_app: settings, the database, the blueprints |
| tracking/pages.py | the customer pages: home, search, /parcel/<number>, FAQ, contact |
| tracking/api.py | the JSON API: GET /api/parcels/<number> (public), new parcels and status changes (staff) |
| tracking/legacy_xml.py | the old XML API: /xml/track and /xml/shop |
| tracking/lookup.py | finding a parcel by its tracking number |
| tracking/parcels.py | creating a parcel |
| tracking/status.py | status changes and the steps that are allowed |
| tracking/hubs.py | hub names |
| tracking/clock.py | the time: now(), UTC in the database, Bahrain time on the pages |
| tracking/money.py | fils to "1.250 BHD" |
| tracking/ai.py | the one place that talks to an AI model |
| tracking/settings.py | the staff key for your machine, support email and phone |
| tracking/migrations/ | the database, one .sql file per change |

## Statuses

created → picked_up → (at_hub →) out_for_delivery → delivered, or failed → out_for_delivery
again or returned (to the shop). Customers read them as words: "Out for delivery".

## The staff API

Send the header `X-Staff-Key: dev-staff-key` on your machine (the server has its own key):

- `POST /api/parcels` with JSON shop, recipient, phone, address (text), kg and km (numbers above 0)
- `POST /api/parcels/<number>/status` with JSON status, and hub (a hub id), driver (needed for
  out_for_delivery) and note when they apply

## The old XML API

`/xml/track?no=<number>` and `/xml/shop?name=<shop>` answer XML with the old status codes (NEW,
PICK, HUB, OUT, DONE, FAIL, RET). Two shops used it in 2023.

## Rules

- Times in the database are UTC, to the minute. Pages show Bahrain time (UTC+3).
- Money is whole fils (an int), shown with 3 decimals: 1.250 BHD.
- The database only changes through a NEW file in tracking/migrations/ (see tracking/db.py).
- AI: always `from tracking import ai` and `ai.ask_llm(prompt)`, never `from tracking.ai import
  ask_llm` (Darbni's tests replace ai.ask_llm with a fake model), and always have a fallback for
  when it fails.
