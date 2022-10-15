"""add subscription_id column to company table

Revision ID: ff759ebb210f
Revises: d1e5391baa24
Create Date: 2022-09-05 22:20:54.171521

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "ff759ebb210f"
down_revision = "d1e5391baa24"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "company",
        sa.Column(
            "subscription_id",
            sa.String(45),
            server_default="",
            nullable=False,
        ),
    )
    op.create_index(
        op.f("ix_company_subscription_id"),
        "company",
        ["subscription_id"],
        unique=False,
    )
    pass


def downgrade():
    op.drop_index(op.f("ix_company_subscription_id"), table_name="company")
    op.drop_column("company", "subscription_id")
    pass
