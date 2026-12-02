# Learn2Earn: AI Full-Stack Engineering Portfolio | Private Pandas Practice

> A Learn2Earn-inspired independent AI Full-Stack Engineering initiative. Learn the concept, build the implementation, test the behavior, then connect it to something larger.

## The story behind this repository

This is my private practice area for the Pandas portion of Learn2Earn: AI Full-Stack Engineering Portfolio. It extends the numerical-computing work into labeled tabular data. I am learning how to read, select and transform records accurately before exposing them through an API. These are AI-assisted reference implementations to study, not a claim that I have mastered Pandas or authored the code independently.

## How the learning is structured

There are three levels. **Focused topic projects** isolate one technical idea. **Integrated projects** bring several related ideas together into a functional service or reporting engine. **The cumulative application** combines the integrated services into KnowledgeBridge. Public-facing names describe the technologies and problems, not academic timetable labels. Detailed academic records remain separate.

```mermaid
flowchart LR
    A[Series and DataFrames] --> B[Label and position selection]
    B --> C[Boolean filtering and assignment]
    C --> D[Student data report]
    D --> E[Private API preview]
```

## Technical learning path

### Data Processing and Analytics

The Structured Data Explorer shows why a Series and a single-column DataFrame have different shapes. The Data Selection Engine uses `.loc` and `.iloc` to reach the same records through labels and positions. Conditional Data Filtering combines Boolean masks and demonstrates a safe copy before correcting a score. The Student Data Intelligence Engine combines labeled columns, subject averages and filtering rules into a report. A separate cumulative preview exposes the report through FastAPI. All records are illustrative.

## Project directory and evidence

| Project | Evidence status |
|---|---|
| [Structured Data Explorer](data_processing_and_analytics/pandas_dataframes/README.md) | Private practice |
| [Data Selection Engine](data_processing_and_analytics/data_selection/README.md) | Private practice |
| [Conditional Data Filtering](data_processing_and_analytics/conditional_filtering/README.md) | Private practice |
| [KnowledgeBridge Student Data Intelligence Engine](data_processing_and_analytics/knowledgebridge_data_engine/README.md) | Private practice |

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

Keep this repository private. The Pandas code, capstone and tests are new AI-assisted practice material; the relevant mastery assessments remain pending.

This is a personal initiative inspired by Learn2Earn, not an official Learn2Earn product or assessment. The data is synthetic. Only publish assessment-derived materials where sharing is permitted, and settle licensing before releasing code. No live GitHub changes are made by this package.
