"""add_phone_to_company_table

Revision ID: 68d31738c0ca
Revises: 200c32ea9f2d
Create Date: 2022-10-07 17:27:19.910147

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "68d31738c0ca"
down_revision = "200c32ea9f2d"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "company",
        sa.Column(
            "phone",
            sa.String(45),
            nullable=False,
            server_default="",
        ),
    )
    pass


def downgrade():
    op.drop_column("company", "phone")
    pass
