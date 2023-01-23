"""create_assistant_cross_check_log_table

Revision ID: 156e969287e6
Revises: 901a93c73d3d
Create Date: 2023-01-23 11:28:43.605885

"""
from datetime import datetime

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "156e969287e6"
down_revision = "901a93c73d3d"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "assistant_log_cross_check",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("user_id", sa.String(45), nullable=False, default=""),
        sa.Column("sds_id", sa.String(45), nullable=False, default=""),
        sa.Column("started_at", sa.DateTime(), nullable=False, default=datetime.now(),),
        sa.Column("ended_at", sa.DateTime(), nullable=True, default=None,),
        sa.Column("created_at", sa.DateTime(), nullable=False, default=None,),
        sa.Column(
            "updated_at",
            sa.DateTime(),
            nullable=False,
            onupdate=datetime.now(),
            default=datetime.now(),
        ),
        sa.Column("deleted_at", sa.DateTime(), nullable=True, server_default=None,),
        sa.ForeignKeyConstraint(["user_id"], ["user.uuid"]),
        sa.ForeignKeyConstraint(["sds_id"], ["sds.uuid"]),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        op.f("idx_assistant_log_cross_check_user_id"),
        "assistant_log_cross_check",
        ["user_id"],
        unique=False,
    )
    op.create_index(
        op.f("idx_assistant_log_cross_check_sds_id"),
        "assistant_log_cross_check",
        ["sds_id"],
        unique=False,
    )
    pass


def downgrade():
    op.drop_index(
        op.f("idx_assistant_log_cross_check_sds_id"),
        table_name="assistant_log_cross_check",
    )
    op.drop_index(
        op.f("idx_assistant_log_cross_check_user_id"),
        table_name="assistant_log_cross_check",
    )
    op.drop_table("assistant_log_cross_check")
    pass
