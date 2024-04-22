"""change_regulation

Revision ID: 5b76785d186d
Revises: 62f96b70c03e
Create Date: 2024-04-21 11:57:27.776967

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '5b76785d186d'
down_revision = '62f96b70c03e'
branch_labels = None
depends_on = None


def upgrade():
    op.execute(f"INSERT INTO m_regulation (id, name) VALUES (200020036, 'エポキシ樹脂の硬化剤による健康障害防止');")
    op.execute(f"UPDATE sds_section15 SET law_id = 100020000, regulation1_id = 200020036 WHERE law_id = 100250000 AND regulation1_id = 200250000;")
    pass


def downgrade():
    op.execute(f"UPDATE sds_section15 SET law_id = 100250000, regulation1_id = 200250000 WHERE law_id = 100020000 AND regulation1_id = 200020036;")
    op.execute(f"DELETE FROM m_regulation WHERE id = 200020036")
    pass
