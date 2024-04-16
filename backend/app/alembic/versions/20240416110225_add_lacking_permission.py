"""add_lacking_permission

Revision ID: ec489908461b
Revises: 43db21134012
Create Date: 2024-04-16 11:02:25.321011

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'ec489908461b'
down_revision = '43db21134012'
branch_labels = None
depends_on = None

# ユーザー管理者
user_admin = 100

# ユーザー編集者
user_editor = 90

def upgrade():
    op.execute("INSERT INTO m_permission (id, name) VALUES ('CHECK_LIST_CREATE', 'チェックリスト作成');")
    op.execute("INSERT INTO m_permission (id, name) VALUES ('CHECK_LIST_EDIT', 'チェックリスト編集');")
    op.execute("INSERT INTO m_permission (id, name) VALUES ('CHECK_LIST_DELETE', 'チェックリスト削除');")
    op.execute("INSERT INTO m_permission (id, name) VALUES ('COMPANY_DELETE', '会社情報削除');")

    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({user_admin}, 'CHECK_LIST_CREATE');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({user_admin}, 'CHECK_LIST_EDIT');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({user_admin}, 'CHECK_LIST_DELETE');")

    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({user_editor}, 'CHECK_LIST_CREATE');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({user_editor}, 'CHECK_LIST_EDIT');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({user_editor}, 'CHECK_LIST_DELETE');")

    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({user_admin}, 'COMPANY_DELETE');")
    pass


def downgrade():
    op.execute(f"DELETE FROM role_permission WHERE role_id = {user_admin} AND permission_id = 'COMPANY_DELETE';")

    op.execute(f"DELETE FROM role_permission WHERE role_id = {user_admin} AND permission_id = 'CHECK_LIST_CREATE';")
    op.execute(f"DELETE FROM role_permission WHERE role_id = {user_admin} AND permission_id = 'CHECK_LIST_EDIT';")
    op.execute(f"DELETE FROM role_permission WHERE role_id = {user_admin} AND permission_id = 'CHECK_LIST_DELETE';")

    op.execute(f"DELETE FROM role_permission WHERE role_id = {user_editor} AND permission_id = 'CHECK_LIST_CREATE';")
    op.execute(f"DELETE FROM role_permission WHERE role_id = {user_editor} AND permission_id = 'CHECK_LIST_EDIT';")
    op.execute(f"DELETE FROM role_permission WHERE role_id = {user_editor} AND permission_id = 'CHECK_LIST_DELETE';")

    op.execute("DELETE FROM m_permission WHERE id = 'CHECK_LIST_CREATE';")
    op.execute("DELETE FROM m_permission WHERE id = 'CHECK_LIST_EDIT';")
    op.execute("DELETE FROM m_permission WHERE id = 'CHECK_LIST_DELETE';")
    op.execute("DELETE FROM m_permission WHERE id = 'COMPANY_DELETE';")
    pass
