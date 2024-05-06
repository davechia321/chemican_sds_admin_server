"""
Revision ID: 76cfe2919cd8
Revises: 0945c5107b0f
Create Date: 2024-05-06 21:03:13.993901
"""

from alembic import op
import sqlalchemy as sa

# Revision identifiers, used by Alembic.
revision = '76cfe2919cd8'
down_revision = '0945c5107b0f'
branch_labels = None
depends_on = None

def upgrade():
    op.add_column(
        "sds_section3_material",
        sa.Column("is_stated", sa.Boolean(), nullable=False, server_default=sa.true()),
    )

def downgrade():
    op.drop_column("sds_section3_material", "is_stated")