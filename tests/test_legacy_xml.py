def test_track_one_parcel(client):
    response = client.get("/xml/track?no=SP100002")
    assert response.status_code == 200
    assert response.mimetype == "application/xml"
    assert "<number>SP100002</number><status>OUT</status>" in response.text


def test_track_an_unknown_parcel(client):
    response = client.get("/xml/track?no=SP999999")
    assert response.status_code == 404
    assert "<error>not found</error>" in response.text


def test_a_shops_parcels(client):
    response = client.get("/xml/shop?name=Pearl Pets")
    assert response.text.count("<parcel>") == 1
    assert "<status>HUB</status>" in response.text
