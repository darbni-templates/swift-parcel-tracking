-- Every time is UTC, as text to the minute: '2026-11-24 06:00'.
CREATE TABLE hubs (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);

CREATE TABLE parcels (
    id INTEGER PRIMARY KEY,
    tracking_no TEXT NOT NULL UNIQUE,
    shop TEXT NOT NULL,
    recipient TEXT NOT NULL,
    phone TEXT NOT NULL,
    address TEXT NOT NULL,
    kg REAL NOT NULL,
    km REAL NOT NULL,
    status TEXT NOT NULL DEFAULT 'created',
    delivery_date TEXT NOT NULL,  -- the planned day, in Bahrain: '2026-11-25'
    created_at TEXT NOT NULL,
    delivered_at TEXT
);

-- One row per update a customer sees: every status change, with where and who.
CREATE TABLE events (
    id INTEGER PRIMARY KEY,
    parcel_id INTEGER NOT NULL REFERENCES parcels (id),
    status TEXT NOT NULL,
    hub_id INTEGER REFERENCES hubs (id),
    driver TEXT,
    note TEXT NOT NULL DEFAULT '',
    at TEXT NOT NULL
);
