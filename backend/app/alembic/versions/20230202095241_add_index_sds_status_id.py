"""add_index_sds_status_id

Revision ID: d382b3363440
Revises: 892dc248f8e7
Create Date: 2023-02-02 09:52:41.612123

"""
from alembic import op


# revision identifiers, used by Alembic.
revision = "d382b3363440"
down_revision = "892dc248f8e7"
branch_labels = None
depends_on = None


def upgrade():
    op.create_index(
        op.f("idx_sds_status_id"), "sds", ["status_id"], unique=False,
    )
    pass


def downgrade():
    op.drop_index(
        op.f("idx_sds_status_id"), table_name="status_id",
    )
    pass
