"""initial requests schema

Revision ID: 20260802_0001
Revises: 
Create Date: 2026-08-02 00:00:00.000000
"""

from alembic import op
import sqlalchemy as sa

from app.domain.enums import RequestPriority, RequestStatus, RequestType

revision = "20260802_0001"
down_revision = None
branch_labels = None
depends_on = None


request_type_enum = sa.Enum(
    RequestType,
    name="request_type",
)
request_status_enum = sa.Enum(
    RequestStatus,
    name="request_status",
)
request_priority_enum = sa.Enum(
    RequestPriority,
    name="request_priority",
)


def upgrade() -> None:
    request_type_enum.create(op.get_bind(), checkfirst=True)
    request_status_enum.create(op.get_bind(), checkfirst=True)
    request_priority_enum.create(op.get_bind(), checkfirst=True)

    op.create_table(
        "requests",
        sa.Column("id", sa.String(length=36), primary_key=True, nullable=False),
        sa.Column("external_id", sa.String(length=120), nullable=False),
        sa.Column("request_type", request_type_enum, nullable=False),
        sa.Column("requester_name", sa.String(length=150), nullable=False),
        sa.Column("requester_email", sa.String(length=255), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("priority", request_priority_enum, nullable=False),
        sa.Column("status", request_status_enum, nullable=False, server_default=sa.text("'RECEIVED'")),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.UniqueConstraint("external_id", name="uq_requests_external_id"),
    )
    op.create_index("ix_requests_status", "requests", ["status"])
    op.create_index("ix_requests_request_type", "requests", ["request_type"])
    op.create_index("ix_requests_priority", "requests", ["priority"])
    op.create_index("ix_requests_created_at", "requests", ["created_at"])

    op.execute(
        sa.text(
            """
            INSERT INTO requests (id, external_id, request_type, requester_name, requester_email, description, priority, status)
            VALUES
              ('00000000-0000-0000-0000-000000000001', 'CAT-REQ-1', 'TECHNICAL_SUPPORT', 'System', 'system@example.com', 'Seed row for schema validation', 'LOW', 'RECEIVED')
            ON CONFLICT DO NOTHING
            """
        )
    )


def downgrade() -> None:
    op.drop_index("ix_requests_created_at", table_name="requests")
    op.drop_index("ix_requests_priority", table_name="requests")
    op.drop_index("ix_requests_request_type", table_name="requests")
    op.drop_index("ix_requests_status", table_name="requests")
    op.drop_table("requests")
    request_priority_enum.drop(op.get_bind(), checkfirst=True)
    request_status_enum.drop(op.get_bind(), checkfirst=True)
    request_type_enum.drop(op.get_bind(), checkfirst=True)
