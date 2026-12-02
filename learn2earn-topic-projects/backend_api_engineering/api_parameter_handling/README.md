# API Parameter Handling

**Learn2Earn: AI Full-Stack Engineering Portfolio** · Independent engineering portfolio

## Why this project exists

A useful resource service must do more than return everything. This lab explores how a client asks for one record or narrows a collection, and how a framework turns URL values into Python arguments.

## What I am learning

A path parameter is part of the resource URL, such as `/resources/2`. A query parameter appears after `?`, such as `?subject=chemistry&limit=1`, and commonly controls filtering, sorting or pagination. `resource_id: int` instructs FastAPI to parse an integer; `Query(10, ge=1, le=100)` supplies a default and constrains the permitted range. Filtering is case-insensitive here because `casefold()` is applied to both subject strings.

## How the implementation works

The `records` list contains Chemistry and Mathematics entries. `list_resources` first keeps records whose subject matches (or all records when `subject is None`), then slices to `limit`. `get_resource` loops over records to find a matching ID and raises a 404 if no record exists. This is in-memory filtering, not SQL, and `limit` is not full pagination.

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
python -m uvicorn backend_api_engineering.api_parameter_handling.main:app --reload
python -m pytest backend_api_engineering/api_parameter_handling -q
```
Open [Swagger UI](http://127.0.0.1:8000/docs) while Uvicorn is running. Use a second terminal with the same environment for tests, or stop the server first; only one local service should bind port 8000 at a time.

## Example and expected behavior

| Request | Expected result |
|---|---|
| `GET /resources/2` | `{"id":2,"subject":"Mathematics"}` |
| `GET /resources?subject=chemistry` | `[{"id":1,"subject":"Chemistry"}]` |
| `GET /resources?limit=0` | HTTP 422 |
| `GET /resources/99` | HTTP 404 |

## How the tests establish confidence

Three tests check ID selection, case-insensitive query filtering and rejection of an out-of-range limit. Missing-record handling exists in the code but is not a separate test in this lab.

## Learning checkpoint

Predict the response to `?subject=Physics`, `?limit=1` and `/resources/abc`. Explain why an absent resource and an invalid ID type should be treated differently.

## How this fits into KnowledgeBridge

The integrated Learning Resource API uses these same parameter patterns for listing, retrieving and counting learning materials.

## Evidence, limitations and publication

AI-assisted reconstruction based on concepts studied in the independent programme. This is not the original assessed source code. Review, run, explain and modify it independently before publication.

All records are synthetic examples. This independent initiative draws inspiration from Learn2Earn's AI Full-Stack Engineering curriculum; it is not an official Learn2Earn repository, product or endorsement. Automated tests verify code behavior, not personal mastery. Share assessment-derived content only where permitted.
