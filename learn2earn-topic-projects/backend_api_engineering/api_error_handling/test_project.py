from backend_api_engineering.api_error_handling.main import app
from fastapi.testclient import TestClient
c=TestClient(app)
def test_not_found(): assert c.get("/resources/2").status_code==404
def test_conflict(): assert c.post("/resources/1").status_code==409
def test_invalid(): assert c.get("/resources/no").status_code==422
