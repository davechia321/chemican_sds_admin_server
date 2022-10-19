"""add_status_id_to_file_table

Revision ID: 77899f6f3292
Revises: a3d6836eebc1
Create Date: 2022-10-19 16:32:55.364699

"""
from app.constant.enum import StatusId

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "77899f6f3292"
down_revision = "a3d6836eebc1"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "file",
        sa.Column(
            "status_id",
            sa.INTEGER,
            sa.ForeignKey("m_status.id"),
            server_default=f"{StatusId.DEFAULT}",
        ),
    )
    pass


def downgrade():
    op.drop_column("file", "status_id")
    pass
