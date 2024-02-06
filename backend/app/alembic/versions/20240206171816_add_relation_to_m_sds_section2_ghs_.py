"""add_relation_to_m_sds_section2_ghs_hazard

Revision ID: b6e149b88538
Revises: b1c51d61c917
Create Date: 2024-02-06 17:18:16.058345

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'b6e149b88538'
down_revision = 'b1c51d61c917'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "m_sds_section2_ghs_hazard",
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
UPDATE m_sds_section2_ghs_hazard
SET item_id = FLOOR((id - (FLOOR(id / 1000000)*1000000 - 1000000)) / 1000) * 1000
WHERE id != 0 AND id != 9999999;
               """)


def downgrade():
    op.drop_column("m_sds_section2_ghs_hazard", "item_id")

