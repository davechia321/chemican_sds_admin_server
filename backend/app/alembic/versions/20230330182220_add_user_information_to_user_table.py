"""add_user_information_to_user_table

Revision ID: aa4c3e672565
Revises: 4ae9e6544e6f
Create Date: 2023-03-30 18:22:20.878727

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "aa4c3e672565"
down_revision = "4ae9e6544e6f"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "user", sa.Column("department", sa.String(), server_default="",),
    )
    op.add_column(
        "user", sa.Column("position", sa.String(), server_default="",),
    )
    op.add_column(
        "user", sa.Column("phone", sa.String(), server_default="",),
    )
    pass


def downgrade():
    op.drop_column("user", "department")
    op.drop_column("user", "position")
    op.drop_column("user", "phone")
    pass
