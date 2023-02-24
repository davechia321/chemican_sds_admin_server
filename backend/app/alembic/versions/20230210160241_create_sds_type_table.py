"""create_m_create_sds_type_table

Revision ID: daee97b70db6
Revises: d705656e943c
Create Date: 2023-02-10 16:02:41.762363

"""
from datetime import datetime

from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql.functions import current_timestamp


# revision identifiers, used by Alembic.
revision = "daee97b70db6"
down_revision = "d705656e943c"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "sds_type",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column(
            "sds_id", sa.String(45), nullable=False, server_default="", unique=True
        ),
        sa.Column("language_id", sa.Integer(), nullable=False, server_default="44"),
        sa.Column("is_embedded", sa.Boolean(), nullable=False, server_default="FALSE"),
        sa.Column("fee", sa.Integer(), nullable=False, server_default="0"),
        sa.Column(
            "created_at",
            sa.DateTime(),
            nullable=False,
            server_default=f"{datetime.now()}",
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
        sa.ForeignKeyConstraint(["language_id"], ["m_language.id"]),
        sa.PrimaryKeyConstraint("id"),
    )

    op.create_index(
        op.f("idx_sds_type_sds_id"), "sds_type", ["sds_id"], unique=False,
    )
    op.create_index(
        op.f("idx_sds_type_is_embedded"), "sds_type", ["is_embedded"], unique=False,
    )
    op.create_index(
        op.f("idx_sds_type_language_id"), "sds_type", ["language_id"], unique=False,
    )
    op.execute(
        "INSERT INTO sds_type (sds_id, is_embedded, language_id) SELECT uuid, FALSE, '44' FROM sds;"
    )
    pass


def downgrade():
    op.drop_index(
        op.f("idx_sds_type_language_id"), table_name="sds_type",
    )
    op.drop_index(
        op.f("idx_sds_type_is_embedded"), table_name="sds_type",
    )
    op.drop_index(
        op.f("idx_sds_type_sds_id"), table_name="sds_type",
    )
    op.drop_table("sds_type")
    pass
