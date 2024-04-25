"""add m_permission table

Revision ID: b55048c008da
Revises: c7d5e0633ab6
Create Date: 2024-03-16 13:42:08.646858

"""
import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = 'b55048c008da'
down_revision = 'c7d5e0633ab6'
branch_labels = None
depends_on = None

# ユーザー（閲覧者）
general_user_viewer_id = 0
# ユーザー（編集者）
general_user_editor_id = 90
# ユーザー（管理者）
general_user_admin_id = 100

# 管理者
admin_user_admin_id = 9000000
# 仕分者
admin_user_manager_id = 8000000
# 監督者
admin_user_supervisor_id = 7000000
# アルバイト
admin_user_assistant_id = 6000000

def upgrade():
    op.create_table(
        'm_permission',
        sa.Column('id', sa.String(), nullable=False),
        sa.Column('name', sa.String(), server_default='', nullable=False, comment='権限名'),
        sa.Column('created_at', postgresql.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False, comment='登録日時'),
        sa.Column('updated_at', postgresql.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False, comment='最終更新日時'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_m_permission_id'), 'm_permission', ['id'], unique=True)
    op.execute("INSERT INTO m_permission (id, name) VALUES ('ALL_PRIVILEGES', '全権限');")

    op.execute("INSERT INTO m_permission (id, name) VALUES ('SDS_UPLOAD', 'SDSアップロード');")
    op.execute("INSERT INTO m_permission (id, name) VALUES ('SDS_READ', 'SDS閲覧');")
    op.execute("INSERT INTO m_permission (id, name) VALUES ('SDS_EDIT', 'SDS編集');")
    op.execute("INSERT INTO m_permission (id, name) VALUES ('SDS_DELETE', 'SDS削除');")
    op.execute("INSERT INTO m_permission (id, name) VALUES ('SDS_EXPORT', 'SDSエクスポート');")

    op.execute("INSERT INTO m_permission (id, name) VALUES ('CHECK_LIST_READ', 'チェックリスト閲覧');")
    op.execute("INSERT INTO m_permission (id, name) VALUES ('CHECK_LIST_REQUEST', 'チェックリストリクエスト');")
    op.execute("INSERT INTO m_permission (id, name) VALUES ('CHECK_LIST_EXPORT', 'チェックリストエクスポート');")

    op.execute("INSERT INTO m_permission (id, name) VALUES ('TAG_CREATE', 'タグ作成');")
    op.execute("INSERT INTO m_permission (id, name) VALUES ('TAG_EDIT', 'タグ作成');")
    op.execute("INSERT INTO m_permission (id, name) VALUES ('TAG_DELETE', 'タグ削除');")

    op.execute("INSERT INTO m_permission (id, name) VALUES ('DEPARTMENT_CREATE', '部署作成');")
    op.execute("INSERT INTO m_permission (id, name) VALUES ('DEPARTMENT_EDIT', '部署編集');")
    op.execute("INSERT INTO m_permission (id, name) VALUES ('DEPARTMENT_DELETE', '部署削除');")

    op.execute("INSERT INTO m_permission (id, name) VALUES ('USER_CHANGE_ROLE', 'ユーザーロール変更');")
    op.execute("INSERT INTO m_permission (id, name) VALUES ('USER_INVITE', 'ユーザー招待');")
    op.execute("INSERT INTO m_permission (id, name) VALUES ('USER_DELETE', 'ユーザー削除');")

    # ロール名を修正
    op.execute(f"UPDATE m_role SET name = '閲覧者' WHERE id = {general_user_viewer_id};")
    op.execute(f"INSERT INTO m_role (id, name) VALUES ({general_user_editor_id}, '編集者');")
    op.execute(f"INSERT INTO m_role (id, name) VALUES ({general_user_admin_id}, '管理者');")

    op.execute(f"UPDATE m_role SET name = '[Admin] 管理者' WHERE id = {admin_user_admin_id};")
    op.execute(f"UPDATE m_role SET name = '[Admin] 監督者' WHERE id = {admin_user_supervisor_id};")
    op.execute(f"UPDATE m_role SET name = '[Admin] 仕分者' WHERE id = {admin_user_manager_id};")
    op.execute(f"UPDATE m_role SET name = '[Admin] アルバイト' WHERE id = {admin_user_assistant_id};")

    # 権限がなくなってしまうため登録済みユーザーのデフォルトを管理者に変更
    op.execute(f'UPDATE "user" SET role_id = {general_user_admin_id} WHERE role_id = {general_user_viewer_id};')

    op.create_table(
        'role_permission',

        sa.Column('id', sa.Integer(), autoincrement=True, nullable=False),
        sa.Column('role_id', sa.Integer(), nullable=False),
        sa.Column('permission_id', sa.String(), nullable=False),
        sa.Column('created_at', postgresql.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False, comment='登録日時'),
        sa.Column('updated_at', postgresql.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False, comment='最終更新日時'),
        sa.ForeignKeyConstraint(['permission_id'], ['m_permission.id'], ),
        sa.ForeignKeyConstraint(['role_id'], ['m_role.id'], ),
        sa.UniqueConstraint("role_id", "permission_id"),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_role_permission_id'), 'role_permission', ['id'], unique=False)

    # ユーザー（管理者）に権限を付与
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'SDS_UPLOAD');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'SDS_READ');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'SDS_EDIT');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'SDS_DELETE');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'SDS_EXPORT');")

    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'CHECK_LIST_READ');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'CHECK_LIST_REQUEST');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'CHECK_LIST_EXPORT');")

    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'TAG_CREATE');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'TAG_EDIT');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'TAG_DELETE');")

    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'DEPARTMENT_CREATE');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'DEPARTMENT_EDIT');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'DEPARTMENT_DELETE');")

    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'USER_CHANGE_ROLE');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'USER_INVITE');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_admin_id}, 'USER_DELETE');")

    # ユーザー（編集者）に権限を付与
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_editor_id}, 'SDS_UPLOAD');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_editor_id}, 'SDS_READ');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_editor_id}, 'SDS_EDIT');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_editor_id}, 'SDS_DELETE');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_editor_id}, 'SDS_EXPORT');")

    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_editor_id}, 'CHECK_LIST_READ');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_editor_id}, 'CHECK_LIST_EXPORT');")

    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_editor_id}, 'TAG_CREATE');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_editor_id}, 'TAG_EDIT');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_editor_id}, 'TAG_DELETE');")

    # ユーザー（閲覧者）に権限を付与
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_viewer_id}, 'SDS_READ');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({general_user_viewer_id}, 'CHECK_LIST_READ');")

    # 管理画面ユーザーには全ての権限を付与
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({admin_user_admin_id}, 'ALL_PRIVILEGES');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({admin_user_manager_id}, 'ALL_PRIVILEGES');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({admin_user_supervisor_id}, 'ALL_PRIVILEGES');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({admin_user_assistant_id}, 'ALL_PRIVILEGES');")
    pass


def downgrade():
    op.drop_index(op.f('ix_role_permission_id'), table_name='role_permission')
    op.drop_table('role_permission')

    op.execute(f'UPDATE "user" SET role_id = {general_user_viewer_id} WHERE role_id = {general_user_editor_id};')
    op.execute(f'UPDATE "user" SET role_id = {general_user_viewer_id} WHERE role_id = {general_user_admin_id};')

    op.execute(f"UPDATE m_role SET name = 'アルバイト' WHERE id = {admin_user_assistant_id};")
    op.execute(f"UPDATE m_role SET name = '仕分者' WHERE id = {admin_user_manager_id};")
    op.execute(f"UPDATE m_role SET name = '監督者' WHERE id = {admin_user_supervisor_id};")
    op.execute(f"UPDATE m_role SET name = '管理者' WHERE id = {admin_user_admin_id};")
    op.execute(f"DELETE FROM m_role WHERE id = {general_user_admin_id};")
    op.execute(f"DELETE FROM m_role WHERE id = {general_user_editor_id};")
    op.execute(f"UPDATE m_role SET name = '' WHERE id = {general_user_viewer_id};")

    op.drop_index(op.f('ix_m_permission_id'), table_name='m_permission')
    op.drop_table('m_permission')
    pass
