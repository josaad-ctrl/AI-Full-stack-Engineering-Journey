# Verification and test results

The purpose of testing in this portfolio is to verify the behavior of an implementation, not merely whether its code can be imported. Tests check expected results, error cases, output contracts and integration between services. They are also a useful way to understand what the code actually promises.

## Verification run

All four existing suites were rerun after the Markdown rewrite using Python 3.13.5 and the existing installed dependencies in the build environment. From each package root, the command was `python -m pytest -q`.

| Package | Passed | Failed |
|---|---:|---:|
| Topic-based backend and numerical projects | 42 | 0 |
| KnowledgeBridge cumulative backend | 6 | 0 |
| Private Pandas projects | 8 | 0 |
| Private cumulative Pandas preview | 7 | 0 |
| **Total** | **63** | **0** |

The total counts executed tests across four packages, including repeated coverage of the same resource and analytics functionality in the cumulative versions. It does not mean that 63 distinct competencies have been mastered.

## Reproduce the results

Open the desired package root, create and activate a virtual environment, install that package's `requirements.txt` and run `python -m pytest -q`. For example:

```bash
cd learn2earn-topic-projects
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
```

Each topic README provides a focused test command and explains the behavior tested. API tests call FastAPI's `TestClient` directly. The NumPy and Pandas tests call calculation functions and compare their results with expected values. Tests for the resource store restore state between API tests where applicable.

## What this proves, and what it does not

The checks establish the behavior of these implementations for the specific scenarios covered. They do not prove production readiness, performance under load, security, external deployment, or independent learner mastery. A fresh dependency installation was not tested. The previous independent practical assessment result of 100% (11/11 checks) for the recovered cohort API is separate from these portfolio tests. The additional implementations and tests were AI-assisted and require personal review. Pandas remains private until the relevant mastery assessments are satisfied.
