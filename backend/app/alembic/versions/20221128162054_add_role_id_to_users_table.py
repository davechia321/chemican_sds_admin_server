"""add_role_id_to_users_table

Revision ID: 86f243e1ab49
Revises: 45e74a298168
Create Date: 2022-11-28 16:20:54.722748

"""
from alembic import op
import sqlalchemy as sa

from app.constant.enum import RoleId


# revision identifiers, used by Alembic.
revision = "86f243e1ab49"
down_revision = "45e74a298168"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "user",
        sa.Column(
            "role_id",
            sa.INTEGER,
            sa.ForeignKey("m_role.id"),
            server_default=f"{RoleId.USER_VIEWER}",
        ),
    )
    pass


def downgrade():
    op.drop_column("user", "role_id")
    pass
