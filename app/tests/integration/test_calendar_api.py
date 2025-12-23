"""
Integration tests for calendar endpoints.
"""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_get_year_calendar() -> None:
    response = client.get("/api/v1/calendar/year/2025")
    assert response.status_code == 200
    payload = response.json()
    assert payload["success"] is True
    assert payload["data"]["year"] == 2025


def test_get_month_calendar() -> None:
    response = client.get("/api/v1/calendar/month/2025/3")
    assert response.status_code == 200
    payload = response.json()
    assert payload["success"] is True
    assert payload["data"]["month"] == 3
