"""Swift Parcel's hubs and depots, where parcels are sorted on their way."""


def hub_name(conn, hub_id):
    """The hub's name, or "" when there is no hub."""
    if hub_id is None:
        return ""
    row = conn.execute("SELECT name FROM hubs WHERE id = ?", (hub_id,)).fetchone()
    return row["name"] if row else ""
