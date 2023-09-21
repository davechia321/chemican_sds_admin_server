"""add_concentration_unit_column_to_section3

Revision ID: f531a19fb999
Revises: 1b183dd16b0b
Create Date: 2023-08-14 13:50:05.961695

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "f531a19fb999"
down_revision = "1b183dd16b0b"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds_section3",
        sa.Column(
            "concentration_inequarity_sign_min",
            sa.String(),
            nullable=False,
            server_default="",
        ),
    )
    op.add_column(
        "sds_section3",
        sa.Column(
            "concentration_inequarity_sign_max",
            sa.String(),
            nullable=False,
            server_default="",
        ),
    )
    op.add_column(
        "sds_section3",
        sa.Column("concentration_unit", sa.String(), nullable=False, server_default=""),
    )
    op.add_column(
        "sds_section3",
        sa.Column("concentration_min", sa.Float(), nullable=True, server_default=None),
    )
    op.add_column(
        "sds_section3",
        sa.Column("concentration_max", sa.Float(), nullable=True, server_default=None),
    )
    pass


def downgrade():
    op.drop_column("sds_section3", "concentration_inequarity_sign_min")
    op.drop_column("sds_section3", "concentration_inequarity_sign_max")
    op.drop_column("sds_section3", "concentration_unit")
    op.drop_column("sds_section3", "concentration_min")
    op.drop_column("sds_section3", "concentration_max")
    pass
