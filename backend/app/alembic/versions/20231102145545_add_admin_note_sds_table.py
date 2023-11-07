"""add_admin_note_sds_table

Revision ID: 5ab2af2d1f11
Revises: da231126feb6
Create Date: 2023-11-02 14:55:45.765641

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '5ab2af2d1f11'
down_revision = 'da231126feb6'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds",
        sa.Column(
            "admin_note",
            sa.String(),
            server_default="",
            nullable=False,
            index=True,
        ),
    )
    op.execute(
        'UPDATE sds SET admin_note = note;'  # noqa
    )
    op.execute(
        "UPDATE sds SET note = '';"  # noqa
    )
    pass


def downgrade():
    op.execute(
        'UPDATE sds SET note = admin_note;'  # noqa
    )
    op.drop_column("sds", "admin_note")
    pass
