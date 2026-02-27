import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_index(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert resp.json["version"] == "1.0.0"


def test_index_html(client):
    resp = client.get("/", headers={"Accept": "text/html"})
    assert resp.status_code == 200
    assert "text/html" in resp.content_type
    assert b"Task Tracker API" in resp.data


def test_get_tasks(client):
    resp = client.get("/tasks")
    assert resp.status_code == 200
    assert len(resp.json) >= 2


def test_create_task(client):
    resp = client.post("/tasks", json={"title": "Test task"})
    assert resp.status_code == 201
    assert resp.json["title"] == "Test task"
    assert resp.json["done"] is False


def test_create_task_missing_title(client):
    resp = client.post("/tasks", json={})
    assert resp.status_code == 400


def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json["status"] == "ok"
