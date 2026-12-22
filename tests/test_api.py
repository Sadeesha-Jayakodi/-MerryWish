import pytest
from app import create_app

GOOD = {"recipient_name": "Sarah", "sender_name": "John", "message": "Merry Christmas! 🎄", "template_key": "evergreen"}

@pytest.fixture
def client():
    app = create_app({"TESTING": True, "SQLALCHEMY_DATABASE_URI": "sqlite://", "RATELIMIT_ENABLED": False})
    return app.test_client()

def test_health(client):
    assert client.get("/api/health").json == {"status": "ok"}

def test_create_and_view(client):
    first = client.post("/api/greetings", json=GOOD)
    public_id = first.json["greeting"]["public_id"]
    assert first.status_code == 201
    assert client.get(f"/api/greetings/{public_id}").json["greeting"]["message"] == GOOD["message"]
    assert "Sarah" in client.get(f"/card/{public_id}").text
    assert client.post("/api/greetings", json=GOOD).json["greeting"]["public_id"] != public_id

@pytest.mark.parametrize("field,value", [("recipient_name", "  "), ("sender_name", "a" * 41),
    ("message", "a" * 301), ("template_key", "other"), ("template_key", [])])
def test_invalid(client, field, value):
    response = client.post("/api/greetings", json={**GOOD, field: value})
    assert response.status_code == 400 and field in response.json["error"]["fields"]

def test_html_is_escaped_and_unknown_is_404(client):
    made = client.post("/api/greetings", json={**GOOD, "message": "<b>x</b>"}).json
    assert "&lt;b&gt;" in client.get("/card/" + made["greeting"]["public_id"]).text
    assert client.get("/card/nope").status_code == 404
    assert client.get("/api/greetings/nope").json["error"]["code"] == "not_found"
