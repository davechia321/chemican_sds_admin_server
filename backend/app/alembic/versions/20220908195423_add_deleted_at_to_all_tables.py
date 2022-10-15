"""add deleted at to all tables

Revision ID: 17194fcdb997
Revises: dc5ad6042e02
Create Date: 2022-09-08 19:54:23.569425

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "17194fcdb997"
down_revision = "dc5ad6042e02"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "company",
        sa.Column(
            "deleted_at",
            sa.DateTime(),
            nullable=True,
            default=None,
        ),
    )
    op.add_column(
        "user",
        sa.Column(
            "deleted_at",
            sa.DateTime(),
            nullable=True,
            default=None,
        ),
    )
    op.add_column(
        "m_plan",
        sa.Column(
            "deleted_at",
            sa.DateTime(),
            nullable=True,
            default=None,
        ),
    )
    pass


def downgrade():
    op.drop_column("company", "deleted_at")
    op.drop_column("user", "deleted_at")
    op.drop_column("m_plan", "deleted_at")
    pass
