from fastapi import APIRouter, Depends

from app.api.dependencies.auth import require_token

router = APIRouter(prefix="/requests", tags=["requests"])


@router.get("")
def list_requests(token: dict = Depends(require_token)) -> dict:
    return {"items": [], "auth_subject": token["sub"]}


@router.get("/{request_id}")
def get_request(request_id: str, token: dict = Depends(require_token)) -> dict:
    return {"id": request_id, "auth_subject": token["sub"]}


@router.post("")
def create_request(token: dict = Depends(require_token)) -> dict:
    return {"status": "created", "auth_subject": token["sub"]}


@router.patch("/{request_id}/status")
def update_request_status(request_id: str, token: dict = Depends(require_token)) -> dict:
    return {"id": request_id, "status": "updated", "auth_subject": token["sub"]}

