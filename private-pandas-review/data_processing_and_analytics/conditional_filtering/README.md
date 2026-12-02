# Conditional Data Filtering

**Learn2Earn: AI Full-Stack Engineering Portfolio** · Private learning draft

## Why this project exists

A useful student-data tool should answer meaningful questions: who meets a performance threshold, and who might need academic support? This lab turns those questions into Boolean expressions instead of manually inspecting each row.

## What I am learning

A comparison such as `df["chemistry"] >= 70` produces a one-dimensional Boolean Series aligned to the DataFrame index. Use elementwise `&` (AND) and `|` (OR) with parentheses, not Python's scalar `and` or `or`, to combine Series comparisons. `.loc[mask, columns]` selects matching rows and specified columns. Assigning a new value to an existing cell changes the data, not the DataFrame's shape.

## How the implementation works

`high_performers` selects students with Chemistry at least 70 and Mathematics at least 80. `needs_support` selects students with Chemistry below 50 or attendance below 80 and returns only the attendance column. `correct_score` validates the student ID and score range, copies the DataFrame and assigns the new Chemistry value with `.loc`; the original is not modified.

```python
df.loc[(df["chemistry"] >= 70) & (df["mathematics"] >= 80)]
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
python -m data_processing_and_analytics.conditional_filtering.main
python -m pytest data_processing_and_analytics/conditional_filtering -q
```
The first command runs the demonstration directly; the second runs the focused test suite from the repository root.

## Example and expected behavior

Using the three sample records, A02 meets both high-performance criteria, while A03 meets the support condition. Correcting A03 from 48 to 58 leaves the shape unchanged; it also leaves the original record at 48. A03 still meets the support rule because attendance is 70.

## How the tests establish confidence

Three tests check the AND filter, the OR filter and the corrected copy, including unchanged shape and preservation of the original score.

## Learning checkpoint

Write out the three True/False values for each condition before combining them. Change A03's score and predict whether the student still needs support. Explain the difference between modifying an existing cell and selecting a subset of rows.

## How this fits into KnowledgeBridge

The integrated Pandas reporting engine uses these filtering rules to return lists of student IDs for further review. The rules are illustrative thresholds, not real educational diagnoses or decisions.

## Evidence, limitations and publication

AI-assisted practice implementation. Pandas mastery is not yet confirmed; keep this material private until the relevant assessments are passed and the implementation can be explained independently.

All records are synthetic examples. This independent initiative draws inspiration from Learn2Earn's AI Full-Stack Engineering curriculum; it is not an official Learn2Earn repository, product or endorsement. Automated tests verify code behavior, not personal mastery. Share assessment-derived content only where permitted.
