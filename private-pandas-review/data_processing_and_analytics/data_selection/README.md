# Data Selection Engine

**Learn2Earn: AI Full-Stack Engineering Portfolio** · Private learning draft

## Why this project exists

A student record can be located by its identity or by its position in a table. This lab compares the two ways of selecting data and demonstrates how an apparently small syntax difference changes the result.

## What I am learning

`.loc` selects by labels; `.iloc` selects by integer positions. On the ordered unique index in this example, a `.loc` slice includes its end label; an `.iloc` slice excludes its stop position, just like a Python slice. Selecting rows and columns with lists or slices keeps a DataFrame; selecting one row label and one column label produces a scalar.

## How the implementation works

`records()` constructs a two-column DataFrame indexed A01–A03. `by_label(df)` uses `df.loc["A01":"A02", ["chemistry", "mathematics"]]`. `by_position(df)` uses `df.iloc[0:2, 0:2]`. The same two rows and two columns are selected by two different indexing systems. No attendance column is present in this lab.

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
python -m data_processing_and_analytics.data_selection.main
python -m pytest data_processing_and_analytics/data_selection -q
```
The first command runs the demonstration directly; the second runs the focused test suite from the repository root.

## Example and expected behavior

Both selections return:

| Index | Chemistry | Mathematics |
|---|---:|---:|
| A01 | 75 | 72 |
| A02 | 82 | 88 |

Shape: `(2, 2)`. Selecting `records().loc["A03", "chemistry"]` returns the scalar 48.

## How the tests establish confidence

Two tests confirm that the selection methods return equal DataFrames of shape `(2, 2)` and that a single-cell selection returns 48.

## Learning checkpoint

Select A02 and A03 using both methods. Predict the shape of `df.iloc[:, 1]` versus `df.iloc[:, 1:2]`. Explain why a label should be quoted when it is a string.

## How this fits into KnowledgeBridge

The next lab combines label-based column selection with Boolean row masks. This is an essential building block for writing readable academic-data queries.

## Evidence, limitations and publication

AI-assisted practice implementation. Pandas mastery is not yet confirmed; keep this material private until the relevant assessments are passed and the implementation can be explained independently.

All records are synthetic examples. This independent initiative draws inspiration from Learn2Earn's AI Full-Stack Engineering curriculum; it is not an official Learn2Earn repository, product or endorsement. Automated tests verify code behavior, not personal mastery. Share assessment-derived content only where permitted.
