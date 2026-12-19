from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_detect_never_returns_the_value():
    r = client.post("/detect", json={"text": "Mail ravi.kumar@acme.in"})
    body = r.json()
    assert body["entities"][0]["type"] == "EMAIL"
    assert "ravi.kumar@acme.in" not in r.text
