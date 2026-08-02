from __future__ import annotations

from datetime import datetime
from uuid import uuid4

from sqlalchemy import DateTime, Enum, Index, String, Text, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.domain.enums import RequestPriority, RequestStatus, RequestType


class RequestORM(Base):
    __tablename__ = "requests"
    __table_args__ = (
        UniqueConstraint("external_id", name="uq_requests_external_id"),
        Index("ix_requests_status", "status"),
        Index("ix_requests_request_type", "request_type"),
        Index("ix_requests_priority", "priority"),
        Index("ix_requests_created_at", "created_at"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid4()))
    external_id: Mapped[str] = mapped_column(String(120), nullable=False)
    request_type: Mapped[RequestType] = mapped_column(Enum(RequestType, name="request_type"), nullable=False)
    requester_name: Mapped[str] = mapped_column(String(150), nullable=False)
    requester_email: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    priority: Mapped[RequestPriority] = mapped_column(Enum(RequestPriority, name="request_priority"), nullable=False)
    status: Mapped[RequestStatus] = mapped_column(
        Enum(RequestStatus, name="request_status"), nullable=False, default=RequestStatus.RECEIVED
    )
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())

