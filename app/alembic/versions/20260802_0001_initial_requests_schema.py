"""initial requests schema

Revision ID: 20260802_0001
Revises:
Create Date: 2026-08-02 00:00:00.000000
"""

from alembic import op
import sqlalchemy as sa

revision = "20260802_0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "requests",
        sa.Column("id", sa.String(length=36), primary_key=True, nullable=False),
        sa.Column("external_id", sa.String(length=120), nullable=False),
        sa.Column("request_type", sa.String(length=40), nullable=False),
        sa.Column("requester_name", sa.String(length=150), nullable=False),
        sa.Column("requester_email", sa.String(length=255), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("priority", sa.String(length=20), nullable=False),
        sa.Column("status", sa.String(length=20), nullable=False, server_default=sa.text("'RECEIVED'")),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.text("now()"), nullable=False),
        sa.UniqueConstraint("external_id", name="uq_requests_external_id"),
        sa.CheckConstraint("request_type IN ('TECHNICAL_SUPPORT', 'INFORMATION', 'INQUIRY')", name="ck_requests_request_type"),
        sa.CheckConstraint("priority IN ('LOW', 'MEDIUM', 'HIGH')", name="ck_requests_priority"),
        sa.CheckConstraint("status IN ('RECEIVED', 'IN_PROGRESS', 'RESOLVED')", name="ck_requests_status"),
    )
    op.create_index("ix_requests_status", "requests", ["status"])
    op.create_index("ix_requests_request_type", "requests", ["request_type"])
    op.create_index("ix_requests_priority", "requests", ["priority"])
    op.create_index("ix_requests_created_at", "requests", ["created_at"])


def downgrade() -> None:
    op.drop_index("ix_requests_created_at", table_name="requests")
    op.drop_index("ix_requests_priority", table_name="requests")
    op.drop_index("ix_requests_request_type", table_name="requests")
    op.drop_index("ix_requests_status", table_name="requests")
    op.drop_table("requests")
