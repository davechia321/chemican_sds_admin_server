"""create tag table

Revision ID: 82777e22c30a
Revises: b55048c008da
Create Date: 2024-03-21 23:46:09.575224

"""
from datetime import datetime

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = '82777e22c30a'
down_revision = 'b55048c008da'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "tag",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("name", sa.String(45), nullable=False, default=""),
        sa.Column("company_id", sa.String(45), nullable=False, default=""),
        sa.Column(
            "created_at",
            sa.DateTime(),
            nullable=False,
            server_default=sa.func.now(),
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(),
            nullable=False,
            server_default=sa.func.now(),
        ),
        sa.Column(
            "deleted_at",
            sa.DateTime(),
            nullable=True,
            server_default=None,
        ),
        sa.ForeignKeyConstraint(["company_id"], ["company.uuid"]),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("idx_tag_name"), "tag", ["name"], unique=True)
    op.create_index(op.f("idx_tag_company_id"), "tag", ["company_id"], unique=False)


def downgrade():
    op.drop_table("tag")
