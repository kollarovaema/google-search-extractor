from app import app

def test_search_endpoint_returns_json():
    client = app.test_client()
    response = client.get("/search?q=test")

    assert response.status_code == 200
    data = response.get_json()
    assert isinstance(data, list)
