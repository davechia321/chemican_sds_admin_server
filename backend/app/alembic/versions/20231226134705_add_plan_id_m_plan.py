"""add_plan_id_m_plan

Revision ID: 6928b4e2ab68
Revises: 65ddefb3f57b
Create Date: 2023-12-26 13:47:05.166550

"""
from alembic import op


# revision identifiers, used by Alembic.
revision = '6928b4e2ab68'
down_revision = '65ddefb3f57b'
branch_labels = None
depends_on = None


def upgrade():
    op.execute(
        """
        INSERT INTO m_plan (id, name, created_at, updated_at)
        VALUES
            (100, 'トライアルプラン(100枚)', '2022-09-01 00:00:00', '2022-09-01 00:00:00'),
            (300, 'トライアルプラン(300枚)', '2022-09-01 00:00:00', '2022-09-01 00:00:00'),
            (500, 'トライアルプラン(500枚)', '2022-09-01 00:00:00', '2022-09-01 00:00:00'),
            (1500, 'スタータープラン(2500枚)', '2022-09-01 00:00:00', '2022-09-01 00:00:00'),
            (2500, 'グロースプラン(5000枚)', '2022-09-01 00:00:00', '2022-09-01 00:00:00'),
            (2750, 'グロースプラン(7500枚)', '2022-09-01 00:00:00', '2022-09-01 00:00:00')
        ;
        """  # noqa: E501
    )


def downgrade():
    op.execute("DELETE FROM m_plan WHERE id in (100, 300, 500, 1500, 2500, 2750);")
