"""The JSON API. GET /api/parcels/<number> is public (shops show it on their sites); creating
parcels and changing their status is for staff, with the staff key in the X-Staff-Key header."""

from functools import wraps

from flask import Blueprint, current_app, jsonify, request

from tracking import db, hubs, settings
from tracking.lookup import find_parcel
from tracking.parcels import ParcelError, create_parcel
from tracking.status import StatusError, change_status

bp = Blueprint("api", __name__, url_prefix="/api")


def staff_only(view):
    @wraps(view)
    def checked(*args, **kwargs):
        if request.headers.get(settings.STAFF_HEADER) != current_app.config["STAFF_KEY"]:
            return jsonify(error="staff only"), 401
        return view(*args, **kwargs)

    return checked


def parcel_json(conn, parcel):
    """A parcel and its updates, oldest first."""
    data = dict(parcel)
    del data["id"]
    data["events"] = [
        {
            "status": row["status"],
            "at": row["at"],
            "hub": hubs.hub_name(conn, row["hub_id"]),
            "driver": row["driver"],
            "note": row["note"],
        }
        for row in conn.execute(
            "SELECT * FROM events WHERE parcel_id = ? ORDER BY at, id", (parcel["id"],)
        )
    ]
    return data


@bp.get("/parcels/<number>")
def get_parcel(number):
    conn = db.connect()
    try:
        parcel = find_parcel(conn, number)
        if parcel is None:
            return jsonify(error="no such parcel"), 404
        return jsonify(parcel_json(conn, parcel))
    finally:
        conn.close()


@bp.post("/parcels")
@staff_only
def new_parcel():
    conn = db.connect()
    try:
        try:
            parcel = create_parcel(conn, request.get_json(silent=True))
        except ParcelError as error:
            return jsonify(error=str(error)), error.code
        conn.commit()
        return jsonify(parcel_json(conn, parcel)), 201
    finally:
        conn.close()


@bp.post("/parcels/<number>/status")
@staff_only
def new_status(number):
    body = request.get_json(silent=True)
    if not isinstance(body, dict):
        return jsonify(error="unknown status"), 400
    conn = db.connect()
    try:
        parcel = find_parcel(conn, number)
        if parcel is None:
            return jsonify(error="no such parcel"), 404
        try:
            change_status(
                conn,
                parcel,
                body.get("status"),
                hub=body.get("hub"),
                driver=body.get("driver"),
                note=body.get("note") or "",
            )
        except StatusError as error:
            return jsonify(error=str(error)), error.code
        conn.commit()
        return jsonify(parcel_json(conn, find_parcel(conn, parcel["tracking_no"])))
    finally:
        conn.close()
