import pytest
from decimal import Decimal

from webcalculator import create_app
from webcalculator.config import load_config


@pytest.fixture
def app(monkeypatch):
    # Ensure SECRET_KEY not required for tests
    monkeypatch.delenv("SECRET_KEY", raising=False)
    cfg = load_config()
    app = create_app(cfg)
    app.config.update({"TESTING": True})
    return app


@pytest.fixture
def client(app):
    return app.test_client()


def test_get_index_status_code(client):
    res = client.get("/")
    assert res.status_code == 200
    assert b"WebCalculator" in res.data


def test_post_calculate_success_html(client):
    res = client.post("/calculate", data={"a": "1.5", "b": "2.25", "operator": "+"})
    assert res.status_code == 200
    assert b"1.5" in res.data and b"2.25" in res.data and b"3.75" in res.data


def test_api_calculate_success_json(client):
    res = client.post("/api/calculate", json={"a": "1.5", "b": "2.5", "operator": "+"})
    assert res.status_code == 200
    data = res.get_json()
    assert data["status"] == "success"
    assert data["result"] in ("4.0", "4")


def test_api_invalid_input_returns_400(client):
    res = client.post("/api/calculate", json={"a": "abc", "b": "1", "operator": "+"})
    assert res.status_code == 400
    data = res.get_json()
    assert data["status"] == "error"


def test_api_division_by_zero_returns_400(client):
    res = client.post("/api/calculate", json={"a": "1", "b": "0", "operator": "/"})
    assert res.status_code == 400
    data = res.get_json()
    assert data["message"] == "Division by zero"
