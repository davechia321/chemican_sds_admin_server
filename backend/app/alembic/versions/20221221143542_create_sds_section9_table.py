"""create_sds_section9_table

Revision ID: 3f69a9337cd2
Revises: da9cb98cee68
Create Date: 2022-12-21 14:35:42.345615

"""
from sqlalchemy.sql.functions import current_timestamp

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "3f69a9337cd2"
down_revision = "da9cb98cee68"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "sds_section9",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column("sds_product_id", sa.Integer(), nullable=False),
        sa.Column(
            "condition",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column(
            "flash_point",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column(
            "physical_condition",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column(
            "form",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column(
            "measurement_method",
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
        sa.ForeignKeyConstraint(["sds_product_id"], ["sds_product.id"]),
        sa.PrimaryKeyConstraint("id"),
    )

    pass


def downgrade():
    op.drop_table("sds_section9")
    pass
