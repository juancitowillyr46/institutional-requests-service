from pydantic import BaseModel, SecretStr


class AuthTokenRequest(BaseModel):
    username: str
    password: SecretStr


class AuthTokenResponse(BaseModel):
    access_token: str
    token_type: str = "Bearer"
    expires_in: int

