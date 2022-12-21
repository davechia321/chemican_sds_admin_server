"""create_sds_section1_table

Revision ID: da9cb98cee68
Revises: 10b244ed8597
Create Date: 2022-12-21 10:31:06.064650

"""
from sqlalchemy.sql.functions import current_timestamp

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "da9cb98cee68"
down_revision = "10b244ed8597"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "sds_section1_manufacturer",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column("sds_product_id", sa.Integer(), nullable=False),
        sa.Column(
            "name",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column(
            "address",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column(
            "phone",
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
        "sds_section1_importer",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column("sds_product_id", sa.Integer(), nullable=False),
        sa.Column(
            "name",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column(
            "address",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column(
            "phone",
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
    op.drop_table("sds_section1_manufacturer")
    op.drop_table("sds_section1_importer")
    pass
