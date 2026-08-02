from __future__ import annotations

from collections import OrderedDict

from app.domain.models import Request


class DuplicateExternalIdError(Exception):
    pass


class RequestNotFoundError(Exception):
    pass


class RequestRepository:
    def __init__(self) -> None:
        self._items: "OrderedDict[str, Request]" = OrderedDict()

    def create(self, request: Request) -> Request:
        if any(item.external_id == request.external_id for item in self._items.values()):
            raise DuplicateExternalIdError()
        self._items[request.id] = request
        return request

    def get(self, request_id: str) -> Request:
        try:
            return self._items[request_id]
        except KeyError as exc:
            raise RequestNotFoundError() from exc

    def list(self) -> list[Request]:
        return list(self._items.values())

    def update_status(self, request_id: str, status) -> Request:
        request = self.get(request_id)
        request.status = status
        return request


repository = RequestRepository()

