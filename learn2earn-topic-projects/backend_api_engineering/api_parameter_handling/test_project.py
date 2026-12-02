from backend_api_engineering.api_parameter_handling.main import app
from fastapi.testclient import TestClient
c=TestClient(app)
def test_path(): assert c.get("/resources/2").json()["subject"]=="Mathematics"
def test_query(): assert len(c.get("/resources?subject=chemistry").json())==1
def test_limit(): assert c.get("/resources?limit=0").status_code==422
