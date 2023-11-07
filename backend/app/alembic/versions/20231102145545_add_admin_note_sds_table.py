"""add_admin_note_sds_table

Revision ID: 5ab2af2d1f11
Revises: 5b61055c7407
Create Date: 2023-11-02 14:55:45.765641

"""
import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = '5ab2af2d1f11'
down_revision = '5b61055c7407'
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
