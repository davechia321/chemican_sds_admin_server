"""drop_data_column_from_sds

Revision ID: e8e9cfe4db61
Revises: affd0bdf1654
Create Date: 2022-12-23 13:59:45.543621

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB


# revision identifiers, used by Alembic.
revision = "e8e9cfe4db61"
down_revision = "affd0bdf1654"
branch_labels = None
depends_on = None


def upgrade():
    op.drop_column("sds", "data")
    op.drop_column("sds", "whole_text")
    pass


def downgrade():
    op.add_column(
        "sds",
        sa.Column(
            "whole_text",
            sa.Text,
            nullable=False,
            server_default="",
        ),
    )
    op.add_column(
        "sds",
        sa.Column("data", JSONB, nullable=True, default=None),
    )
    pass
