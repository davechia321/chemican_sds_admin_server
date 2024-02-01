"""change_m_plan_name

Revision ID: 7d427647e573
Revises: 09ea4e79bb51
Create Date: 2024-01-30 11:12:57.779579

"""
from alembic import op


# revision identifiers, used by Alembic.
revision = '7d427647e573'
down_revision = '09ea4e79bb51'
branch_labels = None
depends_on = None


def upgrade():
    op.execute("UPDATE m_plan SET name = '特別プラン' WHERE id in (100, 300, 500, 1500, 2000, 2500, 2750);")  # noqa
    pass


def downgrade():
    op.execute("UPDATE m_plan SET name ='トライアルプラン(100枚)' WHERE id = 100;")
    op.execute("UPDATE m_plan SET name ='トライアルプラン(300枚)' WHERE id = 300;")
    op.execute("UPDATE m_plan SET name ='トライアルプラン(500枚)' WHERE id = 500;")
    op.execute("UPDATE m_plan SET name ='スタータープラン(2500枚)' WHERE id = 1500;")
    op.execute("UPDATE m_plan SET name ='グロースプラン' WHERE id = 2000;")
    op.execute("UPDATE m_plan SET name ='グロースプラン(5000枚)' WHERE id = 2500;")
    op.execute("UPDATE m_plan SET name ='グロースプラン(7500枚)' WHERE id = 2750;")
    pass
