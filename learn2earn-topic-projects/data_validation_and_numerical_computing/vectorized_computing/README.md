# Vectorized Computing Engine

**Learn2Earn: AI Full-Stack Engineering Portfolio** · Independent engineering portfolio

## Why this project exists

Once a score matrix is available, repeating the same calculation for each student using manual loops is not always necessary. This lab uses NumPy operations to apply rules across entire arrays.

## What I am learning

Vectorization expresses operations on arrays instead of explicit Python element-by-element loops. Broadcasting allows compatible shapes to participate in an operation: a `(2, 2)` score matrix and a `(2,)` bonus vector align on the trailing dimension, so each row receives the same per-quiz bonus. A Boolean comparison produces a mask of True/False values; summing that mask counts True values.

## How the implementation works

`analyze(values, bonus, pass_mark=75)` converts both inputs to arrays and rejects an empty or non-2D score matrix or a bonus vector whose shape is not `(number_of_quizzes,)`. It computes `(scores + bonus).tolist()` and `(scores >= pass_mark).sum(axis=1).tolist()`. Pass counts use the original marks, not the bonus-adjusted marks. There is no clipping to 100; that would be an additional business rule.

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
python -m data_validation_and_numerical_computing.vectorized_computing.main
python -m pytest data_validation_and_numerical_computing/vectorized_computing -q
```
The first command runs the demonstration directly; the second runs the focused test suite from the repository root.

## Example and expected behavior

```python
scores = [[70, 80], [90, 60]]
bonus = [2, 3]
```
Adjusted scores are `[[72, 83], [92, 63]]`. With a pass mark of 75, the original Boolean mask is `[[False, True], [True, False]]`, so the per-student counts are `[1, 1]`.

## How the tests establish confidence

Two tests verify the adjusted scores and pass counts, and that a bonus vector with the wrong length raises `ValueError`. They do not benchmark performance or validate all grade ranges.

## Learning checkpoint

Change the pass mark to 80 and calculate the counts by hand. Predict what happens if a bonus makes a failing score pass, then explain why the current rule still counts the original score.

## How this fits into KnowledgeBridge

The cohort analytics API uses the same operations for four students and three quizzes, with its public response model converting the results into an API contract.

## Evidence, limitations and publication

AI-assisted reconstruction based on concepts studied in the independent programme. This is not the original assessed source code. Review, run, explain and modify it independently before publication.

All records are synthetic examples. This independent initiative draws inspiration from Learn2Earn's AI Full-Stack Engineering curriculum; it is not an official Learn2Earn repository, product or endorsement. Automated tests verify code behavior, not personal mastery. Share assessment-derived content only where permitted.
