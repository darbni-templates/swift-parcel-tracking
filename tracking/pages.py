"""The customer pages: search, a parcel's page, the FAQ and contact."""

from datetime import datetime

from flask import Blueprint, redirect, render_template, request, url_for

from tracking import clock, db, hubs, settings
from tracking.lookup import find_parcel

bp = Blueprint("pages", __name__)

# What customers read for each status.
LABELS = {
    "created": "Order received",
    "picked_up": "Picked up",
    "at_hub": "At our hub",
    "out_for_delivery": "Out for delivery",
    "delivered": "Delivered",
    "failed": "Delivery failed",
    "returned": "Returned to the shop",
}


@bp.get("/")
def home():
    return render_template("home.html")


@bp.get("/search")
def search():
    number = request.args.get("no", "")
    conn = db.connect()
    try:
        parcel = find_parcel(conn, number)
    finally:
        conn.close()
    if parcel is None:
        return render_template("not_found.html"), 404
    return redirect(url_for("pages.parcel_page", number=parcel["tracking_no"]))


def delivered_text(parcel):
    when = datetime.strptime(parcel["delivered_at"], clock.STAMP)
    return f"{when.day} {when:%b %Y, %H:%M}"


@bp.get("/parcel/<number>")
def parcel_page(number):
    conn = db.connect()
    try:
        parcel = find_parcel(conn, number)
        if parcel is None:
            return render_template("not_found.html"), 404
        rows = conn.execute(
            "SELECT * FROM events WHERE parcel_id = ? ORDER BY at DESC, id DESC", (parcel["id"],)
        ).fetchall()
        updates = []
        for row in rows:
            updates.append(
                {
                    "at": clock.show(row["at"]),
                    "label": LABELS[row["status"]],
                    "hub": hubs.hub_name(conn, row["hub_id"]),
                    "note": row["note"],
                }
            )
        driver = conn.execute(
            "SELECT driver FROM events WHERE parcel_id = ? AND driver IS NOT NULL"
            " ORDER BY id DESC LIMIT 1",
            (parcel["id"],),
        ).fetchone()
    finally:
        conn.close()
    delivered = delivered_text(parcel) if parcel["status"] == "delivered" else None
    return render_template(
        "parcel.html",
        parcel=parcel,
        label=LABELS[parcel["status"]],
        updates=updates,
        delivered=delivered,
        driver=driver["driver"] if driver else None,
    )


@bp.get("/faq")
def faq():
    return render_template("faq.html")


@bp.get("/contact")
def contact():
    return render_template("contact.html", email=settings.SUPPORT_EMAIL, phone=settings.SUPPORT_PHONE)
