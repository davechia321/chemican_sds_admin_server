"""Rename sds unit

Revision ID: 63316df52e72
Revises: f48d3bbacc40
Create Date: 2024-01-16 14:42:30.072378

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '63316df52e72'
down_revision = 'f48d3bbacc40'
branch_labels = None
depends_on = None


def upgrade():
    op.execute("UPDATE m_plan SET name = 'トライアルプラン(100件)' WHERE id = 100;")
    op.execute("UPDATE m_plan SET name = 'トライアルプラン(300件)' WHERE id = 300;")
    op.execute("UPDATE m_plan SET name = 'トライアルプラン(500件)' WHERE id = 500;")
    op.execute("UPDATE m_plan SET name = 'スタータープラン(2500件)' WHERE id = 1500;")
    op.execute("UPDATE m_plan SET name = 'グロースプラン(5000件)' WHERE id = 2500;")
    op.execute("UPDATE m_plan SET name = 'グロースプラン(7500件)' WHERE id = 2750;")
    pass


def downgrade():
    op.execute("UPDATE m_plan SET name = 'グロースプラン(7500枚)' WHERE id = 2750;")
    op.execute("UPDATE m_plan SET name = 'グロースプラン(5000枚)' WHERE id = 2500;")
    op.execute("UPDATE m_plan SET name = 'スタータープラン(2500枚)' WHERE id = 1500;")
    op.execute("UPDATE m_plan SET name = 'トライアルプラン(500枚)' WHERE id = 500;")
    op.execute("UPDATE m_plan SET name = 'トライアルプラン(300枚)' WHERE id = 300;")
    op.execute("UPDATE m_plan SET name = 'トライアルプラン(100枚)' WHERE id = 100;")
    pass
