"""add_assistant_log_cross_check_comment

Revision ID: 66a0647b4860
Revises: eb712a4dbf9d
Create Date: 2023-06-26 19:10:32.745087

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '66a0647b4860'
down_revision = 'eb712a4dbf9d'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "assistant_log_cross_check_comment",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("user_id", sa.String(), nullable=False),
        sa.Column("sds_id", sa.String(), nullable=False),
        sa.Column("assistant_log_cross_check_id", sa.Integer(), nullable=False),
        sa.Column('comment', sa.String(), nullable=False),
        sa.Column('created_at', sa.DateTime(), nullable=False),
        sa.ForeignKeyConstraint(['sds_id'], ['sds.uuid'], ),
        sa.ForeignKeyConstraint(['user_id'], ['user.uuid'], ),
        sa.ForeignKeyConstraint(['assistant_log_cross_check_id'], ['assistant_log_cross_check.id'], ),
        sa.PrimaryKeyConstraint('id'),
        sa.Index("ix_assistant_log_cross_check_comment_id", "id"),
        sa.Index("ix_assistant_log_cross_check_comment_user_id", "user_id"),
        sa.Index("ix_assistant_log_cross_check_comment_sds_id", "sds_id")
    )
    pass


def downgrade():
    op.drop_table("assistant_log_cross_check_comment")
    pass
