"""add_note_to_file_table

Revision ID: 48909cb148ee
Revises: a46184c57926
Create Date: 2022-10-26 00:17:04.303912

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "48909cb148ee"
down_revision = "a46184c57926"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "file",
        sa.Column(
            "note",
            sa.Text,
            nullable=False,
            server_default="",
        ),
    )
    pass


def downgrade():
    op.drop_column("file", "note")
    pass
