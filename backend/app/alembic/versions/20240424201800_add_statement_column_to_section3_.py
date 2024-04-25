"""add_statement_column_to_section3_material

Revision ID: 39d07700ba77
Revises: b180b4bf04d6
Create Date: 2024-04-24 20:18:00.844958

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '39d07700ba77'
down_revision = 'b180b4bf04d6'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds_section3_material",
        sa.Column(
            "is_statement",
            sa.Boolean(),
            nullable=False,
            default=True,
        ),
    )
    pass


def downgrade():
    pass

