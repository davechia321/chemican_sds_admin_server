"""change_section9_flash_point_parants

Revision ID: 4390177519c2
Revises: e04973ed1544
Create Date: 2023-10-20 15:35:17.994633

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '4390177519c2'
down_revision = 'e04973ed1544'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds_section9_flash_point",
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
        UPDATE sds_section9_flash_point
        SET sds_product_id = s9.sds_product_id
        FROM sds_section9_flash_point AS s9f
        LEFT JOIN sds_section9 AS s9 ON s9.id = s9f.sds_section9_id
        """
    )
    op.drop_column("sds_section9_flash_point", "sds_section9_id")
    pass


def downgrade():
    op.add_column(
        "sds_section9_flash_point",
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
        UPDATE sds_section9_flash_point
        SET sds_section9_id = s9.id
        FROM sds_section9_flash_point AS s9b
        LEFT JOIN sds_section9 AS s9 ON s9.sds_product_id = s9b.sds_product_id
        """
    )
    op.drop_column("sds_section9_flash_point", "sds_product_id")
    pass