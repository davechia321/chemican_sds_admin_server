"""add_origin_name_to_sds

Revision ID: 72645c8d19bc
Revises: 9d525020f525
Create Date: 2023-09-28 17:02:06.074816

"""
import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = '72645c8d19bc'
down_revision = '9d525020f525'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds", sa.Column("replaced_name", sa.String(), server_default="",),
    )
    op.create_index(op.f("idx_replaced_name"), "sds", ["replaced_name"], unique=False)
    op.execute(
        'UPDATE sds SET replaced_name = name;'  # noqa
    )
    pass


def downgrade():
    op.drop_column("sds", "replaced_name")
    pass
