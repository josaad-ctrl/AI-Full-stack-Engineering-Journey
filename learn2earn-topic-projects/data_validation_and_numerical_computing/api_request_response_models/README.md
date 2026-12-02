# API Request & Response Modelling

**Learn2Earn: AI Full-Stack Engineering Portfolio** · Independent engineering portfolio

## Why this project exists

The client should provide only the information it controls; the server should calculate its own results and expose only approved fields. This lab demonstrates that distinction through a simple student-report endpoint.

## What I am learning

A request model defines what the API accepts. A response model defines the shape of the returned representation. These are separate concerns even when they share some fields. Here `StudentPublic` inherits the `name` and `score` fields from `StudentInput` and adds the server-calculated `passed` Boolean. A response model can filter undeclared fields, but it is not a substitute for authorization or safe data handling.

## How the implementation works

FastAPI validates the JSON body against `StudentInput` (nonempty name, score 0–100). The handler converts the model to a dictionary, calculates `passed` from `score >= 75`, and also returns a demonstration internal note. Because the decorator declares `response_model=StudentPublic`, the note is not included in the public response.

```python
return {**payload.model_dump(), "passed": payload.score >= 75,
        "internal_note": "demo only"}
```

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
python -m uvicorn data_validation_and_numerical_computing.api_request_response_models.main:app --reload
python -m pytest data_validation_and_numerical_computing/api_request_response_models -q
```
Open [Swagger UI](http://127.0.0.1:8000/docs) while Uvicorn is running. Use a second terminal with the same environment for tests, or stop the server first; only one local service should bind port 8000 at a time.

## Example and expected behavior

```bash
curl -X POST http://127.0.0.1:8000/students \
  -H 'Content-Type: application/json' -d '{"name":"Demo","score":75}'
```
Expected HTTP 200 body: `{"name":"Demo","score":75,"passed":true}`. A score of -1 returns 422. This endpoint calculates a report; it does not save a student.

## How the tests establish confidence

Two tests verify the exact public JSON for a valid input (including the absence of the internal note) and HTTP 422 for a negative score.

## Learning checkpoint

Send scores of 74 and 75 and explain why the Boolean changes. Inspect `/docs` to compare the request and response schemas. Explain why a client should not be trusted to supply its own pass result.

## How this fits into KnowledgeBridge

The cohort capstone uses a more complex response model to publish only six analytics fields. The same principle separates calculation internals from public API contracts.

## Evidence, limitations and publication

AI-assisted reconstruction based on concepts studied in the independent programme. This is not the original assessed source code. Review, run, explain and modify it independently before publication.

All records are synthetic examples. This independent initiative draws inspiration from Learn2Earn's AI Full-Stack Engineering curriculum; it is not an official Learn2Earn repository, product or endorsement. Automated tests verify code behavior, not personal mastery. Share assessment-derived content only where permitted.
