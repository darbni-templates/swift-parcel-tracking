from conftest import STAFF


def change(client, number, **body):
    return client.post(f"/api/parcels/{number}/status", json=body, headers=STAFF)


def test_picked_up(client):
    response = change(client, "SP100004", status="picked_up")
    assert response.status_code == 200
    assert response.get_json()["status"] == "picked_up"


def test_a_step_that_is_not_allowed(client):
    response = change(client, "SP100004", status="delivered")
    assert response.status_code == 409
    assert response.get_json() == {"error": "not allowed: created to delivered"}


def test_an_unknown_status(client):
    response = change(client, "SP100004", status="lost")
    assert response.status_code == 400
    assert response.get_json() == {"error": "unknown status"}


def test_out_for_delivery_needs_a_driver(client):
    assert change(client, "SP100003", status="out_for_delivery").status_code == 400
    response = change(client, "SP100003", status="out_for_delivery", driver="Hamad Isa", hub=3)
    assert response.status_code == 200
    assert response.get_json()["events"][-1]["driver"] == "Hamad Isa"


def test_delivered_keeps_the_time(client):
    response = change(client, "SP100002", status="delivered", note="Handed to Ali")
    assert response.get_json()["delivered_at"] == "2026-11-24 06:00"  # 09:00 in Bahrain, in UTC
