def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Track your parcel" in response.text


def test_search_goes_to_the_parcel_page(client):
    response = client.get("/search?no=SP100003")
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/parcel/SP100003")


def test_an_unknown_number(client):
    response = client.get("/search?no=SP999999")
    assert response.status_code == 404
    assert "We could not find that parcel" in response.text


def test_parcel_page(client):
    response = client.get("/parcel/SP100003")
    assert response.status_code == 200
    assert "Parcel SP100003" in response.text
    assert "Status: At our hub" in response.text
    assert "Muharraq Depot" in response.text


def test_updates_are_in_bahrain_time(client):
    # Saved 2026-11-23 23:10 UTC: 02:10 the next morning in Bahrain.
    assert "24 Nov 2026, 02:10" in client.get("/parcel/SP100003").text


def test_out_for_delivery_names_the_driver(client):
    text = client.get("/parcel/SP100002").text
    assert "Your parcel is out for delivery today with Joseph Mathew." in text


def test_faq_and_contact(client):
    assert "Frequently asked questions" in client.get("/faq").text
    assert "support@swiftparcel.bh" in client.get("/contact").text
