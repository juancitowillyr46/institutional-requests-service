from app.domain.enums import RequestPriority, RequestStatus, RequestType
from app.domain.models import Request
from app.repositories.request_repository import DuplicateExternalIdError, repository


def test_repository_persists_requests_and_preserves_order():
    first = Request(
        external_id="REQ-1001",
        request_type=RequestType.TECHNICAL_SUPPORT,
        requester_name="Juan Perez",
        requester_email="juan@example.com",
        description="Primera solicitud",
        priority=RequestPriority.HIGH,
    )
    second = Request(
        external_id="REQ-1002",
        request_type=RequestType.INFORMATION,
        requester_name="Ana Gomez",
        requester_email="ana@example.com",
        description="Segunda solicitud",
        priority=RequestPriority.MEDIUM,
    )

    repository.create(first)
    repository.create(second)

    assert [item.external_id for item in repository.list()] == ["REQ-1001", "REQ-1002"]
    assert repository.get(first.id).external_id == "REQ-1001"
    assert repository.get(second.id).status == RequestStatus.RECEIVED


def test_repository_rejects_duplicate_external_id():
    base = Request(
        external_id="REQ-DUP",
        request_type=RequestType.TECHNICAL_SUPPORT,
        requester_name="Juan Perez",
        requester_email="juan@example.com",
        description="Primera solicitud",
        priority=RequestPriority.HIGH,
    )
    duplicate = Request(
        external_id="REQ-DUP",
        request_type=RequestType.INFORMATION,
        requester_name="Ana Gomez",
        requester_email="ana@example.com",
        description="Duplicada",
        priority=RequestPriority.LOW,
    )

    repository.create(base)

    try:
        repository.create(duplicate)
        raised = False
    except DuplicateExternalIdError:
        raised = True

    assert raised is True
