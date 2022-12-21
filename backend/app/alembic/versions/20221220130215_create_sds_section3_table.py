"""create_sds_section3_table

Revision ID: 10b244ed8597
Revises: cc1610fa9695
Create Date: 2022-12-20 13:02:15.846338

"""
from sqlalchemy.sql.functions import current_timestamp

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "10b244ed8597"
down_revision = "cc1610fa9695"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "sds_section3",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column("sds_product_id", sa.Integer(), nullable=False),
        sa.Column(
            "material_name",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column(
            "concentration",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column(
            "encs_number",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column(
            "ishl_number",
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
    op.create_table(
        "sds_section3_cas",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column("sds_section3_id", sa.Integer(), nullable=False),
        sa.Column(
            "cas_number",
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
        sa.ForeignKeyConstraint(["sds_section3_id"], ["sds_section3.id"]),
        sa.PrimaryKeyConstraint("id"),
    )

    pass


def downgrade():
    op.drop_table("sds_section3_cas")
    op.drop_table("sds_section3")
    pass
