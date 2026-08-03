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


def test_consumer_client_processes_batch_and_validates_status(monkeypatch):
    calls = []

    def fake_urlopen(request, timeout):
        calls.append(request.full_url)
        if request.full_url.endswith("/auth/token"):
            return FakeResponse(b'{"access_token":"token-123","token_type":"Bearer","expires_in":3600}')
        if request.full_url.endswith("/api/v1/requests"):
            return FakeResponse(b'{"id":"req-1","status":"RECEIVED"}')
        return FakeResponse(b'{"id":"req-1","status":"RECEIVED"}')

    monkeypatch.setattr(client_module, "urlopen", fake_urlopen)

    client = ConsumerClient("http://api:8000", 5)
    result = client.run("root", "secret")

    assert result.status == "ok"
    assert result.token == "token-123"
    assert len(result.items) == 3
    assert result.items[0]["external_id"] == "CONS-001"
    assert result.items[0]["create_status"] == 200
    assert result.items[0]["status_status"] == 200
    assert len(calls) == 1 + 3 + 3


def test_consumer_client_retries_transient_connection_errors(monkeypatch):
    calls = []
    attempts = {"count": 0}

    def fake_urlopen(request, timeout):
        calls.append(request.full_url)
        if request.full_url.endswith("/auth/token"):
            return FakeResponse(b'{"access_token":"token-123","token_type":"Bearer","expires_in":3600}')
        attempts["count"] += 1
        if attempts["count"] < 3:
            raise URLError("temporary backend issue")
        return FakeResponse(b'{"id":"req-1","status":"RECEIVED"}')

    monkeypatch.setattr(client_module, "urlopen", fake_urlopen)

    client = ConsumerClient("http://api:8000", 5, max_retries=2)
    result = client.run("root", "secret")

    assert result.status == "ok"
    assert attempts["count"] >= 3
    assert result.items[0]["error"] is None


def test_consumer_client_does_not_retry_4xx_errors(monkeypatch):
    calls = []

    def fake_urlopen(request, timeout):
        calls.append(request.full_url)
        if request.full_url.endswith("/auth/token"):
            return FakeResponse(b'{"access_token":"token-123","token_type":"Bearer","expires_in":3600}')
        raise HTTPError(request.full_url, 409, "Conflict", hdrs=None, fp=None)

    monkeypatch.setattr(client_module, "urlopen", fake_urlopen)

    client = ConsumerClient("http://api:8000", 5, max_retries=3)
    result = client.run("root", "secret")

    assert result.status == "ok"
    assert result.items[0]["error"] == "http_error:409"
    assert len(calls) >= 2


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
