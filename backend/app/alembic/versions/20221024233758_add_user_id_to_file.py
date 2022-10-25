"""add_user_id_to_file

Revision ID: a46184c57926
Revises: dac9d299c4a1
Create Date: 2022-10-24 23:37:58.859384

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "a46184c57926"
down_revision = "dac9d299c4a1"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "file",
        sa.Column(
            "user_id",
            sa.String,
            sa.ForeignKey("user.uuid"),
        ),
    )
    pass


def downgrade():
    op.drop_column("file", "user_id")
    pass
