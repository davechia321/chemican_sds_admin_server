"""create_sds_section14_table

Revision ID: affd0bdf1654
Revises: 3f69a9337cd2
Create Date: 2022-12-21 16:08:47.201879

"""
from sqlalchemy.sql.functions import current_timestamp

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = "affd0bdf1654"
down_revision = "3f69a9337cd2"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "sds_section14",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column(
            "un_number",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(),
            nullable=False,
            server_default=current_timestamp(),
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(),
            nullable=False,
            onupdate=current_timestamp(),
            server_default=current_timestamp(),
        ),
        sa.Column(
            "deleted_at",
            sa.DateTime(),
            nullable=True,
            server_default=None,
        ),
        sa.ForeignKeyConstraint(["sds_id"], ["sds.uuid"]),
        sa.PrimaryKeyConstraint("id"),
    )

    pass


def downgrade():
    op.drop_table("sds_section14")
    pass
