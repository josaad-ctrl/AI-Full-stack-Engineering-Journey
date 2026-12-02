from backend_api_engineering.http_communication.main import request, response
import pytest

def test_request():
    assert request("/health") == "GET /health HTTP/1.1\r\nHost: localhost\r\n\r\n"
def test_response():
    head, body = response(200, {"text":"é"}).split(b"\r\n\r\n")
    assert f"Content-Length: {len(body)}".encode() in head
    assert head.startswith(b"HTTP/1.1 200 OK")
def test_bad_target():
    with pytest.raises(ValueError): request("bad")
