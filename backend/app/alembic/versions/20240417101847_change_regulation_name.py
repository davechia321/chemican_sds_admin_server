"""change_regulation_name

Revision ID: f8527b1701e6
Revises: ec489908461b
Create Date: 2024-04-17 10:18:47.631383

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'f8527b1701e6'
down_revision = 'ec489908461b'
branch_labels = None
depends_on = None


def upgrade():
    op.execute("UPDATE m_regulation SET name = '粉塵障害防止規則(粉塵則・粉じん障害防止規則・粉じん則) ; Ordinance on Prevention of Hazards due to Dust' WHERE id = 200020016")
    op.execute("UPDATE m_regulation SET name = '表示又は通知対象物質（名称等を表示し、又は通知すべき危険物及び有害物）_第57条・施行令第18条(別表第9) ; Chemical Substances Requiring Labeling and Delivery of Documents, etc.' WHERE id = 200020004")
    pass


def downgrade():
    op.execute("UPDATE m_regulation SET name = '粉塵障害防止規則 ; Ordinance on Prevention of Hazards due to Dust' WHERE id = 200020016")
    op.execute("UPDATE m_regulation SET name = '表示又は通知対象物質（名称等を表示し、又は通知すべき危険物及び有害物）_第57条・施行令第18条 ; Chemical Substances Requiring Labeling and Delivery of Documents, etc.' WHERE id = 200020004")
    pass
