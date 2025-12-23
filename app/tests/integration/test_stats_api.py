"""
Integration tests for stats endpoints.
"""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_get_stats_summary() -> None:
    response = client.get("/api/v1/stats/summary")
    assert response.status_code == 200
    payload = response.json()
    assert payload["success"] is True
    assert "summary" in payload["data"]
