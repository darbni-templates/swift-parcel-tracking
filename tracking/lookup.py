"""Finding a parcel by its tracking number. Every page and API that takes a number uses this."""


def find_parcel(conn, number):
    """The parcel with this tracking number (like SP100003), or None."""
    return conn.execute("SELECT * FROM parcels WHERE tracking_no = ?", (number,)).fetchone()
