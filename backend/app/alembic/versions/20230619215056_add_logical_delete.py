"""add_logical_delete

Revision ID: eb712a4dbf9d
Revises: ff673cc99c3b
Create Date: 2023-06-19 21:50:56.170870

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "eb712a4dbf9d"
down_revision = "ff673cc99c3b"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "assistant_log_cannot_analysis",
        sa.Column("deleted_at", sa.DateTime(), nullable=True, server_default=None,),
    )
    op.add_column(
        "assistant_log_assort",
        sa.Column("deleted_at", sa.DateTime(), nullable=True, server_default=None,),
    )
    op.execute(
        "CREATE UNIQUE INDEX unique_assistant_log_user_id_sds_id ON assistant_log (user_id, sds_id) WHERE deleted_at IS NULL;"
    )
    op.execute(
        "CREATE UNIQUE INDEX unique_assistant_log_cross_check_user_id_sds_id ON assistant_log_cross_check (user_id, sds_id) WHERE deleted_at IS NULL;"
    )
    op.execute(
        "CREATE UNIQUE INDEX unique_sds_type_sds_id ON sds_type (sds_id) WHERE deleted_at IS NULL;"
    )
    op.execute(
        "CREATE UNIQUE INDEX unique_assistant_log_cannot_analysis_sds_id ON assistant_log_cannot_analysis (sds_id) WHERE deleted_at IS NULL;"
    )
    pass


def downgrade():
    op.drop_index("unique_assistant_log_user_id_sds_id", "assistant_log")
    op.drop_index(
        "unique_assistant_log_cross_check_user_id_sds_id", "assistant_log_cross_check"
    )
    op.drop_index(
        "unique_assistant_log_cannot_analysis_sds_id", "assistant_log_cannot_analysis"
    )
    op.drop_index("unique_sds_type_sds_id", "sds_type")
    op.drop_column("assistant_log_assort", "deleted_at")
    op.drop_column("assistant_log_cannot_analysis", "deleted_at")
    pass
