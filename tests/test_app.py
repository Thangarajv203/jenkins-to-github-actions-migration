import pytest

from app.app import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_health_returns_ok(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_greet_returns_message(client):
    response = client.get("/greet?name=Student")
    assert response.status_code == 200
    assert response.get_json() == {"message": "Hello, Student!"}


def test_greet_without_name_returns_400(client):
    response = client.get("/greet")
    assert response.status_code == 400


def test_greet_rejects_blank_name(client):
    response = client.get("/greet?name=%20%20")
    assert response.status_code == 400


def test_greet_rejects_long_name(client):
    response = client.get("/greet?name=" + "a" * 51)
    assert response.status_code == 400
