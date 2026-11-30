"""Automated API & Integration Tests for TaskFlow FastAPI Backend."""

from fastapi.testclient import TestClient
import pytest

from main import app, init_db


@pytest.fixture(autouse=True)
def isolated_db(tmp_path, monkeypatch):
    """Use a fresh temporary SQLite DB for every test."""
    db_file = tmp_path / "test_tasks.db"
    monkeypatch.setenv("TASKS_DB_PATH", str(db_file))
    init_db()
    yield


client = TestClient(app)


def test_health_endpoint():
    resp = client.get("/health")
    assert resp.status_code == 200
    body = resp.json()
    assert body["status"] == "healthy"
    assert body["service"] == "taskflow-api"


def test_frontend_served_at_root():
    resp = client.get("/")
    assert resp.status_code == 200
    assert "TaskFlow" in resp.text


def test_create_list_filter_tasks():
    payload_1 = {
        "title": "Configure Docker build",
        "description": "Add multi-stage Dockerfile",
        "priority": "High",
        "status": "To Do",
        "assignee": "Alice",
    }
    payload_2 = {
        "title": "Write API docs",
        "description": "Document endpoints in README",
        "priority": "Low",
        "status": "In Progress",
        "assignee": "Bob",
    }
    r1 = client.post("/api/tasks", json=payload_1)
    r2 = client.post("/api/tasks", json=payload_2)
    assert r1.status_code == 201
    assert r2.status_code == 201

    all_tasks = client.get("/api/tasks")
    assert all_tasks.status_code == 200
    assert len(all_tasks.json()) == 2

    high_tasks = client.get("/api/tasks", params={"priority": "High"})
    assert len(high_tasks.json()) == 1
    assert high_tasks.json()[0]["title"] == "Configure Docker build"

    in_prog = client.get("/api/tasks", params={"status": "In Progress"})
    assert len(in_prog.json()) == 1
    assert in_prog.json()[0]["assignee"] == "Bob"


def test_update_and_delete_task():
    created = client.post(
        "/api/tasks",
        json={"title": "Deploy to staging", "priority": "Medium", "status": "To Do"},
    ).json()
    task_id = created["id"]

    patch_resp = client.patch(
        f"/api/tasks/{task_id}",
        json={"status": "Done", "priority": "High"},
    )
    assert patch_resp.status_code == 200
    assert patch_resp.json()["status"] == "Done"
    assert patch_resp.json()["priority"] == "High"

    del_resp = client.delete(f"/api/tasks/{task_id}")
    assert del_resp.status_code == 200
    assert del_resp.json()["deleted"] is True

    get_deleted = client.get(f"/api/tasks/{task_id}")
    assert get_deleted.status_code == 404


def test_validation_and_not_found():
    bad_resp = client.post("/api/tasks", json={"title": "", "priority": "Invalid"})
    assert bad_resp.status_code == 422

    missing_patch = client.patch("/api/tasks/99999", json={"status": "Done"})
    assert missing_patch.status_code == 404
