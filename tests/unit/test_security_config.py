from app.core.config import Settings


def test_security_defaults_are_present():
    settings = Settings()
    assert settings.jwt_algorithm == "HS256"
    assert settings.jwt_exp_minutes == 60

