# API Error Handling

**Learn2Earn: AI Full-Stack Engineering Portfolio** · Independent engineering portfolio

## Why this project exists

A backend needs predictable failure behavior just as much as a successful response. This small service explores how an API communicates missing resources, conflicts and invalid input without pretending to be a complete resource database.

## What I am learning

A status code communicates the result of a request. HTTP 404 indicates that the requested resource was not found; 409 represents a conflict with current state; 422 is used by FastAPI here when incoming path data fails validation. HTTP 201 indicates creation. `HTTPException` stops the handler and lets FastAPI construct the error response. Expected client mistakes should not be confused with unexpected server failures (5xx).

## How the implementation works

The GET handler treats ID 1 as the only existing resource. Other integer IDs raise `HTTPException(404, "Resource not found")`. The POST handler treats ID 1 as a conflict and raises 409; another integer returns its ID with 201. FastAPI rejects a non-integer path parameter before either handler runs. The successful POST is a demonstration of a response, not persistent creation; a later GET for that ID still returns 404.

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
python -m uvicorn backend_api_engineering.api_error_handling.main:app --reload
python -m pytest backend_api_engineering/api_error_handling -q
```
Open [Swagger UI](http://127.0.0.1:8000/docs) while Uvicorn is running. Use a second terminal with the same environment for tests, or stop the server first; only one local service should bind port 8000 at a time.

## Example and expected behavior

| Request | Result |
|---|---|
| `GET /resources/1` | 200, `{"id":1}` |
| `GET /resources/2` | 404, `{"detail":"Resource not found"}` |
| `POST /resources/1` | 409, `{"detail":"Resource already exists"}` |
| `GET /resources/no` | 422, validation error |
| `POST /resources/2` | 201, `{"id":2}` (not stored) |

## How the tests establish confidence

Three tests check the 404, 409 and 422 cases. They verify status codes rather than a complete error schema or persistence.

## Learning checkpoint

Explain the difference between `/resources/no` and `/resources/2`. Write a test for POST to ID 2, then explain why that test alone does not demonstrate real resource creation.

## How this fits into KnowledgeBridge

The Learning Resource API carries forward the 404 and validation behavior, while adding real in-memory creation. It does not implement the conflict route in this lab.

## Evidence, limitations and publication

AI-assisted reconstruction based on concepts studied in the independent programme. This is not the original assessed source code. Review, run, explain and modify it independently before publication.

All records are synthetic examples. This independent initiative draws inspiration from Learn2Earn's AI Full-Stack Engineering curriculum; it is not an official Learn2Earn repository, product or endorsement. Automated tests verify code behavior, not personal mastery. Share assessment-derived content only where permitted.
