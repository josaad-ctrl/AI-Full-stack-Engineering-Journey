# HTTP Communication Lab

**Learn2Earn: AI Full-Stack Engineering Portfolio** · Independent engineering portfolio

## Why this project exists

Before working with a web framework, I want to understand what the framework is doing on my behalf. This lab strips HTTP down to its message format. Instead of contacting a real server, two Python functions construct a request and a response so the protocol itself becomes visible.

## What I am learning

HTTP is a protocol for communication between a client and a server. In an HTTP/1.1 request, the request line identifies the method, target and protocol version; headers carry metadata. A response begins with a status line, followed by headers and, where applicable, a body. `\r\n` denotes the carriage-return/line-feed separator, and the empty line separates headers from the body.

JSON is a data format, not a transport protocol. `Content-Type` describes the representation; `Content-Length` counts encoded bytes rather than Python characters. That difference matters when text contains characters such as `é`.

## How the implementation works

1. `request(path, host)` checks that the target starts with `/` and rejects spaces or newline characters in the target and host. It then formats a GET request with a Host header.
2. `response(status, payload)` serializes the dictionary with `json.dumps`, encodes it as UTF-8 and uses `HTTPStatus` to find the reason phrase.
3. It calculates the length of the byte body before combining the ASCII headers and UTF-8 body. The result is `bytes`, ready to inspect rather than transmit.

```python
body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
```
The check prevents simple malformed targets; it is not a full HTTP parser or security validator.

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
python -m backend_api_engineering.http_communication.main
python -m pytest backend_api_engineering/http_communication -q
```
The first command runs the demonstration directly; the second runs the focused test suite from the repository root.

## Example and expected behavior

Running the module prints a request for `/health` and a JSON response. A sample request looks like:

```http
GET /health HTTP/1.1
Host: localhost

```
The response begins `HTTP/1.1 200 OK` and contains `{"status": "ok"}` as its body.

## How the tests establish confidence

Three tests check the exact request format, byte-based content length for a non-ASCII payload, and rejection of a malformed target. They do not establish network interoperability.

## Learning checkpoint

Change the response payload to include a Unicode character and compare `len(text)` with `len(text.encode("utf-8"))`. Explain why the header must use the latter. Then construct a 404 response and identify which fields change.

## How this fits into KnowledgeBridge

This is the protocol foundation for all the FastAPI services. Once a framework handles parsing and serialization, I still need to know why a status code, header or JSON body looks the way it does.

## Evidence, limitations and publication

AI-assisted reconstruction based on concepts studied in the independent programme. This is not the original assessed source code. Review, run, explain and modify it independently before publication.

All records are synthetic examples. This independent initiative draws inspiration from Learn2Earn's AI Full-Stack Engineering curriculum; it is not an official Learn2Earn repository, product or endorsement. Automated tests verify code behavior, not personal mastery. Share assessment-derived content only where permitted.
