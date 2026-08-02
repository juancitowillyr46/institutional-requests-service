from urllib.error import HTTPError, URLError

import consumer.client as client_module
from consumer.client import ConsumerClient


class FakeResponse:
    def __init__(self, payload: bytes, status: int = 200):
        self._payload = payload
        self.status = status

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False

    def read(self):
        return self._payload


def test_consumer_client_obtains_token_and_calls_protected_endpoint(monkeypatch):
    calls = []

    def fake_urlopen(request, timeout):
        calls.append((request.full_url, request.headers.get("X-request-id"), timeout))
        if request.full_url.endswith("/auth/token"):
            return FakeResponse(b'{"access_token":"token-123","token_type":"Bearer","expires_in":3600}')
        return FakeResponse(b'{"data":[],"meta":{"page":1}}')

    monkeypatch.setattr(client_module, "urlopen", fake_urlopen)

    client = ConsumerClient("http://api:8000", 5)
    result = client.run("root", "secret")

    assert result.status == "ok"
    assert result.token == "token-123"
    assert result.protected_status == 200
    assert result.protected_body["meta"]["page"] == 1
    assert len(calls) == 2


def test_consumer_client_fails_immediately_without_retry_on_auth_connection_error(monkeypatch):
    calls = []

    def fake_urlopen(request, timeout):
        calls.append((request.full_url, timeout))
        raise URLError("backend unavailable")

    monkeypatch.setattr(client_module, "urlopen", fake_urlopen)

    client = ConsumerClient("http://api:8000", 3)
    result = client.run("root", "secret")

    assert result.status == "error"
    assert result.detail.startswith("auth_connection_failed:")
    assert len(calls) == 1


def test_consumer_client_surfaces_http_error_without_retry(monkeypatch):
    calls = []

    def fake_urlopen(request, timeout):
        calls.append(request.full_url)
        if request.full_url.endswith("/auth/token"):
            raise HTTPError(request.full_url, 401, "Unauthorized", hdrs=None, fp=None)
        return FakeResponse(b"{}")

    monkeypatch.setattr(client_module, "urlopen", fake_urlopen)

    client = ConsumerClient("http://api:8000", 3)
    result = client.run("root", "secret")

    assert result.status == "error"
    assert result.detail == "authentication_failed:401"
    assert len(calls) == 1
