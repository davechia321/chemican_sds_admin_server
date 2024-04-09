"""insert_regulation_data_to_sds_section15

Revision ID: 00d8a21ed605
Revises: a71ecf07d1ce
Create Date: 2024-04-09 10:14:10.699070

"""
from alembic import op


# revision identifiers, used by Alembic.
revision = '00d8a21ed605'
down_revision = 'a71ecf07d1ce'
branch_labels = None
depends_on = None


def upgrade():
    op.execute(f"INSERT INTO m_regulation (id, name) VALUES (200020032, '皮膚等障害化学物質等(規則 第594条の2 第1項)');")
    pass


def downgrade():
    op.execute(f"DELETE FROM m_regulation WHERE id = 200020032")
    pass
