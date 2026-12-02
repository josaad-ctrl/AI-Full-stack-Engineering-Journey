from backend_api_engineering.knowledgebridge_resource_api.main import app, resources
from fastapi.testclient import TestClient
import pytest
c=TestClient(app)
@pytest.fixture(autouse=True)
def reset():
    old=resources.copy(); yield; resources.clear(); resources.update(old)
def test_health(): assert c.get("/health").status_code==200
def test_list(): assert len(c.get("/api/v1/resources").json())==2
def test_count(): assert c.get("/api/v1/resources/count?subject=CHEMISTRY").json()=={"count":1}
def test_missing(): assert c.get("/api/v1/resources/999").status_code==404
def test_create():
    r=c.post("/api/v1/resources",json={"title":"Cells","subject":"Biology"}); assert r.status_code==201
    assert c.get(f"/api/v1/resources/{r.json()['id']}").json()["title"]=="Cells"
def test_validation(): assert c.post("/api/v1/resources",json={"title":""}).status_code==422
