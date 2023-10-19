"""change default created_at and updated_at

Revision ID: e04973ed1544
Revises: 72645c8d19bc
Create Date: 2023-10-11 00:37:21.668113

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql
from sqlalchemy.sql.functions import current_timestamp

# revision identifiers, used by Alembic.
revision = 'e04973ed1544'
down_revision = '72645c8d19bc'
branch_labels = None
depends_on = None


def upgrade():
    op.alter_column('assistant_log', 'created_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    comment='登録日時',
                    server_default=current_timestamp())
    op.alter_column('assistant_log', 'updated_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    nullable=False,
                    comment='最終更新日時',
                    server_default=current_timestamp())
    op.alter_column('assistant_log_assort', 'created_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    comment='登録日時',
                    server_default=current_timestamp())
    op.add_column('assistant_log_assort', sa.Column(
        'updated_at',
        postgresql.TIMESTAMP(timezone=False),
        nullable=False,
        comment='最終更新日時',
        server_default=current_timestamp()))
    op.alter_column('assistant_log_cannot_analysis', 'created_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    comment='登録日時',
                    server_default=current_timestamp())
    op.add_column('assistant_log_cannot_analysis', sa.Column(
        'updated_at',
        postgresql.TIMESTAMP(timezone=False),
        nullable=False,
        comment='最終更新日時',
        server_default=current_timestamp()))
    op.alter_column('assistant_log_cross_check', 'created_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    comment='登録日時',
                    server_default=current_timestamp())
    op.alter_column('assistant_log_cross_check', 'updated_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    nullable=False,
                    comment='最終更新日時',
                    server_default=current_timestamp())
    op.alter_column('assistant_log_cross_check_comment', 'created_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    comment='登録日時',
                    server_default=current_timestamp())
    op.add_column('assistant_log_cross_check_comment', sa.Column(
        'updated_at',
        postgresql.TIMESTAMP(timezone=False),
        nullable=False,
        comment='最終更新日時',
        server_default=current_timestamp()))
    op.alter_column('assistant_log_section8', 'created_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    comment='登録日時',
                    server_default=current_timestamp())
    op.alter_column('assistant_log_section8', 'updated_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    nullable=False,
                    comment='最終更新日時',
                    server_default=current_timestamp())
    op.alter_column('company', 'created_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    comment='登録日時',
                    server_default=current_timestamp())
    op.alter_column('company', 'updated_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    nullable=False,
                    comment='最終更新日時',
                    server_default=current_timestamp())
    op.alter_column('dynamic_list', 'created_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    comment='登録日時',
                    server_default=current_timestamp())
    op.alter_column('dynamic_list', 'updated_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    nullable=False,
                    comment='最終更新日時',
                    server_default=current_timestamp())
    op.alter_column('dynamic_list_result', 'created_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    comment='登録日時',
                    server_default=current_timestamp())
    op.alter_column('dynamic_list_result', 'updated_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    nullable=False,
                    comment='最終更新日時',
                    server_default=current_timestamp())
    op.alter_column('m_plan', 'created_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    comment='登録日時',
                    server_default=current_timestamp())
    op.alter_column('m_plan', 'updated_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    nullable=False,
                    comment='最終更新日時',
                    server_default=current_timestamp())
    op.alter_column('m_role', 'created_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    comment='登録日時',
                    server_default=current_timestamp())
    op.alter_column('m_role', 'updated_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    nullable=False,
                    comment='最終更新日時',
                    server_default=current_timestamp())
    op.alter_column('m_status', 'created_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    comment='登録日時',
                    server_default=current_timestamp())
    op.alter_column('m_status', 'updated_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    nullable=False,
                    comment='最終更新日時',
                    server_default=current_timestamp())
    op.alter_column('sds', 'created_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    comment='登録日時',
                    server_default=current_timestamp())
    op.alter_column('sds', 'updated_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    nullable=False,
                    comment='最終更新日時',
                    server_default=current_timestamp())
    op.alter_column('user', 'created_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    comment='登録日時',
                    server_default=current_timestamp())
    op.alter_column('user', 'updated_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    nullable=False,
                    comment='最終更新日時',
                    server_default=current_timestamp())
    op.alter_column('whitelist_ip', 'created_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    comment='登録日時',
                    server_default=current_timestamp())
    op.alter_column('whitelist_ip', 'updated_at',
                    type_=postgresql.TIMESTAMP(timezone=False),
                    nullable=False,
                    comment='最終更新日時',
                    server_default=current_timestamp())
    # assistant_log_assort, assistant_log_cannot_analysis, assistant_log_cross_check_comment は
    # 新規に updated_at カラムが作成されるため、current_timestamp ではなく created_at で上書きする
    op.execute("ALTER TABLE assistant_log_assort DISABLE TRIGGER trigger_assistant_log_assort_updated_at;")
    op.execute("UPDATE assistant_log_assort SET updated_at = created_at;")
    op.execute("ALTER TABLE assistant_log_assort ENABLE TRIGGER trigger_assistant_log_assort_updated_at;")

    op.execute("ALTER TABLE assistant_log_cannot_analysis DISABLE TRIGGER trigger_assistant_log_cannot_analysis_updated_at;")
    op.execute("UPDATE assistant_log_cannot_analysis SET updated_at = created_at;")
    op.execute("ALTER TABLE assistant_log_cannot_analysis ENABLE TRIGGER trigger_assistant_log_cannot_analysis_updated_at;")

    # assistant_log_cross_check_comment にはもともと trigger が存在していなかったため trigger を作成する
    # op.execute("ALTER TABLE assistant_log_cross_check_comment DISABLE TRIGGER trigger_assistant_log_cannot_analysis_updated_at;")
    op.execute("UPDATE assistant_log_cross_check_comment SET updated_at = created_at;")
    # op.execute("ALTER TABLE assistant_log_cross_check_comment ENABLE TRIGGER trigger_assistant_log_cannot_analysis_updated_at;")
    op.execute("CREATE TRIGGER trigger_assistant_log_cross_check_comment_updated_at BEFORE UPDATE ON assistant_log_cross_check_comment FOR EACH ROW EXECUTE PROCEDURE set_updated_at();")

    pass


def downgrade():
    op.alter_column('whitelist_ip', 'created_at',
                    type_=postgresql.TIMESTAMP(),
                    comment=None,
                    server_default=None)
    op.alter_column('whitelist_ip', 'updated_at',
                    type_=postgresql.TIMESTAMP(),
                    nullable=False,
                    comment=None,
                    server_default=None)
    op.alter_column('user', 'created_at',
                    type_=postgresql.TIMESTAMP(),
                    comment=None,
                    server_default=None)
    op.alter_column('user', 'updated_at',
                    type_=postgresql.TIMESTAMP(),
                    nullable=False,
                    comment=None,
                    server_default=None)
    op.alter_column('sds', 'created_at',
                    type_=postgresql.TIMESTAMP(),
                    comment=None,
                    server_default=None)
    op.alter_column('sds', 'updated_at',
                    type_=postgresql.TIMESTAMP(),
                    nullable=False,
                    comment=None,
                    server_default=None)
    op.alter_column('m_status', 'created_at',
                    type_=postgresql.TIMESTAMP(),
                    comment=None,
                    server_default=None)
    op.alter_column('m_status', 'updated_at',
                    type_=postgresql.TIMESTAMP(),
                    nullable=False,
                    comment=None,
                    server_default=None)
    op.alter_column('m_role', 'created_at',
                    type_=postgresql.TIMESTAMP(),
                    comment=None,
                    server_default=None)
    op.alter_column('m_role', 'updated_at',
                    type_=postgresql.TIMESTAMP(),
                    nullable=False,
                    comment=None,
                    server_default=None)
    op.alter_column('m_plan', 'created_at',
                    type_=postgresql.TIMESTAMP(),
                    comment=None,
                    server_default=None)
    op.alter_column('m_plan', 'updated_at',
                    type_=postgresql.TIMESTAMP(),
                    nullable=False,
                    comment=None,
                    server_default=None)
    op.alter_column('dynamic_list_result', 'created_at',
                    type_=postgresql.TIMESTAMP(),
                    comment=None,
                    server_default=None)
    op.alter_column('dynamic_list_result', 'updated_at',
                    type_=postgresql.TIMESTAMP(),
                    nullable=False,
                    comment=None,
                    server_default=None)
    op.alter_column('dynamic_list', 'created_at',
                    type_=postgresql.TIMESTAMP(),
                    comment=None,
                    server_default=None)
    op.alter_column('dynamic_list', 'updated_at',
                    type_=postgresql.TIMESTAMP(),
                    nullable=False,
                    comment=None,
                    server_default=None)
    op.alter_column('company', 'created_at',
                    type_=postgresql.TIMESTAMP(),
                    comment=None,
                    server_default=None)
    op.alter_column('company', 'updated_at',
                    type_=postgresql.TIMESTAMP(),
                    nullable=False,
                    comment=None,
                    server_default=None)
    op.alter_column('assistant_log_section8', 'created_at',
                    type_=postgresql.TIMESTAMP(),
                    comment=None,
                    server_default=None)
    op.alter_column('assistant_log_section8', 'updated_at',
                    type_=postgresql.TIMESTAMP(),
                    nullable=False,
                    comment=None,
                    server_default=None)
    op.alter_column('assistant_log_cross_check_comment', 'created_at',
                    type_=postgresql.TIMESTAMP(),
                    comment=None,
                    server_default=None)
    op.drop_column('assistant_log_cross_check_comment', 'updated_at')
    op.alter_column('assistant_log_cross_check', 'created_at',
                    type_=postgresql.TIMESTAMP(),
                    comment=None,
                    server_default=None)
    op.alter_column('assistant_log_cross_check', 'updated_at',
                    type_=postgresql.TIMESTAMP(),
                    nullable=False,
                    comment=None,
                    server_default=None)
    op.alter_column('assistant_log_cannot_analysis', 'created_at',
                    type_=postgresql.TIMESTAMP(),
                    comment=None,
                    server_default=None)
    op.drop_column('assistant_log_cannot_analysis', 'updated_at')
    op.alter_column('assistant_log_assort', 'created_at',
                    type_=postgresql.TIMESTAMP(),
                    comment=None,
                    server_default=None)
    op.drop_column('assistant_log_assort', 'updated_at')
    op.alter_column('assistant_log', 'created_at',
                    type_=postgresql.TIMESTAMP(),
                    comment=None,
                    server_default=None)
    op.alter_column('assistant_log', 'updated_at',
                    type_=postgresql.TIMESTAMP(),
                    nullable=False,
                    comment=None,
                    server_default=None)

    op.execute("DROP TRIGGER trigger_assistant_log_cross_check_comment_updated_at ON assistant_log_cross_check_comment;")

    pass
