from data_validation_and_numerical_computing.analytics_integration.main import app
from fastapi.testclient import TestClient
c=TestClient(app)
def test_summary(): assert c.get("/summary").json()=={"student_count":3,"mean_score":80.0,"pass_count":2}
def test_schema(): assert "Summary" in c.get("/openapi.json").json()["components"]["schemas"]
