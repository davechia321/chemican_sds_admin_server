"""add_regulation_m_regulation

Revision ID: 0e38b581d089
Revises: 40744b04f036
Create Date: 2024-04-14 20:02:54.150568

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '0e38b581d089'
down_revision = '40744b04f036'
branch_labels = None
depends_on = None


def upgrade():
    op.execute(f"INSERT INTO m_regulation (id, name) VALUES (200020033, 'エポキシ樹脂の硬化剤による健康障害防止');")
    pass


def downgrade():
    op.execute(f"DELETE FROM m_regulation WHERE id = 200020033")
    pass
