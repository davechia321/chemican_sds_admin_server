"""add_whole_text_to_sds_table

Revision ID: a5308ae95dc2
Revises: 48909cb148ee
Create Date: 2022-10-26 10:47:40.654996

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "a5308ae95dc2"
down_revision = "48909cb148ee"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds",
        sa.Column(
            "whole_text",
            sa.Text,
            nullable=False,
            server_default="",
        ),
    )
    pass


def downgrade():
    op.drop_column("sds", "whole_text")
    pass
