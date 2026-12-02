"""KnowledgeBridge cohort analytics API: L2E independent practical capstone."""
import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="KnowledgeBridge Assessment API")

scores = np.array([
    [74, 88, 91],
    [67, 75, 82],
    [90, 84, 87],
    [76, 69, 73],
])

PASS_MARK = 75
quiz_bonus = np.array([1, 0, 4])

staff_only_note = "Private: teacher moderation notes"


class CohortReportPublic(BaseModel):
    student_count: int
    quiz_count: int
    student_averages: list[float]
    quiz_averages: list[float]
    passes_per_student: list[int]
    adjusted_scores: list[list[int]]


@app.get("/api/v1/analytics/cohort", response_model=CohortReportPublic)
def get_cohort_report():
    student_averages = scores.mean(axis=1).round(2).tolist()
    quiz_averages = scores.mean(axis=0).round(2).tolist()
    passed_flags = scores >= PASS_MARK
    passes_per_student = passed_flags.sum(axis=1).tolist()
    adjusted_scores = (scores + quiz_bonus).tolist()

    return {
        "student_count": int(scores.shape[0]),
        "quiz_count": int(scores.shape[1]),
        "student_averages": student_averages,
        "quiz_averages": quiz_averages,
        "passes_per_student": passes_per_student,
        "adjusted_scores": adjusted_scores,
    }
