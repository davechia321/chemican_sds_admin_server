"""add create simple permission

Revision ID: 40744b04f036
Revises: 00d8a21ed605
Create Date: 2024-04-10 13:17:46.872352

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '40744b04f036'
down_revision = '00d8a21ed605'
branch_labels = None
depends_on = None


# ユーザー（編集者）
general_user_editor_id = 90
# ユーザー（管理者）
general_user_admin_id = 100

def upgrade():
    op.execute("INSERT INTO m_permission (id, name) VALUES ('CREATE_SIMPLE_DOWNLOAD', 'CREATE SIMPLE ダウンロード');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_editor_id}, 'CREATE_SIMPLE_DOWNLOAD');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'CREATE_SIMPLE_DOWNLOAD');")
    pass

def downgrade():
    op.execute("DELETE FROM role_permission WHERE permission_id = 'CREATE_SIMPLE_DOWNLOAD';")
    op.execute("DELETE FROM m_permission WHERE id = 'CREATE_SIMPLE_DOWNLOAD';")
    pass
