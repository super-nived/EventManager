"""
Integration tests for project endpoints.
"""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_get_project_detail() -> None:
    response = client.get("/api/v1/projects/project-1")
    assert response.status_code == 200
    payload = response.json()
    assert payload["success"] is True
    assert payload["data"]["id"] == "project-1"
