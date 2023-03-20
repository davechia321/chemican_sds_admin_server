"""create_assistant_log_section8_table

Revision ID: 4ae9e6544e6f
Revises: f155034e1bab
Create Date: 2023-03-16 09:18:57.027609

"""
from datetime import datetime

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "4ae9e6544e6f"
down_revision = "f155034e1bab"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "assistant_log_section8",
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
        sa.Index("idx_assistant_log_section8_user_id", "user_id"),
        sa.Index("idx_assistant_log_section8_sds_id", "sds_id"),
    )
    pass


def downgrade():
    op.drop_table("assistant_log_section8")
    pass
