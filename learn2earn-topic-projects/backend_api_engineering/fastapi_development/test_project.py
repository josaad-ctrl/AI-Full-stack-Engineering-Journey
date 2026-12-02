from backend_api_engineering.fastapi_development.main import app
from fastapi.testclient import TestClient
client=TestClient(app)
def test_health(): assert client.get("/health").json()=={"status":"ok"}
def test_subjects(): assert client.get("/api/v1/subjects").json()==["Chemistry","Mathematics"]
def test_openapi(): assert client.get("/openapi.json").status_code==200
