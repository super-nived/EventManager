"""
Integration tests for events endpoints.
"""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_list_events() -> None:
    response = client.get("/api/v1/events/", params={"year": 2025})
    assert response.status_code == 200
    payload = response.json()
    assert payload["success"] is True
    assert payload["data"]["count"] >= 1


def test_get_event_detail() -> None:
    response = client.get("/api/v1/events/event-1")
    assert response.status_code == 200
    payload = response.json()
    assert payload["success"] is True
    assert payload["data"]["id"] == "event-1"
