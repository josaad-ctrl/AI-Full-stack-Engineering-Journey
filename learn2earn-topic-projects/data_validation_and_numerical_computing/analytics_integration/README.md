# Analytics Service Integration

**Learn2Earn: AI Full-Stack Engineering Portfolio** · Independent engineering portfolio

## Why this project exists

This lab connects three previously separate skills: accepting HTTP requests, calculating numeric results and returning a structured public response. It is a small bridge between the NumPy scripts and the larger cohort analytics capstone.

## What I am learning

FastAPI provides the HTTP endpoint, NumPy performs the calculation, and Pydantic describes the expected output. Each tool has a distinct responsibility. A response schema is an agreement about field names and types; it does not prove that a mathematical calculation is correct. Tests need to check the values as well as the contract.

## How the implementation works

`Summary` defines `student_count`, `mean_score` and `pass_count`. The GET `/summary` handler creates the fixed array `[70, 80, 90]`, calculates its size, mean and number of values at least 75, then converts NumPy scalars to Python `int` and `float`. FastAPI validates and serializes the response using `response_model=Summary`. This is one fixed sample, not a dynamic cohort upload API.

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
python -m uvicorn data_validation_and_numerical_computing.analytics_integration.main:app --reload
python -m pytest data_validation_and_numerical_computing/analytics_integration -q
```
Open [Swagger UI](http://127.0.0.1:8000/docs) while Uvicorn is running. Use a second terminal with the same environment for tests, or stop the server first; only one local service should bind port 8000 at a time.

## Example and expected behavior

`GET /summary` returns:

```json
{"student_count":3,"mean_score":80.0,"pass_count":2}
```

## How the tests establish confidence

Two tests assert the exact summary response and the presence of the `Summary` schema in OpenAPI. They cover both calculation output and the documented contract.

## Learning checkpoint

Replace the array with `[50, 75, 100]` and predict the response before running tests. Explain why converting a NumPy scalar to a native Python type is useful at the JSON boundary.

## How this fits into KnowledgeBridge

The cohort capstone extends this pattern from a flat list of scores to a matrix, with separate student and quiz means, counts, and adjusted scores.

## Evidence, limitations and publication

AI-assisted reconstruction based on concepts studied in the independent programme. This is not the original assessed source code. Review, run, explain and modify it independently before publication.

All records are synthetic examples. This independent initiative draws inspiration from Learn2Earn's AI Full-Stack Engineering curriculum; it is not an official Learn2Earn repository, product or endorsement. Automated tests verify code behavior, not personal mastery. Share assessment-derived content only where permitted.
