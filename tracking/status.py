"""Status changes: staff and drivers move a parcel along, one step at a time."""

from tracking import clock

STATUSES = (
    "created",
    "picked_up",
    "at_hub",
    "out_for_delivery",
    "delivered",
    "failed",
    "returned",
)


class StatusError(ValueError):
    """A change that is not allowed; .code is the HTTP status, str(error) the message."""

    def __init__(self, message, code):
        super().__init__(message)
        self.code = code


def allowed_next(current):
    if current == "created":
        return ["picked_up"]
    if current == "picked_up":
        return ["at_hub", "out_for_delivery"]
    if current == "at_hub":
        return ["out_for_delivery"]
    if current == "out_for_delivery":
        return ["delivered", "failed"]
    if current == "failed":
        return ["out_for_delivery", "returned"]
    return []  # delivered and returned are the end


def change_status(conn, parcel, new, hub=None, driver=None, note=""):
    """Move the parcel to `new` and add an update. The caller commits. Raises StatusError."""
    if new not in STATUSES:
        raise StatusError("unknown status", 400)
    if new not in allowed_next(parcel["status"]):
        raise StatusError(f"not allowed: {parcel['status']} to {new}", 409)
    if hub is not None and not conn.execute("SELECT 1 FROM hubs WHERE id = ?", (hub,)).fetchone():
        raise StatusError("unknown hub", 400)
    if new == "out_for_delivery" and not (isinstance(driver, str) and driver.strip()):
        raise StatusError("missing driver", 400)
    stamp = clock.utc_stamp()
    conn.execute(
        "INSERT INTO events (parcel_id, status, hub_id, driver, note, at) VALUES (?, ?, ?, ?, ?, ?)",
        (parcel["id"], new, hub, driver.strip() if driver else None, note or "", stamp),
    )
    conn.execute("UPDATE parcels SET status = ? WHERE id = ?", (new, parcel["id"]))
    if new == "delivered":
        conn.execute("UPDATE parcels SET delivered_at = ? WHERE id = ?", (stamp, parcel["id"]))
