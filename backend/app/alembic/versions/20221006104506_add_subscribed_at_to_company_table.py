"""add_subscribed_at_to_company_table

Revision ID: 200c32ea9f2d
Revises: 17194fcdb997
Create Date: 2022-10-06 10:45:06.609935

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "200c32ea9f2d"
down_revision = "17194fcdb997"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "company",
        sa.Column(
            "subscribed_at",
            sa.DateTime(),
            nullable=True,
            default=None,
        ),
    )
    pass


def downgrade():
    op.drop_column("company", "subscribed_at")
    pass
