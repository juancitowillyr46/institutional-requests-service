from fastapi import APIRouter, Depends

from app.core.config import get_settings
from app.schemas.auth import AuthTokenRequest, AuthTokenResponse
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])


def get_auth_service() -> AuthService:
    return AuthService(get_settings())


@router.post("/token", response_model=AuthTokenResponse)
def create_token(
    payload: AuthTokenRequest,
    service: AuthService = Depends(get_auth_service),
) -> AuthTokenResponse:
    result = service.login(
        username=payload.username,
        password=payload.password.get_secret_value(),
    )
    return AuthTokenResponse(**result)

