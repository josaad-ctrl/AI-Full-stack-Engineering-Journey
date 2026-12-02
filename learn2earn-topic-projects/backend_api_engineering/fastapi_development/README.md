# FastAPI Service Development

**Learn2Earn: AI Full-Stack Engineering Portfolio** · Independent engineering portfolio

## Why this project exists

After understanding messages and resources, the next step is to serve real HTTP endpoints. This deliberately small FastAPI service lets me see how a Python function becomes a route and how its return value becomes JSON.

## What I am learning

An API endpoint pairs an HTTP method with a URL path. A route decorator registers the function that handles requests. FastAPI is an ASGI web framework; Uvicorn runs the application server. OpenAPI describes the API in a machine-readable schema and Swagger UI provides an interactive browser interface. A successful HTTP response is different from a successful Python import.

## How the implementation works

`app = FastAPI(title="Learning Service")` constructs the application. `@app.get("/health")` maps a GET request to `health`, which returns a dictionary. The `/api/v1/subjects` route returns a list of two subject names. FastAPI serializes both values into JSON. There is no database or external request here.

```python
@app.get("/health")
def health():
    return {"status": "ok"}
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
python -m uvicorn backend_api_engineering.fastapi_development.main:app --reload
python -m pytest backend_api_engineering/fastapi_development -q
```
Open [Swagger UI](http://127.0.0.1:8000/docs) while Uvicorn is running. Use a second terminal with the same environment for tests, or stop the server first; only one local service should bind port 8000 at a time.

## Example and expected behavior

| Request | Response |
|---|---|
| `GET /health` | `{"status":"ok"}` |
| `GET /api/v1/subjects` | `["Chemistry","Mathematics"]` |
| `GET /openapi.json` | Generated API schema |

Use `curl http://127.0.0.1:8000/health` after starting the server.

## How the tests establish confidence

Three tests use FastAPI's `TestClient` to check the health response, subject list and OpenAPI endpoint. The test client calls the application in process; the tests do not require a running Uvicorn server.

## Learning checkpoint

Add another subject to the returned list and update the corresponding test. Explain the relationship between the decorator, the handler, the response and the HTTP server.

## How this fits into KnowledgeBridge

The two small endpoints establish the pattern reused by the resource and analytics APIs. The version prefix in `/api/v1/subjects` also introduces the idea of versioned API contracts.

## Evidence, limitations and publication

AI-assisted reconstruction based on concepts studied in the independent programme. This is not the original assessed source code. Review, run, explain and modify it independently before publication.

All records are synthetic examples. This independent initiative draws inspiration from Learn2Earn's AI Full-Stack Engineering curriculum; it is not an official Learn2Earn repository, product or endorsement. Automated tests verify code behavior, not personal mastery. Share assessment-derived content only where permitted.
