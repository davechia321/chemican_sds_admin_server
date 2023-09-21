"""create_sds_section9_flash_point_table

Revision ID: d27f4847e29e
Revises: da4b68d4be4f
Create Date: 2023-08-08 10:02:11.927451

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'd27f4847e29e'
down_revision = 'da4b68d4be4f'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "sds_section9_flash_point",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column(
            "sds_id",
            sa.String(),
            sa.ForeignKey("sds.uuid"),
            nullable=False,
            index=True,
        ),
        sa.Column(
            "sds_section9_id",
            sa.Integer(),
            sa.ForeignKey("sds_section9.id"),
            nullable=False,
            index=True,
        ),
        sa.Column(
            "flash_point_inequarity_sign_min",
            sa.String(),
            nullable=False,
            server_default="",
        ),
        sa.Column(
            "flash_point_inequarity_sign_max",
            sa.String(),
            nullable=False,
            server_default="",
        ),
        sa.Column("flash_point_unit", sa.String(), nullable=False, server_default=""),
        sa.Column("measurement_method", sa.String(), nullable=False, server_default=""),
        sa.Column("flash_point", sa.String(), nullable=False, server_default=""),
        sa.Column("flash_point_min", sa.Float(), nullable=False, server_default="0", index=True),
        sa.Column("flash_point_max", sa.Float(), nullable=False, server_default="0", index=True),
        sa.Column("note", sa.String(), nullable=False, server_default=""),
        sa.Column(
            "created_at",
            sa.DateTime(),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(),
            server_default=sa.text("CURRENT_TIMESTAMP"),
            nullable=False,
        ),
        sa.Column("deleted_at", sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint("id"),
    )
    op.execute(
        'CREATE TRIGGER trigger_sds_section9_flash_point_updated_at BEFORE UPDATE ON sds_section9_flash_point FOR EACH ROW EXECUTE PROCEDURE set_updated_at();'  # noqa: E501
    )
    pass


def downgrade():
    op.execute(
        "DROP TRIGGER trigger_sds_section9_flash_point_updated_at ON sds_section9_flash_point;"
    )
    op.drop_table("sds_section9_flash_point")
    pass
