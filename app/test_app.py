import os
import pytest
import tempfile

db_fd, db_path = tempfile.mkstemp()
os.environ["DB_PATH"] = db_path

from app import app, init_db

@pytest.fixture
def client():
    app.config["TESTING"] = True
    init_db()
    with app.test_client() as client:
        yield client

def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}

def test_shorten_and_redirect(client):
    res = client.post("/shorten", json={"url": "https://example.com"})
    assert res.status_code == 201
    code = res.get_json()["short_code"]

    redirect_res = client.get(f"/{code}")
    assert redirect_res.status_code == 302
    assert redirect_res.headers["Location"] == "https://example.com"

def test_invalid_url(client):
    res = client.post("/shorten", json={"url": "not-a-url"})
    assert res.status_code == 400

def test_not_found(client):
    res = client.get("/doesnotexist")
    assert res.status_code == 404
