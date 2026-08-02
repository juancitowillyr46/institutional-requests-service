import app.main as main_module


def test_health_endpoint_reports_alive(client):
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
    assert response.headers["x-request-id"]


def test_readiness_endpoint_reports_ready(client):
    def fake_create_connection(*args, **kwargs):
        class DummySocket:
            def __enter__(self):
                return self

            def __exit__(self, exc_type, exc, tb):
                return False

        return DummySocket()

    main_module.socket.create_connection = fake_create_connection
    response = client.get("/api/v1/health/ready")
    assert response.status_code == 200
    assert response.json() == {"status": "ready"}


def test_readiness_endpoint_returns_unavailable_when_database_is_down(client, monkeypatch):
    def raise_os_error(*args, **kwargs):
        raise OSError("database unavailable")

    monkeypatch.setattr(main_module.socket, "create_connection", raise_os_error)

    response = client.get("/api/v1/health/ready")
    assert response.status_code == 503
    assert response.json()["error"]["message"] == "PostgreSQL no disponible"
