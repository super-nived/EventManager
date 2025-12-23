"""
Integration tests for note endpoints.
"""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_list_project_notes() -> None:
    response = client.get("/api/v1/notes/projects/project-1")
    assert response.status_code == 200
    payload = response.json()
    assert payload["success"] is True
    assert payload["data"]["count"] >= 1


def test_create_project_note() -> None:
    payload = {
        "author_name": "Test User",
        "author_role": "Engineer",
        "author_initials": "TU",
        "category": "general",
        "content": "Integration test note",
    }
    response = client.post("/api/v1/notes/projects/project-1", json=payload)
    assert response.status_code == 201
    body = response.json()
    assert body["success"] is True
    assert body["data"]["content"] == payload["content"]
