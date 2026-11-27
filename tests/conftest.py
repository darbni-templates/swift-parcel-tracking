import pytest

from tracking import create_app

STAFF = {"X-Staff-Key": "dev-staff-key"}


@pytest.fixture
def app(tmp_path):
    # NOW fixes Swift Parcel's clock (clock.now()): Tuesday 24 November 2026, 09:00 in Bahrain.
    return create_app(
        {"TESTING": True, "DATABASE": str(tmp_path / "test.sqlite"), "NOW": "2026-11-24T09:00"}
    )


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def new_parcel(client):
    """Create a parcel through the staff API and return its JSON."""

    def create(**changes):
        body = {
            "shop": "Gulf Gadgets",
            "recipient": "Sara Ahmed",
            "phone": "33445566",
            "address": "Flat 4, Building 12, Road 1702, Block 317, Manama",
            "kg": 1.5,
            "km": 10,
            **changes,
        }
        response = client.post("/api/parcels", json=body, headers=STAFF)
        assert response.status_code == 201, response.get_json()
        return response.get_json()

    return create
