import os
import sys
import tempfile

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app


@pytest.fixture
def client():
    with tempfile.TemporaryDirectory() as d:
        app = create_app(os.path.join(d, "tasks.json"))
        app.testing = True
        with app.test_client() as c:
            yield c


def test_list_empty(client):
    assert client.get("/api/tasks").get_json() == []


def test_create(client):
    r = client.post("/api/tasks", json={"title": "买菜"})
    assert r.status_code == 201
    assert r.get_json()["title"] == "买菜"


def test_create_rejects_empty(client):
    r = client.post("/api/tasks", json={"title": ""})
    assert r.status_code == 400


def test_patch_toggles_done(client):
    tid = client.post("/api/tasks", json={"title": "x"}).get_json()["id"]
    r = client.patch(f"/api/tasks/{tid}", json={"done": True})
    assert r.get_json()["done"] is True


def test_delete(client):
    tid = client.post("/api/tasks", json={"title": "x"}).get_json()["id"]
    assert client.delete(f"/api/tasks/{tid}").status_code == 204
    assert client.get("/api/tasks").get_json() == []


def test_patch_missing_returns_404(client):
    assert client.patch("/api/tasks/999", json={"done": True}).status_code == 404
