"""create_assistant_log_table

Revision ID: ec3c2bd2cf18
Revises: 0da55388c0de
Create Date: 2022-12-13 00:08:39.113393

"""
from datetime import datetime

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "ec3c2bd2cf18"
down_revision = "0da55388c0de"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "assistant_log",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("user_id", sa.String(45), nullable=False, default=""),
        sa.Column("file_id", sa.String(45), nullable=False, default=""),
        sa.Column(
            "started_at",
            sa.DateTime(),
            nullable=False,
            default=datetime.now(),
        ),
        sa.Column(
            "ended_at",
            sa.DateTime(),
            nullable=True,
            default=None,
        ),
        sa.Column(
            "created_at",
            sa.DateTime(),
            nullable=False,
            default=None,
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(),
            nullable=False,
            onupdate=datetime.now(),
            default=datetime.now(),
        ),
        sa.Column(
            "deleted_at",
            sa.DateTime(),
            nullable=True,
            server_default=None,
        ),
        sa.ForeignKeyConstraint(["user_id"], ["user.uuid"]),
        sa.ForeignKeyConstraint(["file_id"], ["file.uuid"]),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_unique_constraint(
        "uq_assistant_log_user_id_file_id",
        "assistant_log",
        ["user_id", "file_id"],
    )
    op.create_index(
        op.f("idx_assistant_log_user_id"), "assistant_log", ["user_id"], unique=False
    )
    op.create_index(
        op.f("idx_assistant_log_file_id"), "assistant_log", ["file_id"], unique=False
    )
    pass


def downgrade():
    # op.drop_constraint(
    #     op.f("uq_assistant_log_user_id_file_id"), table_name="assistant_log"
    # )
    op.drop_index(op.f("idx_assistant_log_file_id"), table_name="assistant_log")
    op.drop_index(op.f("idx_assistant_log_user_id"), table_name="assistant_log")
    op.drop_table("assistant_log")
    pass
