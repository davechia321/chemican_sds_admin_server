"""create_sds_product_table

Revision ID: 8997a8c2c5a0
Revises: b74b9d3d9f44
Create Date: 2022-12-17 11:43:16.138991

"""
from sqlalchemy.sql.functions import current_timestamp

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "8997a8c2c5a0"
down_revision = "b74b9d3d9f44"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "sds_product",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False, default=""),
        sa.Column("name", sa.String(), nullable=False, server_default=""),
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
    op.drop_table("sds_product")
    pass
