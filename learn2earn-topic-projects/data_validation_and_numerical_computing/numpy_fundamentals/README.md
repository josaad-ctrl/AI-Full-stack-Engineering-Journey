# Numerical Data Analysis

**Learn2Earn: AI Full-Stack Engineering Portfolio** · Independent engineering portfolio

## Why this project exists

A table of student scores is a natural way to learn numerical computing. Coming from a scientific background, the important idea here is not just obtaining an average, but understanding exactly which dimension is being reduced.

## What I am learning

NumPy arrays are multidimensional data structures. `shape` gives the length along each dimension, `ndim` counts dimensions and indexing starts at zero. In a score matrix, each row is a student and each column is a quiz. `axis=1` reduces the column dimension, leaving one mean per student; `axis=0` reduces the row dimension, leaving one mean per quiz. A 2×2 matrix is not the same as a one-dimensional array of length four.

## How the implementation works

`summarize(values)` converts input using `np.asarray`. It rejects inputs that are not two-dimensional or have no elements. It returns the shape, dimension count, first scalar (`a[0,0].item()`), student means and quiz means. `.tolist()` converts NumPy arrays to standard Python lists; `.item()` extracts a Python scalar. The function expects numerical input but does not explicitly validate every value or handle missing data.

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
python -m data_validation_and_numerical_computing.numpy_fundamentals.main
python -m pytest data_validation_and_numerical_computing/numpy_fundamentals -q
```
The first command runs the demonstration directly; the second runs the focused test suite from the repository root.

## Example and expected behavior

For `[[70, 80], [90, 100]]`:

| Student | Quiz 1 | Quiz 2 | Student mean |
|---|---:|---:|---:|
| 1 | 70 | 80 | 75 |
| 2 | 90 | 100 | 95 |
| Quiz mean | 80 | 90 | |

The result has shape `(2, 2)`, `ndim=2`, first value 70, student means `[75.0, 95.0]` and quiz means `[80.0, 90.0]`.

## How the tests establish confidence

Two tests verify both axis calculations, shape and dimensionality, and rejection of a one-dimensional input.

## Learning checkpoint

Use a non-square matrix with three students and two quizzes. Predict the shapes of `mean(axis=0)` and `mean(axis=1)` before running the code. Explain why `.ndim` is a property rather than a method.

## How this fits into KnowledgeBridge

This is the mathematical foundation of the cohort report. The next project adds threshold comparisons and per-quiz bonuses without looping over students.

## Evidence, limitations and publication

AI-assisted reconstruction based on concepts studied in the independent programme. This is not the original assessed source code. Review, run, explain and modify it independently before publication.

All records are synthetic examples. This independent initiative draws inspiration from Learn2Earn's AI Full-Stack Engineering curriculum; it is not an official Learn2Earn repository, product or endorsement. Automated tests verify code behavior, not personal mastery. Share assessment-derived content only where permitted.
