"""add_origin_name_to_sds

Revision ID: 72645c8d19bc
Revises: 9d525020f525
Create Date: 2023-09-28 17:02:06.074816

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '72645c8d19bc'
down_revision = '9d525020f525'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds", sa.Column("original_name", sa.String(), server_default="",),
    )
    op.create_index(op.f("idx_original_name"), "sds", ["original_name"], unique=False)
    op.execute(
        'UPDATE sds SET original_name = name;'  # noqa
    )
    pass


def downgrade():
    op.drop_column("sds", "original_name")
    pass
