"""add_plan_to_m_plan

Revision ID: 0ad3c07dc47e
Revises: 66a0647b4860
Create Date: 2023-06-30 16:31:10.596716

"""
from alembic import op

# revision identifiers, used by Alembic.
revision = "0ad3c07dc47e"
down_revision = "66a0647b4860"
branch_labels = None
depends_on = None


def upgrade():
    op.execute(
        """
        INSERT INTO m_plan (id, name, created_at, updated_at)
        VALUES (4000, 'エンタープライズプラン', '2022-09-01 00:00:00', '2022-09-01 00:00:00');
        """
    )
    op.execute(
        """
        UPDATE m_plan SET name = 'ビジネスプラン' WHERE id = 3000;
        """
    )
    op.execute(
        """
        UPDATE m_plan SET name = 'グロースプラン' WHERE id = 2000;
        """
    )
    op.execute("UPDATE company SET plan_id = 4000 WHERE plan_id = 3000;")
    op.execute("UPDATE company SET plan_id = 3000 WHERE plan_id = 2000;")
    pass


def downgrade():
    op.execute("UPDATE company SET plan_id = 2000 WHERE plan_id = 3000;")
    op.execute("UPDATE company SET plan_id = 3000 WHERE plan_id = 4000;")
    op.execute(
        """
        UPDATE m_plan SET name = 'ビジネスプラン' WHERE id = 2000;
        """
    )
    op.execute(
        """
        UPDATE m_plan SET name = 'エンタープライズプラン' WHERE id = 3000;
        """
    )
    op.execute("DELETE FROM m_plan WHERE id=4000;")
    pass
