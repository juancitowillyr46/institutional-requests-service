from datetime import datetime, timedelta, timezone

import jwt

from app.core.config import Settings
from app.core.exceptions import invalid_credentials, unauthorized


def issue_token(username: str, password: str, settings: Settings) -> dict:
    if username != settings.root_username or password != settings.root_password:
        raise invalid_credentials()

    now = datetime.now(timezone.utc)
    expires_at = now + timedelta(minutes=settings.jwt_exp_minutes)
    payload = {
        "sub": username,
        "iss": settings.jwt_issuer,
        "aud": settings.jwt_audience,
        "iat": int(now.timestamp()),
        "exp": int(expires_at.timestamp()),
    }
    token = jwt.encode(payload, settings.jwt_secret, algorithm=settings.jwt_algorithm)
    return {
        "access_token": token,
        "token_type": "Bearer",
        "expires_in": settings.jwt_exp_minutes * 60,
    }


def decode_token(token: str, settings: Settings) -> dict:
    try:
        return jwt.decode(
            token,
            settings.jwt_secret,
            algorithms=[settings.jwt_algorithm],
            audience=settings.jwt_audience,
            issuer=settings.jwt_issuer,
        )
    except jwt.PyJWTError as exc:
        raise unauthorized() from exc

