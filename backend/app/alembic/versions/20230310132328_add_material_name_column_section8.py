"""add_material_table_to_section8

Revision ID: f155034e1bab
Revises: 6665f32bea5b
Create Date: 2023-03-10 13:23:28.025145

"""
from sqlalchemy.sql.functions import current_timestamp
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "f155034e1bab"
down_revision = "6665f32bea5b"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "sds_section8_acgih_material",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column("sds_section8_acgih_id", sa.Integer(), nullable=False),
        sa.Column("material_name", sa.String(), server_default="", nullable=False,),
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
        sa.ForeignKeyConstraint(["sds_section8_acgih_id"], ["sds_section8_acgih.id"]),
        sa.PrimaryKeyConstraint("id"),
        sa.Index("idx_sds_section8_acgih_material_sds_id", "sds_id"),
        sa.Index(
            "idx_sds_section8_acgih_material_sds_section8_acgih_id",
            "sds_section8_acgih_id",
        ),
        sa.Index("idx_sds_section8_acgih_material_material_name", "material_name"),
    )

    op.create_table(
        "sds_section8_acgih_cas",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column("sds_section8_acgih_material_id", sa.Integer(), nullable=False),
        sa.Column("cas_number", sa.String(), server_default="", nullable=False,),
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
        sa.ForeignKeyConstraint(
            ["sds_section8_acgih_material_id"], ["sds_section8_acgih_material.id"]
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.Index("idx_sds_section8_acgih_cas_sds_id", "sds_id"),
        sa.Index(
            "idx_sds_section8_acgih_cas_sds_section8_acgih_material_id",
            "sds_section8_acgih_material_id",
        ),
        sa.Index("idx_sds_section8_acgih_cas_cas_number", "cas_number"),
    )

    op.create_table(
        "sds_section8_jsoh_material",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column("sds_section8_jsoh_id", sa.Integer(), nullable=False),
        sa.Column("material_name", sa.String(), server_default="", nullable=False,),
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
        sa.ForeignKeyConstraint(["sds_section8_jsoh_id"], ["sds_section8_jsoh.id"]),
        sa.PrimaryKeyConstraint("id"),
        sa.Index("idx_sds_section8_jsoh_material_sds_id", "sds_id"),
        sa.Index(
            "idx_sds_section8_jsoh_material_sds_section8_jsoh_id",
            "sds_section8_jsoh_id",
        ),
        sa.Index("idx_sds_section8_jsoh_material_material_name", "material_name"),
    )

    op.create_table(
        "sds_section8_jsoh_cas",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column("sds_section8_jsoh_material_id", sa.Integer(), nullable=False),
        sa.Column("cas_number", sa.String(), server_default="", nullable=False,),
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
        sa.ForeignKeyConstraint(
            ["sds_section8_jsoh_material_id"], ["sds_section8_jsoh_material.id"]
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.Index("idx_sds_section8_jsoh_cas_sds_id", "sds_id"),
        sa.Index(
            "idx_sds_section8_jsoh_cas_sds_section8_jsoh_material_id",
            "sds_section8_jsoh_material_id",
        ),
        sa.Index("idx_sds_section8_jsoh_cas_cas_number", "cas_number"),
    )

    op.create_table(
        "sds_section8_dnel_dmel_material",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column("sds_section8_dnel_dmel_id", sa.Integer(), nullable=False),
        sa.Column("material_name", sa.String(), server_default="", nullable=False,),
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
        sa.ForeignKeyConstraint(
            ["sds_section8_dnel_dmel_id"], ["sds_section8_dnel_dmel.id"]
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.Index("idx_sds_section8_dnel_dmel_material_sds_id", "sds_id"),
        sa.Index(
            "idx_sds_section8_dnel_dmel_material_sds_section8_dnel_dmel_id",
            "sds_section8_dnel_dmel_id",
        ),
        sa.Index("idx_sds_section8_dnel_dmel_material_material_name", "material_name"),
    )

    op.create_table(
        "sds_section8_dnel_dmel_cas",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column("sds_section8_dnel_dmel_material_id", sa.Integer(), nullable=False),
        sa.Column("cas_number", sa.String(), server_default="", nullable=False,),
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
        sa.ForeignKeyConstraint(
            ["sds_section8_dnel_dmel_material_id"],
            ["sds_section8_dnel_dmel_material.id"],
        ),
        sa.PrimaryKeyConstraint("id"),
        sa.Index("idx_sds_section8_dnel_dmel_cas_sds_id", "sds_id"),
        sa.Index(
            "idx_sds_section8_dnel_dmel_cas_material_id",
            "sds_section8_dnel_dmel_material_id",
        ),
        sa.Index("idx_sds_section8_dnel_dmel_cas_cas_number", "cas_number"),
    )

    pass


def downgrade():
    op.drop_table("sds_section8_dnel_dmel_cas")
    op.drop_table("sds_section8_dnel_dmel_material")
    op.drop_table("sds_section8_jsoh_cas")
    op.drop_table("sds_section8_jsoh_material")
    op.drop_table("sds_section8_acgih_cas")
    op.drop_table("sds_section8_acgih_material")
    pass
