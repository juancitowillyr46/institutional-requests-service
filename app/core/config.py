from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "institutional-requests-service"
    api_prefix: str = "/api/v1"

    database_url: str = "postgresql+asyncpg://institutional_requests:institutional_requests@db:5432/institutional_requests"

    root_username: str = "root"
    root_password: str = "change-me"

    jwt_secret: str = "change-me"
    jwt_algorithm: str = "HS256"
    jwt_issuer: str = "institutional-requests-service"
    jwt_audience: str = "institutional-requests-api"
    jwt_exp_minutes: int = 60


@lru_cache
def get_settings() -> Settings:
    return Settings()
