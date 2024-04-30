"""add index to sds name

Revision ID: dd6e9caf5732
Revises: 5c01023f7c58
Create Date: 2024-04-29 09:14:02.475423

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'dd6e9caf5732'
down_revision = '5c01023f7c58'
branch_labels = None
depends_on = None


def upgrade():
    op.execute('CREATE INDEX idx_sds_name ON sds (name);')
    pass


def downgrade():
    op.execute('DROP INDEX idx_sds_name;')
    pass
