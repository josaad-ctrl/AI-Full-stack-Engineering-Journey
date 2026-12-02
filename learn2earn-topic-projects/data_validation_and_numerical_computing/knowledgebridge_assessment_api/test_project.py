from fastapi.testclient import TestClient
from fastapi.routing import APIRoute
from data_validation_and_numerical_computing.knowledgebridge_assessment_api.main import app, scores, CohortReportPublic

client = TestClient(app)
PATH = "/api/v1/analytics/cohort"


def test_original_matrix():
    assert scores.tolist() == [[74, 88, 91], [67, 75, 82], [90, 84, 87], [76, 69, 73]]


def test_get_registered():
    assert any(isinstance(r, APIRoute) and r.path == PATH and "GET" in r.methods for r in app.routes)


def test_response_model():
    route = next(r for r in app.routes if isinstance(r, APIRoute) and r.path == PATH)
    assert route.response_model is CohortReportPublic


def test_http_status():
    assert client.get(PATH).status_code == 200


def test_public_fields():
    assert set(client.get(PATH).json()) == {"student_count", "quiz_count", "student_averages", "quiz_averages", "passes_per_student", "adjusted_scores"}


def test_counts():
    data = client.get(PATH).json()
    assert (data["student_count"], data["quiz_count"]) == (4, 3)


def test_student_averages():
    assert client.get(PATH).json()["student_averages"] == [84.33, 74.67, 87.0, 72.67]


def test_quiz_averages():
    assert client.get(PATH).json()["quiz_averages"] == [76.75, 79.0, 83.25]


def test_passing_counts():
    values = client.get(PATH).json()["passes_per_student"]
    assert values == [2, 2, 3, 1]
    assert all(type(v) is int for v in values)


def test_bonus_broadcasting():
    assert client.get(PATH).json()["adjusted_scores"] == [[75, 88, 95], [68, 75, 86], [91, 84, 91], [77, 69, 77]]


def test_internal_note_excluded():
    response = client.get(PATH)
    assert "staff_only_note" not in response.json()
    assert "teacher moderation notes" not in response.text
