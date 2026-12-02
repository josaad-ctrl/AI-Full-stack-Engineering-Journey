# Structured Data Validation

**Learn2Earn: AI Full-Stack Engineering Portfolio** · Independent engineering portfolio

## Why this project exists

A score should not be accepted simply because it arrived in a Python dictionary. This lab focuses on defining what a valid student record looks like before that record is processed by an API or a calculation.

## What I am learning

Pydantic models describe data types and constraints. `BaseModel` supplies validation and serialization, while `Field` adds requirements beyond the type. An integer score is bounded from 0 to 100, and the student ID must contain at least one character. Required fields must be provided. Pydantic may coerce compatible input by default; this is not strict type-only validation and does not reject every whitespace-only ID.

## How the implementation works

The `Student` model has `student_id: str = Field(min_length=1)` and `score: int = Field(ge=0, le=100)`. Constructing a model validates the input and raises `ValidationError` on failure. `model_dump()` produces a Python dictionary for downstream use.

```python
Student(student_id="A01", score=82).model_dump()
```

## Project structure

| File | Responsibility |
|---|---|
| [`main.py`](main.py) | Implementation and functions or command-line demonstration |
| [`test_project.py`](test_project.py) | Automated checks for the implementation |
| `__init__.py` | Makes the folder importable as a Python package |
| [`../../requirements.txt`](../../requirements.txt) | Shared package dependencies |

## Running the project

From the repository root (not this individual folder), create and activate a virtual environment and install the shared requirements as described in the [repository guide](../../README.md). Then run:

```bash
python -m data_validation_and_numerical_computing.pydantic_validation.main
python -m pytest data_validation_and_numerical_computing/pydantic_validation -q
```
The first command runs the demonstration directly; the second runs the focused test suite from the repository root.

## Example and expected behavior

The demo prints `{'student_id': 'A01', 'score': 82}`. A score of 101 or a missing `student_id` raises a validation error instead of producing a valid model.

## How the tests establish confidence

Three tests cover a valid record, an out-of-range score and a missing required field. More edge cases, such as whitespace-only IDs and coercion rules, are not covered.

## Learning checkpoint

Try scores of 0, 100, -1 and 101. Inspect the error location for an omitted ID. Explain what the type annotation does and what the field constraints add.

## How this fits into KnowledgeBridge

This lab introduces the typed contracts used in the student API and the cohort analytics response. In a larger service, consistent validation keeps malformed inputs from flowing unnoticed into business logic.

## Evidence, limitations and publication

AI-assisted reconstruction based on concepts studied in the independent programme. This is not the original assessed source code. Review, run, explain and modify it independently before publication.

All records are synthetic examples. This independent initiative draws inspiration from Learn2Earn's AI Full-Stack Engineering curriculum; it is not an official Learn2Earn repository, product or endorsement. Automated tests verify code behavior, not personal mastery. Share assessment-derived content only where permitted.
