from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_list_items() -> None:
    response = client.get("/api/v1/items")
    assert response.status_code == 200
    payload = response.json()
    assert isinstance(payload, list)
    assert payload[0]["name"] == "sample"


def test_create_item() -> None:
    response = client.post("/api/v1/items", json={"name": "new-item"})
    assert response.status_code == 201
    payload = response.json()
    assert payload["name"] == "new-item"
    assert "id" in payload
