"""Swift Parcel's clock. Use clock.now(), never datetime.now(): tests (yours and Darbni's) set the
time with the app's NOW setting, to try a morning, a late delivery or the next day.

The database keeps every time in UTC, as text to the minute ("2026-11-24 06:00"): the servers and
the drivers' phones agree on UTC. People in Bahrain read Bahrain time (UTC+3)."""

from datetime import date, datetime, timedelta, timezone

from flask import current_app

# Asia/Bahrain: UTC+3 all year (Bahrain has no summer time).
BAHRAIN = timezone(timedelta(hours=3), "Asia/Bahrain")
STAMP = "%Y-%m-%d %H:%M"  # how times are saved: UTC, to the minute
WEEKEND = (4, 5)  # Friday and Saturday (Monday is 0): no deliveries


def now() -> datetime:
    """The time in Bahrain now, or app.config["NOW"] if it is set (Bahrain time, written like
    "2026-11-24T09:00")."""
    fixed = current_app.config.get("NOW")
    if fixed:
        return datetime.fromisoformat(fixed).replace(tzinfo=BAHRAIN)
    return datetime.now(BAHRAIN)


def today() -> date:
    """Today's date in Bahrain."""
    return now().date()


def utc_stamp() -> str:
    """clock.now() in UTC, as text to save in the database: "2026-11-24 06:00"."""
    return now().astimezone(timezone.utc).strftime(STAMP)


def to_bahrain(saved: str) -> datetime:
    """A saved UTC time ("2026-11-24 06:00") as a Bahrain time."""
    return datetime.strptime(saved, STAMP).replace(tzinfo=timezone.utc).astimezone(BAHRAIN)


def show(saved: str) -> str:
    """A saved UTC time the way customers read it, in Bahrain time: "24 Nov 2026, 09:00"."""
    when = to_bahrain(saved)
    return f"{when.day} {when:%b %Y, %H:%M}"


def next_working_day(day: date) -> date:
    """The first day after `day` that is not a Friday or a Saturday."""
    day += timedelta(days=1)
    while day.weekday() in WEEKEND:
        day += timedelta(days=1)
    return day
