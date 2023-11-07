"""add created_by

Revision ID: 5b61055c7407
Revises: da231126feb6
Create Date: 2023-10-27 23:12:49.396437

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = '5b61055c7407'
down_revision = 'da231126feb6'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column('sds', sa.Column('created_by', sa.String(), nullable=True))
    op.add_column('sds', sa.Column('created_department', sa.String(), nullable=True))
    pass


def downgrade():
    op.drop_column('sds', 'created_by')
    op.drop_column('sds', 'created_department')
    pass
