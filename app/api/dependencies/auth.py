from fastapi import Header

from app.core.config import get_settings
from app.core.exceptions import unauthorized
from app.core.security import decode_token


def require_token(authorization: str | None = Header(default=None)) -> dict:
    if not authorization or not authorization.startswith("Bearer "):
        raise unauthorized()

    token = authorization.removeprefix("Bearer ").strip()
    if not token:
        raise unauthorized()

    settings = get_settings()
    return decode_token(token, settings)

