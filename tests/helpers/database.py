from __future__ import annotations

from app.repositories.request_repository import repository


def reset_request_repository() -> None:
    repository._items.clear()
