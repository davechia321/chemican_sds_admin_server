"""add_log_sds_tag

Revision ID: 386125948789
Revises: 82777e22c30a
Create Date: 2024-03-12 23:05:48.758222

"""
import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = '386125948789'
down_revision = '82777e22c30a'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "sds_tag",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("company_id", sa.String(45), nullable=False, default=""),
        sa.Column("sds_id", sa.String(45), nullable=False, default=""),
        sa.Column("tag_id", sa.Integer(), nullable=False, default=0),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("idx_sds_tag_sds_id"), "sds_tag", ["sds_id"], unique=False)
    op.create_index(op.f("idx_sds_tag_tag_id"), "sds_tag", ["tag_id"], unique=False)


def downgrade():
    op.drop_table("sds_tag")