"""add_signal_words_to_section2_label_table

Revision ID: 3566f78098a8
Revises: 92b3b1a31d76
Create Date: 2023-02-14 13:49:37.613702

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "3566f78098a8"
down_revision = "92b3b1a31d76"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds_section2_label",
        sa.Column("signal_words", sa.String(), server_default="",),
    )
    pass


def downgrade():
    op.drop_column("sds_section2_label", "signal_words")
    pass
