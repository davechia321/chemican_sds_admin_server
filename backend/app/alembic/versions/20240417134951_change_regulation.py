"""change_regulation

Revision ID: ded27174327a
Revises: ec489908461b
Create Date: 2024-04-17 13:49:51.801545

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'ded27174327a'
down_revision = 'ec489908461b'
branch_labels = None
depends_on = None


def upgrade():
    op.execute(f"DELETE FROM sds_section15 WHERE regulation1_id = 200020033 AND law_id = 200020000")
    op.execute(f"DELETE FROM m_regulation WHERE id = 200020033")
    pass


def downgrade():
    op.execute(f"INSERT INTO m_regulation (id, name) VALUES (200020033, 'エポキシ樹脂の硬化剤による健康障害防止');")
    pass
