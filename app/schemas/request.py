from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.domain.enums import RequestPriority, RequestStatus, RequestType


class RequestCreate(BaseModel):
    external_id: str = Field(min_length=1)
    request_type: RequestType
    requester_name: str = Field(min_length=1)
    requester_email: EmailStr
    description: str = Field(min_length=1)
    priority: RequestPriority


class RequestUpdateStatus(BaseModel):
    status: RequestStatus


class RequestRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    external_id: str
    request_type: RequestType
    requester_name: str
    requester_email: EmailStr
    description: str
    priority: RequestPriority
    status: RequestStatus
    created_at: datetime
    updated_at: datetime


class RequestListResponse(BaseModel):
    data: list[RequestRead]
    meta: dict

