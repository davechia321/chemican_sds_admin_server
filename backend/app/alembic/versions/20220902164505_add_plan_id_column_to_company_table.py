"""add_plan_id_column_to_company_table

Revision ID: d1e5391baa24
Revises: b12df6b415cf
Create Date: 2022-09-02 16:45:05.261146

"""
from alembic import op
import sqlalchemy as sa

from app.constant.enum import PlanId

# revision identifiers, used by Alembic.
revision = 'd1e5391baa24'
down_revision = 'b12df6b415cf'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        'company',
        sa.Column(
            'plan_id',
            sa.INTEGER,
            sa.ForeignKey('m_plan.id'),
            server_default=f"{PlanId.NOT_SUBSCRIBED}",
        )
    )
    pass


def downgrade():
    op.drop_column('company', 'plan_id')
    pass
