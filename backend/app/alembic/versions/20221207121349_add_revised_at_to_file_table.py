"""add_revised_at_to_file_table

Revision ID: 44e8c4453690
Revises: 9f75510e8958
Create Date: 2022-12-07 12:13:49.962451

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "44e8c4453690"
down_revision = "9f75510e8958"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "file",
        sa.Column(
            "revised_at",
            sa.Date(),
            nullable=True,
            default=None,
        ),
    )
    pass


def downgrade():
    op.drop_column("file", "revised_at")
    pass
