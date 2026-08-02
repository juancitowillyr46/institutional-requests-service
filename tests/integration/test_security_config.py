from app.core.config import Settings


def test_security_configuration_comes_from_environment(monkeypatch):
    monkeypatch.setenv("ROOT_USERNAME", "root")
    monkeypatch.setenv("ROOT_PASSWORD", "secret")
    monkeypatch.setenv("JWT_SECRET", "test-secret-for-jwt-signing-32chars")
    settings = Settings()
    assert settings.root_username == "root"
    assert settings.root_password == "secret"
    assert settings.jwt_secret == "test-secret-for-jwt-signing-32chars"
