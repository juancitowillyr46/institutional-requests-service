from dataclasses import dataclass, field
from datetime import datetime, timezone
from uuid import uuid4

from app.domain.enums import RequestPriority, RequestStatus, RequestType


@dataclass
class Request:
    external_id: str
    request_type: RequestType
    requester_name: str
    requester_email: str
    description: str
    priority: RequestPriority
    status: RequestStatus = RequestStatus.RECEIVED
    id: str = field(default_factory=lambda: str(uuid4()))
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

