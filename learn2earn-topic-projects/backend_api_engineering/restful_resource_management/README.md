# RESTful Resource Management

**Learn2Earn: AI Full-Stack Engineering Portfolio** · Independent engineering portfolio

## Why this project exists

A learning platform needs a way to represent resources such as Chemistry notes. This lab isolates the resource lifecycle from the web layer, so I can focus on identity, state and the operations that a REST API may expose.

## What I am learning

REST is an architectural style, not a Python library or another name for HTTP. Resources are identified through stable identifiers and can be represented in formats such as JSON. The usual HTTP mapping is GET for reading, POST for creating, PUT for replacing and DELETE for removing; this module only implements the underlying Python operations, not HTTP routes. REST has further constraints (including stateless client-server communication) that this small store does not attempt to demonstrate in full.

## How the implementation works

`ResourceStore` owns a dictionary `items` and a monotonically increasing `next_id`. `create` rejects blank titles, assigns an identifier and returns a copy of the stored record. `get` returns a copy so callers cannot directly mutate the stored dictionary through its return value. `replace` keeps the identifier but replaces the title, rejecting unknown IDs and blank titles. `delete` removes a key. Missing keys raise `KeyError` at this layer, rather than an HTTP exception.

```python
store = ResourceStore()
store.create("Chemistry notes")
store.replace(1, "Updated notes")
store.delete(1)
```
The state lives in the current Python object only.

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
python -m backend_api_engineering.restful_resource_management.main
python -m pytest backend_api_engineering/restful_resource_management -q
```
The first command runs the demonstration directly; the second runs the focused test suite from the repository root.

## Example and expected behavior

The command-line demonstration prints `{'id': 1, 'title': 'Chemistry notes'}` followed by `{'id': 1, 'title': 'Updated notes'}`. The final operation deletes the resource without printing another value.

## How the tests establish confidence

Two tests exercise the create/replace/delete lifecycle, including a missing key after deletion, and confirm that deleting an item does not cause its ID to be reused.

## Learning checkpoint

Create two resources, change the first, and delete the second. Predict the contents of `items` and the next assigned ID. Modify a dictionary returned by `get` and check why the stored record remains unchanged.

## How this fits into KnowledgeBridge

The Learning Resource API later exposes resource reads and creation over HTTP. It uses its own dictionary implementation rather than importing this class; replacement and deletion remain demonstrated here only.

## Evidence, limitations and publication

AI-assisted reconstruction based on concepts studied in the independent programme. This is not the original assessed source code. Review, run, explain and modify it independently before publication.

All records are synthetic examples. This independent initiative draws inspiration from Learn2Earn's AI Full-Stack Engineering curriculum; it is not an official Learn2Earn repository, product or endorsement. Automated tests verify code behavior, not personal mastery. Share assessment-derived content only where permitted.
