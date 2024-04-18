"""add_regulation_m_regulation

Revision ID: 62f96b70c03e
Revises: f8527b1701e6
Create Date: 2024-04-18 12:55:13.045571

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '62f96b70c03e'
down_revision = 'f8527b1701e6'
branch_labels = None
depends_on = None


def upgrade():
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200020033, '（2024年 4月以降対象予定）表示又は通知対象物質（名称等を表示し、又は通知すべき危険物及び有害物）_第57条・施行令第18条(別表第9) ; Chemical Substances Requiring Labeling and Delivery of Documents, etc.');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200020034, '（2025年 4月以降対象予定）表示又は通知対象物質（名称等を表示し、又は通知すべき危険物及び有害物）_第57条・施行令第18条(別表第9) ; Chemical Substances Requiring Labeling and Delivery of Documents, etc.');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200020035, '（2026年 4月以降対象予定）表示又は通知対象物質（名称等を表示し、又は通知すべき危険物及び有害物）_第57条・施行令第18条(別表第9) ; Chemical Substances Requiring Labeling and Delivery of Documents, etc.');")
    pass


def downgrade():
    op.execute("DELETE FROM m_regulation WHERE id = 200020033")
    op.execute("DELETE FROM m_regulation WHERE id = 200020034")
    op.execute("DELETE FROM m_regulation WHERE id = 200020035")
    pass
