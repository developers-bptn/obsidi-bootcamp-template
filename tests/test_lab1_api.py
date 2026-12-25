from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_greet_with_name():
    assert client.get("/greet", params={"name": "Ada"}).json() == {"message": "Hello, Ada!"}


def test_greet_trims_spaces():
    assert client.get("/greet", params={"name": "  Ada  "}).json() == {"message": "Hello, Ada!"}


def test_greet_defaults_to_friend():
    assert client.get("/greet").json() == {"message": "Hello, friend!"}
    assert client.get("/greet", params={"name": "   "}).json() == {"message": "Hello, friend!"}


def test_greet_rejects_long_names():
    assert client.get("/greet", params={"name": "x" * 51}).status_code == 422
    assert client.get("/greet", params={"name": "x" * 50}).status_code == 200
