# Learn2Earn: AI Full-Stack Engineering Portfolio

> A Learn2Earn-inspired independent AI Full-Stack Engineering initiative. Learn the concept, build the implementation, test the behavior, then connect it to something larger.

## The story behind this repository

I began my Learn2Earn AI Full-Stack Engineering journey in July 2026. This independent learning initiative grew out of that journey. Rather than treating each topic as something to memorize and move past, I want to understand how it works, implement it, test it and connect it to a larger system.

KnowledgeBridge, a learning-resource and student-analytics application, gives these otherwise separate technical concepts a shared purpose. A resource API teaches me how to communicate with clients; a validation model teaches me how to protect a data contract; an analytics service shows how numerical results can become useful responses. As I progress, the goal is to assemble these capabilities into a more complete AI full-stack application.

## How the learning is structured

There are three levels. **Focused topic projects** isolate one technical idea. **Integrated projects** bring several related ideas together into a functional service or reporting engine. **The cumulative application** combines the integrated services into KnowledgeBridge. Public-facing names describe the technologies and problems, not academic timetable labels. Detailed academic records remain separate.

```mermaid
flowchart TD
    A[HTTP and REST] --> B[FastAPI routing and parameters]
    B --> C[Learning Resource API]
    D[Pydantic validation] --> E[Request and response models]
    F[NumPy arrays and axes] --> G[Vectorized calculations]
    E --> H[Analytics integration]
    G --> H
    H --> I[Assessment and Analytics API]
    C --> J[KnowledgeBridge cumulative backend]
    I --> J
    K[Pandas practice - private] -. mastery and review .-> J
```

## Technical learning path

### Backend API Engineering

This domain starts with the structure of an HTTP message and the meaning of a resource. The first lab constructs HTTP text and bytes directly. The resource-management lab implements a Python-only resource lifecycle. FastAPI then turns functions into actual endpoints, and separate labs explore parameters and errors. The Learning Resource API combines these ideas into a working in-memory service with list, count, retrieve and create operations.

### Data Validation and Numerical Computing

The second domain builds on the API foundation. Pydantic models define the shape and constraints of records. Request/response models distinguish input from output. NumPy introduces array dimensions, axis reductions, broadcasting and Boolean masks. An integration lab combines these ideas in a small endpoint, and the Assessment API uses them to report metrics for a four-student, three-quiz cohort.

### Data Processing and Analytics (Pandas)

Pandas work is included in a separate private practice package, not in this public-candidate repository. It covers Series, DataFrames, labeled and positional selection, Boolean filtering and an integrated reporting engine. Mastery is not yet confirmed. The cumulative Pandas preview is also private.

## Project directory and evidence

| Project | Evidence status |
|---|---|
| [HTTP Communication Lab](backend_api_engineering/http_communication/README.md) | Reconstruction / review required |
| [RESTful Resource Management](backend_api_engineering/restful_resource_management/README.md) | Reconstruction / review required |
| [FastAPI Service Development](backend_api_engineering/fastapi_development/README.md) | Reconstruction / review required |
| [API Parameter Handling](backend_api_engineering/api_parameter_handling/README.md) | Reconstruction / review required |
| [API Error Handling](backend_api_engineering/api_error_handling/README.md) | Reconstruction / review required |
| [KnowledgeBridge Learning Resource API](backend_api_engineering/knowledgebridge_resource_api/README.md) | Reconstruction / review required |
| [Structured Data Validation](data_validation_and_numerical_computing/pydantic_validation/README.md) | Reconstruction / review required |
| [API Request & Response Modelling](data_validation_and_numerical_computing/api_request_response_models/README.md) | Reconstruction / review required |
| [Numerical Data Analysis](data_validation_and_numerical_computing/numpy_fundamentals/README.md) | Reconstruction / review required |
| [Vectorized Computing Engine](data_validation_and_numerical_computing/vectorized_computing/README.md) | Reconstruction / review required |
| [Analytics Service Integration](data_validation_and_numerical_computing/analytics_integration/README.md) | Reconstruction / review required |
| [KnowledgeBridge Assessment & Analytics API](data_validation_and_numerical_computing/knowledgebridge_assessment_api/README.md) | Recovered implementation |

Each linked README explains the problem, concepts, implementation, sample behavior, tests, a learning checkpoint and how it connects to the wider application. `main.py` contains the implementation; `test_project.py` contains the automated checks. Python package directories use underscores to make imports straightforward.

## Getting started on Ubuntu

Use Python 3 and open a terminal in this repository's root folder. The supplied requirements pin the versions used in the build environment (Python 3.13). A virtual environment isolates this project's libraries from other projects.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
```

If `venv` is missing on Ubuntu, install the matching Python venv package first. The test command runs this repository's suite; a focused command is provided in every project README. For an API lab, start its Uvicorn command and open `/docs` at `http://127.0.0.1:8000` to explore the endpoint. For a computation lab, run its Python module and inspect the printed results. Stop an API server with Ctrl+C before launching another one on the same port.

## What counts as progress

My independent programme uses a minimum 80% mastery threshold. A successful test run tells me that the implementation behaves as expected for the cases tested, not that I can explain or reproduce it myself. Before considering a reference implementation portfolio-ready, I need to explain the logic, reproduce the important behavior without blindly copying, modify it intentionally and demonstrate the relevant mastery assessment. New projects should include documentation and tests; planned topics should not be presented as completed work.

## Attribution, scope and sharing

The cohort analytics implementation is recovered from the completed independent practical submission. The resource-counting function is recovered from an earlier submission; the surrounding resource application and the other focused projects are AI-assisted reconstructions. The new tests and documentation are not additional assessed submissions. Review and understand the code independently before public presentation.

This is a personal initiative inspired by Learn2Earn, not an official Learn2Earn product or assessment. The data is synthetic. Only publish assessment-derived materials where sharing is permitted, and settle licensing before releasing code. No live GitHub changes are made by this package.
