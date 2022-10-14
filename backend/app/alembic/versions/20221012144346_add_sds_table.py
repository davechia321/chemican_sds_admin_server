"""add_sds_table

Revision ID: 8789747924c8
Revises: 39668cb96e87
Create Date: 2022-10-12 14:43:46.380572

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB
from datetime import datetime

# revision identifiers, used by Alembic.
revision = "8789747924c8"
down_revision = "39668cb96e87"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "sds",
        sa.Column("uuid", sa.String(45), nullable=False, default=""),
        sa.Column("company_id", sa.String(45), nullable=False, default=""),
        sa.Column("file_id", sa.String(45), nullable=False, default=""),
        sa.Column("data", JSONB, nullable=True, default=None),
        sa.Column(
            "created_at",
            sa.DateTime(),
            nullable=False,
            default=datetime.now(),
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(),
            nullable=False,
            default=datetime.now(),
        ),
        sa.Column(
            "deleted_at",
            sa.DateTime(),
            nullable=True,
            server_default=None,
        ),
        sa.ForeignKeyConstraint(["company_id"], ["company.uuid"]),
        sa.PrimaryKeyConstraint("uuid"),
    )
    op.create_index(op.f("idx_sds_uuid"), "sds", ["uuid"], unique=False)
    op.create_index(op.f("idx_sds_company_id"), "sds", ["company_id"], unique=False)
    op.create_index(op.f("idx_sds_file_id"), "sds", ["file_id"], unique=False)

    pass


def downgrade():
    op.drop_index(op.f("idx_sds_file_id"), table_name="sds")
    op.drop_index(op.f("idx_sds_company_id"), table_name="sds")
    op.drop_index(op.f("idx_sds_uuid"), table_name="sds")
    op.drop_table("sds")
    pass
