"""att_country_column_to_file_table

Revision ID: 0c0bcd8c282f
Revises: 77899f6f3292
Create Date: 2022-10-20 16:46:31.440492

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "0c0bcd8c282f"
down_revision = "77899f6f3292"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "file",
        sa.Column(
            "country",
            sa.String(10),
            nullable=True,
            default=None,
        ),
    )
    pass


def downgrade():
    op.drop_column("file", "country")
    pass
