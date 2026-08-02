from datetime import datetime, timezone

from fastapi import HTTPException, status

from app.domain.models import Request
from app.repositories.request_repository import (
    DuplicateExternalIdError,
    RequestNotFoundError,
    repository,
)
from app.schemas.request import RequestCreate, RequestUpdateStatus


class RequestService:
    def create(self, payload: RequestCreate) -> Request:
        request = Request(
            external_id=payload.external_id,
            request_type=payload.request_type,
            requester_name=payload.requester_name,
            requester_email=payload.requester_email,
            description=payload.description,
            priority=payload.priority,
        )
        try:
            return repository.create(request)
        except DuplicateExternalIdError as exc:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail={"code": "REQUEST_DUPLICATE_EXTERNAL_ID", "message": "external_id ya existe"},
            ) from exc

    def get(self, request_id: str) -> Request:
        try:
            return repository.get(request_id)
        except RequestNotFoundError as exc:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={"code": "REQUEST_NOT_FOUND", "message": "Solicitud no encontrada"},
            ) from exc

    def list(self) -> list[Request]:
        return repository.list()

    def update_status(self, request_id: str, payload: RequestUpdateStatus) -> Request:
        request = self.get(request_id)
        request.status = payload.status
        request.updated_at = datetime.now(timezone.utc)
        return request


service = RequestService()

