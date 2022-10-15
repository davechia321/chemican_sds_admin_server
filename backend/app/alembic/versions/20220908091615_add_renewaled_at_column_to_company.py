"""add renewaled at column to company

Revision ID: dc5ad6042e02
Revises: ff759ebb210f
Create Date: 2022-09-08 09:16:15.660205

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "dc5ad6042e02"
down_revision = "ff759ebb210f"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "company",
        sa.Column(
            "renewed_at",
            sa.DateTime(),
            nullable=True,
            default=None,
        ),
    )
    pass


def downgrade():
    op.drop_column("company", "subscription_id")
    pass
