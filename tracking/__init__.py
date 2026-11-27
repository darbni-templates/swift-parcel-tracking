"""Swift Parcel's tracking site: customers follow their parcel, shops and staff use the API."""

from flask import Flask

from tracking import api, clock, db, legacy_xml, money, pages, settings


def create_app(config=None):
    app = Flask(__name__)
    app.config.update(
        DATABASE="tracking.sqlite", SECRET_KEY="dev-only-change-me", STAFF_KEY=settings.STAFF_KEY
    )
    app.config.update(config or {})
    db.migrate(app.config["DATABASE"])  # runs the new files in tracking/migrations/
    for area in (pages, api, legacy_xml):
        app.register_blueprint(area.bp)
    app.jinja_env.filters["bhd"] = money.bhd  # {{ 1250 | bhd }} -> 1.250 BHD
    app.jinja_env.filters["bahrain_time"] = clock.show  # {{ event.at | bahrain_time }}
    return app
