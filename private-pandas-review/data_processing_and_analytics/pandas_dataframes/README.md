# Structured Data Explorer

**Learn2Earn: AI Full-Stack Engineering Portfolio** · Private learning draft

## Why this project exists

Pandas introduces a different kind of data structure from a raw numerical array: rows and columns can carry meaningful labels. This private lab uses a small student table to explore those differences before integrating Pandas into an API.

## What I am learning

A Series is one-dimensional and has an index; a DataFrame is two-dimensional with row and column labels. Selecting `df["chemistry"]` returns a Series, whereas `df[["chemistry"]]` retains a DataFrame. The difference is visible in shape: `(3,)` means one dimension of length three, while `(3, 1)` means three rows and one column. `set_index("student")` moves the student identifiers into the row index.

## How the implementation works

`records()` creates three illustrative students with Chemistry, Mathematics and attendance values and indexes them by student ID. `explore(df)` selects the Chemistry column in both forms, reports their shapes and the full column list, and calculates the Chemistry mean as a Python float.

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
python -m data_processing_and_analytics.pandas_dataframes.main
python -m pytest data_processing_and_analytics/pandas_dataframes -q
```
The first command runs the demonstration directly; the second runs the focused test suite from the repository root.

## Example and expected behavior

| Student | Chemistry | Mathematics | Attendance |
|---|---:|---:|---:|
| A01 | 75 | 72 | 90 |
| A02 | 82 | 88 | 95 |
| A03 | 48 | 60 | 70 |

Series shape: `(3,)`; DataFrame shape: `(3, 1)`. Columns: `chemistry`, `mathematics`, `attendance`. Chemistry mean: `205 / 3`, approximately 68.33.

## How the tests establish confidence

Two tests verify the one- versus two-dimensional shapes and the Chemistry mean.

## Learning checkpoint

Select Mathematics with single and double brackets. Predict the result types, shape and `ndim` before printing them. Explain why a student identifier is not included in the numeric columns after `set_index`.

## How this fits into KnowledgeBridge

The student data engine uses the same kind of labeled table to calculate subject summaries and filter student records. Mastering the distinction between Series and DataFrame prevents mistakes later in the pipeline.

## Evidence, limitations and publication

AI-assisted practice implementation. Pandas mastery is not yet confirmed; keep this material private until the relevant assessments are passed and the implementation can be explained independently.

All records are synthetic examples. This independent initiative draws inspiration from Learn2Earn's AI Full-Stack Engineering curriculum; it is not an official Learn2Earn repository, product or endorsement. Automated tests verify code behavior, not personal mastery. Share assessment-derived content only where permitted.
