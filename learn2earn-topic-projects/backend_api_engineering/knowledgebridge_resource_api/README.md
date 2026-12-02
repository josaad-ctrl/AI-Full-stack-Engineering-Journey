# KnowledgeBridge Learning Resource API

**Learn2Earn: AI Full-Stack Engineering Portfolio** · Independent engineering portfolio

## Why this project exists

This is where the separate HTTP, REST, routing, parameter and error-handling ideas come together. The scenario is a small learning platform that needs to organize educational materials by subject, expose them to clients and report how many are available.

## What I am learning

The API uses a collection URL for listing and creating resources, a path parameter for retrieving a single resource and query parameters for subject filtering. Pydantic separates the creation payload (`ResourceInput`) from the returned resource (`Resource`, which includes an ID). A dictionary is used as a temporary store. No database, authentication or full CRUD is implemented; update and delete are only present in the earlier standalone resource-store lab.

## How the implementation works

1. The store begins with two illustrative resources: Introductory Chemistry and Algebra Basics.
2. Listing applies an optional case-insensitive subject filter and a bounded `limit` (default 100).
3. The recovered `count_resources` function returns the total when no subject is provided. Otherwise, it counts matching records using a generator and `casefold()`.
4. The count route is declared before the dynamic `/{resource_id}` route so the literal word `count` is matched correctly.
5. Retrieval checks for an ID and raises 404 when absent. Creation validates the payload, chooses the next ID using `max(resources, default=0) + 1`, stores the resource and returns 201.

```python
total = sum(1 for resource in resources.values()
            if (val := resource.get("subject")) and val.casefold() == target)
```
The assignment expression `:=` captures the subject while evaluating the condition.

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
python -m uvicorn backend_api_engineering.knowledgebridge_resource_api.main:app --reload
python -m pytest backend_api_engineering/knowledgebridge_resource_api -q
```
Open [Swagger UI](http://127.0.0.1:8000/docs) while Uvicorn is running. Use a second terminal with the same environment for tests, or stop the server first; only one local service should bind port 8000 at a time.

## Example and expected behavior

| Method and path | Behavior |
|---|---|
| `GET /health` | Health status |
| `GET /api/v1/resources` | List; optional `subject` and `limit` |
| `GET /api/v1/resources/count` | Count; optional `subject` |
| `GET /api/v1/resources/{resource_id}` | Get one or return 404 |
| `POST /api/v1/resources` | Validate and create; returns 201 |

```bash
curl 'http://127.0.0.1:8000/api/v1/resources/count?subject=chemistry'
curl -X POST http://127.0.0.1:8000/api/v1/resources \
  -H 'Content-Type: application/json' -d '{"title":"Cells","subject":"Biology"}'
```
On a fresh process the count is 1 and the first created resource receives ID 3.

## How the tests establish confidence

Six tests cover health, listing the initial two records, case-insensitive counting, missing IDs, creation followed by retrieval, and invalid payloads. A fixture restores the dictionary after each test so one test does not contaminate another.

## Learning checkpoint

Explain why the count route must be registered before the ID route. Add a new subject, verify its count and then restart the server to observe the limitation of in-memory state.

## How this fits into KnowledgeBridge

This is the resource-management component of the cumulative KnowledgeBridge backend. The integration copies this module into `app/resource_api.py`; future persistence and additional resource operations remain separate development tasks.

## Evidence, limitations and publication

Partially reconstructed from the original independent resource-counting submission. Other routes, documentation and portfolio tests are AI-assisted and require independent review.

All records are synthetic examples. This independent initiative draws inspiration from Learn2Earn's AI Full-Stack Engineering curriculum; it is not an official Learn2Earn repository, product or endorsement. Automated tests verify code behavior, not personal mastery. Share assessment-derived content only where permitted.
