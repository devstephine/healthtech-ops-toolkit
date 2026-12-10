from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)

def test_health_ok():
    r = client.get("/api/health")
    assert r.status_code == 200
    b = r.json()
    assert b["status"] == "ok" and b["source"] == "local"

def test_index_served():
    r = client.get("/")
    assert r.status_code == 200
    assert "HealthTech Ops Toolkit" in r.text