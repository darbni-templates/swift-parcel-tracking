"""New parcels: shops send them through the staff API."""

from tracking import clock

FIELDS = ("shop", "recipient", "phone", "address")


class ParcelError(ValueError):
    """A parcel that can't be created; str(error) is the message for the shop, .code the HTTP
    status."""

    code = 400


def is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def check(data):
    """The message for what is wrong with this new parcel, or None when it is fine."""
    if not isinstance(data, dict):
        return "missing details"
    if any(not isinstance(data.get(f), str) or not data[f].strip() for f in FIELDS):
        return "missing details"
    if not all(is_number(data.get(f)) and data[f] > 0 for f in ("kg", "km")):
        return "kg and km must be numbers above 0"
    return None


def create_parcel(conn, data):
    """Save a new parcel and its first update, and return its row. The caller commits.

    data: {"shop", "recipient", "phone", "address": text, "kg", "km": numbers above 0}.
    Raises ParcelError when something is missing or wrong."""
    problem = check(data)
    if problem:
        raise ParcelError(problem)
    parcel_id = conn.execute("SELECT COALESCE(MAX(id), 0) + 1 FROM parcels").fetchone()[0]
    number = f"SP{100000 + parcel_id}"
    stamp = clock.utc_stamp()
    conn.execute(
        "INSERT INTO parcels (id, tracking_no, shop, recipient, phone, address, kg, km,"
        " delivery_date, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (
            parcel_id,
            number,
            *(data[f].strip() for f in FIELDS),
            data["kg"],
            data["km"],
            clock.next_working_day(clock.today()).isoformat(),
            stamp,
        ),
    )
    conn.execute(
        "INSERT INTO events (parcel_id, status, at) VALUES (?, 'created', ?)", (parcel_id, stamp)
    )
    return conn.execute("SELECT * FROM parcels WHERE id = ?", (parcel_id,)).fetchone()
