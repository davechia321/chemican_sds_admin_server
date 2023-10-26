"""change_section9_boiling_point_parants

Revision ID: da231126feb6
Revises: 4390177519c2
Create Date: 2023-10-20 15:56:40.804249

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'da231126feb6'
down_revision = '4390177519c2'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds_section9_boiling_point",
        sa.Column(
            "sds_product_id",
            sa.Integer(),
            sa.ForeignKey("sds_product.id"),
            nullable=True,
            index=True,
        ),
    )
    op.execute(
        """
        UPDATE sds_section9_boiling_point
        SET sds_product_id = s9.sds_product_id
        FROM sds_section9_boiling_point AS s9b
        LEFT JOIN sds_section9 AS s9 ON s9.id = s9b.sds_section9_id
        """
    )
    op.drop_column("sds_section9_boiling_point", "sds_section9_id")
    pass


def downgrade():
    op.add_column(
        "sds_section9_boiling_point",
        sa.Column(
            "sds_section9_id",
            sa.Integer(),
            sa.ForeignKey("sds_section9.id"),
            nullable=True,
            index=True,
        ),
    )
    op.execute(
        """
        UPDATE sds_section9_boiling_point
        SET sds_section9_id = s9.id
        FROM sds_section9_boiling_point AS s9b
        LEFT JOIN sds_section9 AS s9 ON s9.sds_product_id = s9b.sds_product_id
        """
    )
    op.drop_column("sds_section9_boiling_point", "sds_product_id")
    pass
