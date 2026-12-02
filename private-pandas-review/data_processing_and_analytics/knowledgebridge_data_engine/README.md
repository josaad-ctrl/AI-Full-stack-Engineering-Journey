# KnowledgeBridge Student Data Intelligence Engine

**Learn2Earn: AI Full-Stack Engineering Portfolio** · Private learning draft

## Why this project exists

The individual Pandas examples become more useful when they answer a single reporting question. This private capstone combines labeled records, subject-level averages and rule-based filtering into a compact student-data report.

## What I am learning

Pandas uses labeled columns to perform calculations without relying on column positions. Selecting just `chemistry` and `mathematics` keeps attendance out of the subject averages. A Boolean mask can identify records meeting specified conditions, and `.index.tolist()` exposes their identifiers rather than returning the entire DataFrame. This is descriptive analytics with fixed rules, not machine learning.

## How the implementation works

`records()` constructs three sample records, setting `student_id` as the index. `report(df)` selects the two score columns, calculates their means and rounds to two decimal places. It applies the same AND and OR thresholds explored in conditional filtering, and returns four fields: student count, subject averages, high performers and support candidates. Unlike the conditional-filtering lab, it does not implement score correction.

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
python -m data_processing_and_analytics.knowledgebridge_data_engine.main
python -m pytest data_processing_and_analytics/knowledgebridge_data_engine -q
```
The first command runs the demonstration directly; the second runs the focused test suite from the repository root.

## Example and expected behavior

The command-line demo returns the equivalent of:

```json
{
  "student_count": 3,
  "subject_averages": {"chemistry": 68.33, "mathematics": 73.33},
  "high_performers": ["A02"],
  "support_candidates": ["A03"]
}
```
All values are derived from three synthetic rows; no external CSV, database or student registry is connected.

## How the tests establish confidence

One test asserts the complete expected report dictionary, including both averages and both student-ID lists. The current test does not cover missing values, empty tables, unexpected columns or invalid dtypes.

## Learning checkpoint

Compute the two means manually, then explain why attendance is excluded. Change one threshold and predict which IDs change. Consider what validation would be necessary before accepting a real external dataset.

## How this fits into KnowledgeBridge

The private KnowledgeBridge preview copies this logic into `app/student_data.py` and exposes it through a new GET route. This is the next integration candidate only after Pandas mastery is demonstrated.

## Evidence, limitations and publication

AI-assisted practice implementation. Pandas mastery is not yet confirmed; keep this material private until the relevant assessments are passed and the implementation can be explained independently.

All records are synthetic examples. This independent initiative draws inspiration from Learn2Earn's AI Full-Stack Engineering curriculum; it is not an official Learn2Earn repository, product or endorsement. Automated tests verify code behavior, not personal mastery. Share assessment-derived content only where permitted.
