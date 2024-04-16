"""change_temp_staff_permission

Revision ID: 43db21134012
Revises: 0e38b581d089
Create Date: 2024-04-15 11:30:18.648891

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '43db21134012'
down_revision = '0e38b581d089'
branch_labels = None
depends_on = None

# 仕分者
admin_user_manager_id = 8000000
# 監督者
admin_user_supervisor_id = 7000000
# アルバイト
admin_user_assistant_id = 6000000


def upgrade():
    op.execute(f"DELETE FROM role_permission WHERE role_id = {admin_user_assistant_id};")
    op.execute(f"DELETE FROM role_permission WHERE role_id = {admin_user_supervisor_id};")
    op.execute(f"DELETE FROM role_permission WHERE role_id = {admin_user_manager_id};")

    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({admin_user_assistant_id}, 'SDS_READ');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({admin_user_assistant_id}, 'CHECK_LIST_READ');")

    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({admin_user_supervisor_id}, 'SDS_READ');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({admin_user_supervisor_id}, 'CHECK_LIST_READ');")

    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({admin_user_manager_id}, 'SDS_READ');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({admin_user_manager_id}, 'CHECK_LIST_READ');")
    pass


def downgrade():
    op.execute(f"DELETE FROM role_permission WHERE role_id = {admin_user_assistant_id};")
    op.execute(f"DELETE FROM role_permission WHERE role_id = {admin_user_supervisor_id};")
    op.execute(f"DELETE FROM role_permission WHERE role_id = {admin_user_manager_id};")

    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({admin_user_manager_id}, 'ALL_PRIVILEGES');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({admin_user_supervisor_id}, 'ALL_PRIVILEGES');")
    op.execute(f"INSERT INTO role_permission (role_id, permission_id) VALUES ({admin_user_assistant_id}, 'ALL_PRIVILEGES');")
    pass
