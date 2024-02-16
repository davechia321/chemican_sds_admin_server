"""change_m_regulation_data

Revision ID: aa7c3b427892
Revises: 84e5875fe37d
Create Date: 2024-02-16 11:59:40.959795

"""
from alembic import op


# revision identifiers, used by Alembic.
revision = 'aa7c3b427892'
down_revision = '84e5875fe37d'
branch_labels = None
depends_on = None


def upgrade():
    op.execute("DELETE FROM m_regulation WHERE id = 200020032")  # noqa E501
    op.execute("DELETE FROM m_regulation WHERE id = 200020033")  # noqa E501


def downgrade():
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200020032, '危険有害化学物質等(規則第24条の14)') ON CONFLICT DO NOTHING")  # noqa E501
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200020033, '特定危険有害化学物質等(規則第24条の15)') ON CONFLICT DO NOTHING")  # noqa E501
