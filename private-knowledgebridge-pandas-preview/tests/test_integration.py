from fastapi.testclient import TestClient
from app.main import app
from app.resource_api import resources
import pytest
c=TestClient(app)
@pytest.fixture(autouse=True)
def reset():
    old=resources.copy(); yield; resources.clear(); resources.update(old)
def test_health(): assert c.get("/health").status_code==200
def test_resources(): assert c.get("/api/v1/resources/count?subject=chemistry").json()=={"count":1}
def test_create():
    r=c.post("/api/v1/resources",json={"title":"Cells","subject":"Biology"}); assert r.status_code==201
    assert c.get(f"/api/v1/resources/{r.json()['id']}").json()["subject"]=="Biology"
def test_missing(): assert c.get("/api/v1/resources/999").status_code==404
def test_analytics():
    r=c.get("/api/v1/analytics/cohort"); assert r.status_code==200; assert r.json()["passes_per_student"]==[2,2,3,1]; assert len(r.json())==6
    assert "staff_only_note" not in r.text
def test_openapi():
    paths=c.get("/openapi.json").json()["paths"]; assert "/api/v1/resources" in paths and "/api/v1/analytics/cohort" in paths

def test_pandas_preview():
    r=c.get("/api/v1/analytics/student-records"); assert r.status_code==200; assert r.json()["high_performers"]==["A02"]
