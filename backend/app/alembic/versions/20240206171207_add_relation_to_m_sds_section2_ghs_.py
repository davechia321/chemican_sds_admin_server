"""add_relation_to_m_sds_section2_ghs_category

Revision ID: b1c51d61c917
Revises: 291358b87965
Create Date: 2024-02-06 17:12:07.790633

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'b1c51d61c917'
down_revision = '291358b87965'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "m_sds_section2_ghs_category",
        sa.Column(
            "item_id",
            sa.Integer(),
            sa.ForeignKey("m_sds_section2_ghs_item.id"),
            index=True,
            server_default="0",
            nullable=False,
        ),
    )
    op.execute("""
UPDATE m_sds_section2_ghs_category
SET item_id = FLOOR((id - (FLOOR(id / 1000000)*1000000 - 1000000)) / 1000) * 1000
WHERE id != 0 AND id != 9999999;
               """)


def downgrade():
    op.drop_column("m_sds_section2_ghs_category", "item_id")

