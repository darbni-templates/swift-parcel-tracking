from conftest import STAFF


def test_a_parcel_as_json(client):
    data = client.get("/api/parcels/SP100002").get_json()
    assert data["tracking_no"] == "SP100002"
    assert data["status"] == "out_for_delivery"
    assert [event["status"] for event in data["events"]] == [
        "created",
        "picked_up",
        "at_hub",
        "out_for_delivery",
    ]


def test_an_unknown_parcel(client):
    response = client.get("/api/parcels/SP999999")
    assert response.status_code == 404
    assert response.get_json() == {"error": "no such parcel"}


def test_a_new_parcel(new_parcel):
    parcel = new_parcel()
    assert parcel["tracking_no"] == "SP100007"  # after the 6 demo parcels
    assert parcel["status"] == "created"
    # Tuesday 24 November: delivered the next working day.
    assert parcel["delivery_date"] == "2026-11-25"


def test_a_parcel_on_thursday_comes_on_sunday(app, client, new_parcel):
    app.config["NOW"] = "2026-11-26T10:00"
    assert new_parcel()["delivery_date"] == "2026-11-29"


def test_a_parcel_without_an_address(client):
    body = {"shop": "Gulf Gadgets", "recipient": "Sara", "phone": "1", "address": " ", "kg": 1, "km": 2}
    response = client.post("/api/parcels", json=body, headers=STAFF)
    assert response.status_code == 400
    assert response.get_json() == {"error": "missing details"}


def test_staff_only(client):
    assert client.post("/api/parcels", json={}).status_code == 401
    assert client.post("/api/parcels/SP100004/status", json={"status": "picked_up"}).status_code == 401
