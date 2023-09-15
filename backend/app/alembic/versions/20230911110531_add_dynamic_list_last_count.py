"""

Revision ID: 4a9ccb28e1a9
Revises: 3e753a343290
Create Date: 2023-09-11 11:05:31.427024

"""
import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = '4a9ccb28e1a9'
down_revision = '3e753a343290'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "dynamic_list", sa.Column("last_count", sa.Integer, nullable=False, server_default="0",),
    )

def downgrade():
    op.drop_column("dynamic_list", "last_count")
    pass
