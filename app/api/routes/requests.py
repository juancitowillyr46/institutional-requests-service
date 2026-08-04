from fastapi import APIRouter, Depends, Query

from app.api.dependencies.auth import require_token
from app.schemas.request import RequestCreate, RequestListResponse, RequestRead, RequestUpdateStatus
from app.services.request_service import service

router = APIRouter(prefix="/requests", tags=["requests"])


@router.get("")
def list_requests(
    token: dict = Depends(require_token),
    page: int = Query(default=1, ge=1),
    per_page: int = Query(default=20, ge=1, le=100),
) -> RequestListResponse:
    items = service.list()
    start = (page - 1) * per_page
    end = start + per_page
    page_items = items[start:end]
    meta = {
        "page": page,
        "per_page": per_page,
        "total": len(items),
        "total_pages": max(1, ((len(items) - 1) // per_page) + 1) if items else 1,
        "has_next": end < len(items),
        "has_prev": page > 1,
        "auth_subject": token["sub"],
    }
    return RequestListResponse(
        data=[RequestRead.model_validate(item) for item in page_items],
        meta=meta,
    )


@router.get("/{request_id}")
def get_request(request_id: str, _token: dict = Depends(require_token)) -> RequestRead:
    return RequestRead.model_validate(service.get(request_id))


@router.post("")
def create_request(payload: RequestCreate, _token: dict = Depends(require_token)) -> RequestRead:
    return RequestRead.model_validate(service.create(payload))


@router.patch("/{request_id}/status")
def update_request_status(
    request_id: str,
    payload: RequestUpdateStatus,
    _token: dict = Depends(require_token),
) -> RequestRead:
    return RequestRead.model_validate(service.update_status(request_id, payload))
