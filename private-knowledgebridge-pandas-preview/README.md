# KnowledgeBridge AI | Private Pandas Integration Preview

**Learn2Earn: AI Full-Stack Engineering Portfolio** · Cumulative engineering application

## Why I am building KnowledgeBridge

Learning an API framework, a validation library and a numerical library separately is useful, but the bigger challenge is understanding how to assemble them into a system. KnowledgeBridge gives my Learn2Earn-inspired independent learning journey a consistent application domain: educational resources and student assessment analytics.

The current version is a local backend prototype. The name expresses the long-term ambition to incorporate AI; **there is no implemented AI model, frontend, database, authentication or production deployment**. All records are synthetic and in-memory, and the services do not yet share a persistent data model. This is not an official Learn2Earn product.

## Architecture and responsibilities

```mermaid
flowchart TD
    C[HTTP client or Swagger UI] --> A[FastAPI application]
    A --> R[Resource routes]
    A --> S[Cohort analytics route]
    R --> D[In-memory resource dictionary]
    R --> V[Pydantic resource schemas]
    S --> N[NumPy matrix and calculations]
    S --> M[Pydantic public cohort schema]
    P[Pandas report] --> A
```

`app/main.py` creates a FastAPI application and collects the `APIRoute` objects from the resource and assessment services into routers with `include_router`. This brings both APIs under one server and one generated OpenAPI document. It is a simple composition approach for this prototype, not a mature layered architecture. The copied service files remain independently readable.

| File | Responsibility |
|---|---|
| `app/main.py` | Application entry point and route composition. |
| `app/resource_api.py` | In-memory resources, input/output schemas, list, count, retrieval and creation. |
| `app/assessment_api.py` | Fixed score matrix, NumPy calculations and typed public analytics response. |
| `app/student_data.py` | Creates labeled sample records and produces a Pandas report. |
| `tests/test_integration.py` | Verifies the services work through the combined application. |
| `requirements.txt` | Pinned Python dependencies. |
| `pytest.ini` | Test discovery and import path configuration. |

## How the components work

### Resource management

A request such as `GET /api/v1/resources?subject=chemistry` is routed to the listing function. It filters records case-insensitively and returns the public resource schema. A POST validates title and subject, assigns a new ID and adds the record to the dictionary. A missing ID returns 404. The `count` route precedes the parameterized ID route and counts all or matching records. The initial store contains two resources; state disappears when the process restarts. No update/delete or persistent database is implemented in this service.

### Assessment and numerical analytics

The cohort endpoint returns a report for four students and three quizzes. NumPy reduces the matrix along `axis=1` to calculate student averages and along `axis=0` to calculate quiz averages. A Boolean mask counts original scores of at least 75; broadcasting applies the quiz bonuses `[1, 0, 4]` across each row. Pydantic declares the six public fields. The internal example note is not returned. This report uses fixed data rather than an uploaded dataset.

### Student data intelligence (private preview)

`student_data.py` creates a DataFrame of three sample students indexed by `student_id`. `report()` calculates Chemistry and Mathematics means and applies two Boolean rules: high performers need Chemistry ≥70 and Mathematics ≥80; support candidates have Chemistry <50 or attendance <80. The API adds `/api/v1/analytics/student-records` and returns the report as JSON. The result has 3 students, subject means 68.33 and 73.33, high performer A02 and support candidate A03. These are fixed demonstration rules, not predictive AI or real student decisions. The Pandas cohort and the NumPy cohort are distinct illustrative datasets, not a joined dataset.

## API reference

| Method | Path | What it does |
|---|---|---|
| GET | `/health` | Returns `{"status":"ok"}` |
| GET | `/api/v1/resources` | Lists resources; optional `subject`, `limit` |
| POST | `/api/v1/resources` | Creates a resource from title and subject; HTTP 201 |
| GET | `/api/v1/resources/count` | Returns count; optional `subject` |
| GET | `/api/v1/resources/{resource_id}` | Retrieves one resource or returns 404 |
| GET | `/api/v1/analytics/cohort` | Returns six typed cohort metrics |
| GET | `/api/v1/analytics/student-records` | Pandas report with subject means and student ID filters |

## Run the application locally

From this folder, create a virtual environment and install the pinned dependencies. Run tests before starting the server.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
```

```bash
python -m uvicorn app.main:app --reload
```

Open [Swagger UI](http://127.0.0.1:8000/docs) to inspect the routes and send requests. The API schema is available at `/openapi.json`. Stop the server using Ctrl+C. Do not expose this development server as a public service.

## Example workflow

```bash
curl http://127.0.0.1:8000/health
curl 'http://127.0.0.1:8000/api/v1/resources/count?subject=chemistry'
curl -X POST http://127.0.0.1:8000/api/v1/resources \
  -H 'Content-Type: application/json' -d '{"title":"Cells","subject":"Biology"}'
curl http://127.0.0.1:8000/api/v1/analytics/cohort
```

On a fresh process the Chemistry count is 1, creation returns ID 3, and the cohort report contains student means `[84.33, 74.67, 87.0, 72.67]` and passing counts `[2, 2, 3, 1]`. The complete score and response examples are in the topic repository's capstone README.

## Testing and engineering decisions

The integration suite contains seven tests: health, subject counting, resource creation and retrieval, missing resources, cohort response contents and OpenAPI route composition, plus a check of the Pandas endpoint. The resource fixture restores the dictionary between tests. Tests use FastAPI's `TestClient`, so a live server is unnecessary for the suite. These tests do not establish load handling, security, database reliability or production readiness.

## Where this is going

Future additions depend on demonstrated learning and review, rather than the desire to make the repository look bigger. Potential next stages are persistent storage, richer data validation, machine learning and AI integration, then a frontend. These are intentions, not delivered features. A future design should also account for authorization, data privacy, error handling and more comprehensive testing before real student records are accepted.

## Evidence and publication

The resource-counting logic was recovered from an independent assessment; its surrounding API is AI-assisted reconstruction. The original cohort calculation was recovered from the completed practical submission. This cumulative composition and its tests are new AI-assisted work and were not themselves graded. Pandas remains unmastered practice. Keep this entire preview private. Passing automated tests does not establish personal mastery. No live account or repository has been modified.
