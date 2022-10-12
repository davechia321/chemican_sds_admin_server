"""add_file_table

Revision ID: 39668cb96e87
Revises: 68d31738c0ca
Create Date: 2022-10-09 12:41:05.183253

"""
from alembic import op
import sqlalchemy as sa
from datetime import datetime


# revision identifiers, used by Alembic.
revision = "39668cb96e87"
down_revision = "68d31738c0ca"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "file",
        sa.Column("uuid", sa.String(45), nullable=False, default=""),
        sa.Column("name", sa.String(), nullable=False, default=""),
        sa.Column("timestamp", sa.Integer(), nullable=False, default=0),
        sa.Column("company_id", sa.String(45), nullable=False, default=""),
        sa.Column(
            "published_at",
            sa.Date(),
            nullable=True,
            default=None,
        ),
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
    op.create_index(op.f("idx_file_uuid"), "file", ["uuid"], unique=False)
    op.create_index(op.f("idx_file_name"), "file", ["name"], unique=False)
    op.create_index(
        op.f("idx_file_company_id"),
        "file",
        ["company_id"],
        unique=False,
    )
    pass


def downgrade():
    op.drop_index(op.f("idx_file_uuid"), table_name="file")
    op.drop_index(op.f("idx_file_name"), table_name="file")
    op.drop_index(op.f("idx_file_company_id"), table_name="file")
    op.drop_table("file")
    pass
