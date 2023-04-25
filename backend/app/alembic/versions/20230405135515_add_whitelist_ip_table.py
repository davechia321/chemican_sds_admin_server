"""add_whitelist_ip_table

Revision ID: 1647cd4b337e
Revises: 3bf91f1a773c
Create Date: 2023-03-24 13:55:15.357948

"""
from alembic import op
import sqlalchemy as sa
from datetime import datetime


# revision identifiers, used by Alembic.
revision = "1647cd4b337e"
down_revision = "3bf91f1a773c"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "whitelist_ip",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("company_id", sa.String(), nullable=False, default=""),
        sa.Column("ip_address", sa.String(), nullable=False, default=""),
        sa.Column("name", sa.String(), nullable=True, default=""),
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
            onupdate=datetime.now(),
            default=datetime.now(),
        ),
        sa.ForeignKeyConstraint(["company_id"], ["company.uuid"]),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("company_id", "ip_address"),
        sa.Index("idx_whitelist_ip_company_id", "company_id"),
    )

    pass


def downgrade():
    op.drop_table("whitelist_ip")
    pass
