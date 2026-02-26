from fastapi.testclient import TestClient
from main import app, VERSION

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "timestamp" in data

def test_version():
    response = client.get("/version")
    assert response.status_code == 200
    data = response.json()
    assert data["version"] == VERSION