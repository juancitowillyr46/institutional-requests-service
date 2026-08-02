import pytest
from fastapi.testclient import TestClient

from app.core.config import get_settings
from app.main import app


@pytest.fixture()
def client(monkeypatch):
    monkeypatch.setenv("ROOT_USERNAME", "root")
    monkeypatch.setenv("ROOT_PASSWORD", "secret")
    monkeypatch.setenv("JWT_SECRET", "test-secret")
    monkeypatch.setenv("JWT_ALGORITHM", "HS256")
    monkeypatch.setenv("JWT_ISSUER", "institutional-requests-service")
    monkeypatch.setenv("JWT_AUDIENCE", "institutional-requests-api")
    monkeypatch.setenv("JWT_EXP_MINUTES", "60")
    get_settings.cache_clear()
    return TestClient(app)

