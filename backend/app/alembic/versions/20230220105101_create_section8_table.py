"""create_section8_table

Revision ID: aa9dd496ab3b
Revises: c991ed071b91
Create Date: 2023-02-14 10:51:01.375750

"""
from sqlalchemy.sql.functions import current_timestamp
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "aa9dd496ab3b"
down_revision = "c991ed071b91"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "sds_section8",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column("sds_product_id", sa.Integer(), nullable=True),
        sa.Column("skin_protection", sa.String(), server_default="", nullable=False,),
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
        sa.Column("deleted_at", sa.DateTime(), nullable=True, server_default=None,),
        sa.ForeignKeyConstraint(["sds_id"], ["sds.uuid"]),
        sa.ForeignKeyConstraint(["sds_product_id"], ["sds_product.id"]),
        sa.PrimaryKeyConstraint("id"),
        sa.Index("idx_sds_section8_sds_id", "sds_id"),
        sa.Index("idx_sds_section8_sds_product_id", "sds_product_id"),
    )
    op.create_table(
        "sds_section8_acgih",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column("sds_product_id", sa.Integer(), nullable=True),
        sa.Column("category", sa.String(), server_default="", nullable=False,),
        sa.Column("ppm", sa.String(), server_default="", nullable=False,),
        sa.Column("amount", sa.String(), server_default="", nullable=False,),
        sa.Column("other", sa.String(), server_default="", nullable=False,),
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
        sa.Column("deleted_at", sa.DateTime(), nullable=True, server_default=None,),
        sa.ForeignKeyConstraint(["sds_id"], ["sds.uuid"]),
        sa.ForeignKeyConstraint(["sds_product_id"], ["sds_product.id"]),
        sa.PrimaryKeyConstraint("id"),
        sa.Index("idx_sds_section8_acgih_category", "category"),
        sa.Index("idx_sds_section8_acgih_sds_id", "sds_id"),
        sa.Index("idx_sds_section8_acgih_sds_product_id", "sds_product_id"),
    )

    op.create_table(
        "sds_section8_jsoh",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column("sds_product_id", sa.Integer(), nullable=True),
        sa.Column(
            "category_concentration", sa.String(), server_default="", nullable=False,
        ),
        sa.Column("category_dust", sa.String(), server_default="", nullable=False,),
        sa.Column(
            "category_dust_respirable", sa.String(), server_default="", nullable=False,
        ),
        sa.Column("ppm", sa.String(), server_default="", nullable=False,),
        sa.Column("amount", sa.String(), server_default="", nullable=False,),
        sa.Column("other", sa.String(), server_default="", nullable=False,),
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
        sa.Column("deleted_at", sa.DateTime(), nullable=True, server_default=None,),
        sa.ForeignKeyConstraint(["sds_id"], ["sds.uuid"]),
        sa.ForeignKeyConstraint(["sds_product_id"], ["sds_product.id"]),
        sa.PrimaryKeyConstraint("id"),
        sa.Index(
            "idx_sds_section8_jsoh_category_concentration", "category_concentration"
        ),
        sa.Index("idx_sds_section8_jsoh_category_dust", "category_dust"),
        sa.Index(
            "idx_sds_section8_jsoh_category_dust_respirable", "category_dust_respirable"
        ),
        sa.Index("idx_sds_section8_jsoh_sds_id", "sds_id"),
        sa.Index("idx_sds_section8_jsoh_sds_product_id", "sds_product_id"),
    )

    op.create_table(
        "sds_section8_dnel_dmel",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column("sds_product_id", sa.Integer(), nullable=True),
        sa.Column("category_user", sa.String(), server_default="", nullable=False,),
        sa.Column("category_term", sa.String(), server_default="", nullable=False,),
        sa.Column(
            "category_dust_route", sa.String(), server_default="", nullable=False,
        ),
        sa.Column(
            "category_measurement", sa.String(), server_default="", nullable=False,
        ),
        sa.Column("ppm", sa.String(), server_default="", nullable=False,),
        sa.Column("amount", sa.String(), server_default="", nullable=False,),
        sa.Column("other", sa.String(), server_default="", nullable=False,),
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
        sa.Column("deleted_at", sa.DateTime(), nullable=True, server_default=None,),
        sa.ForeignKeyConstraint(["sds_id"], ["sds.uuid"]),
        sa.ForeignKeyConstraint(["sds_product_id"], ["sds_product.id"]),
        sa.PrimaryKeyConstraint("id"),
        sa.Index("idx_sds_sds_section8_dnel_dmel_category_user", "category_user",),
        sa.Index("idx_sds_sds_section8_dnel_dmel_category_term", "category_term",),
        sa.Index(
            "idx_sds_sds_section8_dnel_dmel_category_dust_route", "category_dust_route",
        ),
        sa.Index(
            "idx_sds_sds_section8_dnel_dmel_category_measurement",
            "category_measurement",
        ),
        sa.Index("idx_sds_sds_section8_dnel_dmel_sds_id", "sds_id"),
        sa.Index("idx_sds_sds_section8_dnel_dmel_sds_product_id", "sds_product_id"),
    )

    pass


def downgrade():
    op.drop_table("sds_section8")
    op.drop_table("sds_section8_acgih")
    op.drop_table("sds_section8_jsoh")
    op.drop_table("sds_section8_dnel_dmel")
    pass
