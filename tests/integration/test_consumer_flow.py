from consumer.client import ConsumerClient


def test_consumer_run_returns_request_id_and_status(monkeypatch):
    class DummyResponse:
        def __init__(self, payload, status=200):
            self.payload = payload
            self.status = status

        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, tb):
            return False

        def read(self):
            return self.payload

    def fake_urlopen(request, timeout):
        if request.full_url.endswith("/auth/token"):
            return DummyResponse(b'{"access_token":"jwt","token_type":"Bearer","expires_in":3600}')
        return DummyResponse(b'{"id":"req-1","status":"RECEIVED"}')

    monkeypatch.setattr("consumer.client.urlopen", fake_urlopen)

    client = ConsumerClient("http://api:8000", 5)
    result = client.run("root", "secret")

    assert result.status == "ok"
    assert result.request_id
    assert result.items
    assert result.items[0]["create_status"] == 200
