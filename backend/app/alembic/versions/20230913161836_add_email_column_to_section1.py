"""add_email_column_to_section1

Revision ID: 1b183dd16b0b
Revises: 4a9ccb28e1a9
Create Date: 2023-06-06 16:18:36.469963

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "1b183dd16b0b"
down_revision = "4a9ccb28e1a9"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds_section1_manufacturer",
        sa.Column("email", sa.String(), nullable=False, server_default=""),
    )
    op.add_column(
        "sds_section1_importer",
        sa.Column("email", sa.String(), nullable=False, server_default=""),
    )
    pass


def downgrade():
    op.drop_column("sds_section1_manufacturer", "email")
    op.drop_column("sds_section1_importer", "email")
    pass
