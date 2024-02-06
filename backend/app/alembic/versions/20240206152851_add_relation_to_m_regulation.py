"""add_relation_to_m_regulation

Revision ID: 291358b87965
Revises: d509c9aa6471
Create Date: 2024-02-06 15:28:51.729323

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '291358b87965'
down_revision = 'd509c9aa6471'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "m_regulation",
        sa.Column(
            "law_id",
            sa.Integer(),
            sa.ForeignKey("m_law.id"),
            index=True,
            server_default="0",
            nullable=False,
        ),
    )
    op.execute("""
UPDATE m_regulation
SET law_id = FLOOR((id - (FLOOR(id / 100000000)*100000000 - 100000000)) / 10000) * 10000
WHERE id != 0;
               """)
    pass


def downgrade():
    op.drop_column("m_regulation", "law_id")
    pass
