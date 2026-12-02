# KnowledgeBridge Assessment & Analytics API

**Learn2Earn: AI Full-Stack Engineering Portfolio** · Independent engineering portfolio

## Why this project exists

The aim of this capstone is to make a cohort of student scores accessible through a clear, predictable API rather than a collection of standalone calculations. It is the point at which HTTP routing, typed models, array dimensions, broadcasting and testing become a single working service.

## What I am learning

The input is a fixed four-by-three matrix: rows represent students and columns represent quizzes. `axis=1` gives a mean per student; `axis=0` gives a mean per quiz. `scores >= 75` creates a Boolean matrix, and summing across columns gives the number of passed quizzes per student. A bonus vector of length three broadcasts across the four rows. The public Pydantic model specifies six fields; the illustrative internal note is not returned. This is not access control, and no real student data is used.

## How the implementation works

The original submitted calculation is retained in `get_cohort_report`. Its six output fields are constructed from the matrix dimensions, means rounded to two decimal places, original-score passing counts and bonus-adjusted scores.

| Student | Quiz 1 | Quiz 2 | Quiz 3 | Mean | Passes |
|---|---:|---:|---:|---:|---:|
| 1 | 74 | 88 | 91 | 84.33 | 2 |
| 2 | 67 | 75 | 82 | 74.67 | 2 |
| 3 | 90 | 84 | 87 | 87.00 | 3 |
| 4 | 76 | 69 | 73 | 72.67 | 1 |

```python
student_averages = scores.mean(axis=1).round(2).tolist()
quiz_averages = scores.mean(axis=0).round(2).tolist()
passed_flags = scores >= PASS_MARK
passes_per_student = passed_flags.sum(axis=1).tolist()
adjusted_scores = (scores + quiz_bonus).tolist()
```
The bonus `[1, 0, 4]` applies to every student, while the pass rule is evaluated before adjustment. The data is fixed in the module; there is no client-supplied score matrix.

## Project structure

| File | Responsibility |
|---|---|
| [`main.py`](main.py) | Implementation and FastAPI application |
| [`test_project.py`](test_project.py) | Automated checks for the implementation |
| `__init__.py` | Makes the folder importable as a Python package |
| [`../../requirements.txt`](../../requirements.txt) | Shared package dependencies |

## Running the project

From the repository root (not this individual folder), create and activate a virtual environment and install the shared requirements as described in the [repository guide](../../README.md). Then run:

```bash
python -m uvicorn data_validation_and_numerical_computing.knowledgebridge_assessment_api.main:app --reload
python -m pytest data_validation_and_numerical_computing/knowledgebridge_assessment_api -q
```
Open [Swagger UI](http://127.0.0.1:8000/docs) while Uvicorn is running. Use a second terminal with the same environment for tests, or stop the server first; only one local service should bind port 8000 at a time.

## Example and expected behavior

`GET /api/v1/analytics/cohort` returns HTTP 200:

```json
{
  "student_count": 4,
  "quiz_count": 3,
  "student_averages": [84.33, 74.67, 87.0, 72.67],
  "quiz_averages": [76.75, 79.0, 83.25],
  "passes_per_student": [2, 2, 3, 1],
  "adjusted_scores": [[75, 88, 95], [68, 75, 86], [91, 84, 91], [77, 69, 77]]
}
```

## How the tests establish confidence

Eleven tests check the original matrix, registered GET route, response model, HTTP 200 status, exact public fields, dimensions, both averages, integer pass counts, bonus broadcasting and absence of the internal note. The practical submission previously earned 100% on 11 checks in the independent programme; these portfolio tests were added separately.

## Learning checkpoint

Calculate the second student's mean and the first quiz's mean by hand. Explain the different lengths of the two mean arrays. Predict what would change if passing were calculated on adjusted scores, and describe why changing that rule would require updating the tests.

## How this fits into KnowledgeBridge

This becomes `app/assessment_api.py` in the cumulative KnowledgeBridge backend. It complements the resource service without sharing its data store; actual linkage between learning resources and assessment records is future work.

## Evidence, limitations and publication

Recovered independent practical submission. Calculation logic retained; documentation and portfolio tests are AI-assisted. The original practical assessment earned 100% (11/11 checks), not an official Learn2Earn grade.

All records are synthetic examples. This independent initiative draws inspiration from Learn2Earn's AI Full-Stack Engineering curriculum; it is not an official Learn2Earn repository, product or endorsement. Automated tests verify code behavior, not personal mastery. Share assessment-derived content only where permitted.
