from http import HTTPStatus
import json

def request(path: str, host: str = "localhost") -> str:
    if not path.startswith("/") or any(c in path+host for c in "\r\n "):
        raise ValueError("Invalid request target or host")
    return f"GET {path} HTTP/1.1\r\nHost: {host}\r\n\r\n"

def response(status: int, payload: dict) -> bytes:
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    head = f"HTTP/1.1 {status} {HTTPStatus(status).phrase}\r\nContent-Type: application/json; charset=utf-8\r\nContent-Length: {len(body)}\r\n\r\n"
    return head.encode("ascii") + body

if __name__ == "__main__":
    print(request("/health")); print(response(200, {"status":"ok"}).decode())
