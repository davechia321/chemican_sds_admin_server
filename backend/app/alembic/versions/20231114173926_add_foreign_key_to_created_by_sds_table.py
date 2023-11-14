"""add_foreign_key_to_created_by_sds_table

Revision ID: 05e3d25dd26c
Revises: 20c37dbb5848
Create Date: 2023-11-14 17:39:26.951767

"""
from alembic import op


# revision identifiers, used by Alembic.
revision = '05e3d25dd26c'
down_revision = '20c37dbb5848'
branch_labels = None
depends_on = None


def upgrade():
    op.create_foreign_key(
        'sds_created_by_fkey',
        'sds', 'user',
        ['created_by'], ['uuid'],
    )
    pass


def downgrade():
    op.drop_constraint('sds_created_by_fkey', 'sds', type_='foreignkey')
    pass
