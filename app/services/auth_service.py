from app.core.config import Settings
from app.core.security import issue_token


class AuthService:
    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    def login(self, username: str, password: str) -> dict:
        return issue_token(username=username, password=password, settings=self._settings)

