"""add permission data

Revision ID: 886e1dd45f3b
Revises: 386125948789
Create Date: 2024-03-23 07:10:46.773165

"""
import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = '886e1dd45f3b'
down_revision = '386125948789'
branch_labels = None
depends_on = None

# ユーザー（閲覧者）
general_user_viewer_id = 0
# ユーザー（編集者）
general_user_editor_id = 90
# ユーザー（管理者）
general_user_admin_id = 100

def upgrade():
    op.execute("INSERT INTO m_permission (id, name) VALUES ('SDS_REQUEST', 'SDS データ化依頼');")
    op.execute("INSERT INTO m_permission (id, name) VALUES ('ALLOWED_IP_ADDRESS_CREATE', '許可IPアドレス作成');")
    op.execute("INSERT INTO m_permission (id, name) VALUES ('ALLOWED_IP_ADDRESS_DELETE', '許可IPアドレス削除');")
    op.execute("INSERT INTO m_permission (id, name) VALUES ('COMPANY_EDIT', '会社情報編集');")

    # 管理者に付与
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'SDS_REQUEST');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'ALLOWED_IP_ADDRESS_CREATE');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'ALLOWED_IP_ADDRESS_DELETE');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'COMPANY_EDIT');")
    # 編集者に付与
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_editor_id}, 'SDS_REQUEST');")
    pass


def downgrade():
    op.execute("""
    DELETE FROM role_permission 
    WHERE permission_id = 'SDS_REQUEST' OR
    permission_id = 'ALLOWED_IP_ADDRESS_CREATE' OR
    permission_id = 'ALLOWED_IP_ADDRESS_DELETE' OR
    permission_id = 'COMPANY_EDIT';
    """)
    op.execute("""
    DELETE FROM m_permission 
    WHERE id = 'SDS_REQUEST' OR
    id = 'ALLOWED_IP_ADDRESS_CREATE' OR
    id = 'ALLOWED_IP_ADDRESS_DELETE' OR
    id = 'COMPANY_EDIT';
    """)
    pass
