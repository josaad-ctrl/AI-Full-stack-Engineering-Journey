from data_validation_and_numerical_computing.api_request_response_models.main import app
from fastapi.testclient import TestClient
c=TestClient(app)
def test_public(): assert c.post("/students",json={"name":"Demo","score":75}).json()=={"name":"Demo","score":75,"passed":True}
def test_bad_score(): assert c.post("/students",json={"name":"Demo","score":-1}).status_code==422
