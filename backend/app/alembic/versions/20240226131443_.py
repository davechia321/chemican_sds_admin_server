"""

Revision ID: eaaf44403fc5
Revises: aa7c3b427892
Create Date: 2024-02-26 13:14:43.770315

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'eaaf44403fc5'
down_revision = 'aa7c3b427892'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds_section15",
        sa.Column(
            "text",
            sa.String(),
            index=False,
            server_default="",
            nullable=False,
            comment="Document AIで取得したraw dataを格納する",
        ),
    )
    pass


def downgrade():
    op.drop_column("sds_section15", "text")
    pass
