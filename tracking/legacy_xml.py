"""The old XML API, from before the JSON API. Two shops' systems used it in 2023.

GET /xml/track?no=SP100003    one parcel
GET /xml/shop?name=Dana Books  every parcel of a shop
"""

from xml.sax.saxutils import escape

from flask import Blueprint, Response, request

from tracking import db
from tracking.lookup import find_parcel

bp = Blueprint("legacy_xml", __name__, url_prefix="/xml")

# The old system's status codes.
CODES = {
    "created": "NEW",
    "picked_up": "PICK",
    "at_hub": "HUB",
    "out_for_delivery": "OUT",
    "delivered": "DONE",
    "failed": "FAIL",
    "returned": "RET",
}


def xml(text, status=200):
    return Response('<?xml version="1.0"?>\n' + text, status=status, mimetype="application/xml")


def parcel_xml(parcel):
    return (
        f"<parcel><number>{escape(parcel['tracking_no'])}</number>"
        f"<status>{CODES[parcel['status']]}</status>"
        f"<day>{parcel['delivery_date']}</day></parcel>"
    )


@bp.get("/track")
def track():
    conn = db.connect()
    try:
        parcel = find_parcel(conn, request.args.get("no", ""))
    finally:
        conn.close()
    if parcel is None:
        return xml("<error>not found</error>", 404)
    return xml(parcel_xml(parcel))


@bp.get("/shop")
def shop():
    conn = db.connect()
    try:
        rows = conn.execute(
            "SELECT * FROM parcels WHERE shop = ? ORDER BY id", (request.args.get("name", ""),)
        ).fetchall()
    finally:
        conn.close()
    return xml("<parcels>" + "".join(parcel_xml(row) for row in rows) + "</parcels>")
