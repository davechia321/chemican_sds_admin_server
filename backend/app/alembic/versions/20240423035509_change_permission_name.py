"""change permission name

Revision ID: 5c01023f7c58
Revises: b180b4bf04d6
Create Date: 2024-04-23 03:55:09.340242

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '5c01023f7c58'
down_revision = 'b180b4bf04d6'
branch_labels = None
depends_on = None


def upgrade():
    op.execute("INSERT INTO m_permission (id, name) VALUES ('USER_EDIT', 'ユーザー編集');")
    op.execute("UPDATE role_permission SET permission_id = 'USER_EDIT' WHERE permission_id = 'USER_CHANGE_ROLE';")
    op.execute("DELETE FROM m_permission WHERE id = 'USER_CHANGE_ROLE'")
    pass


def downgrade():
    op.execute("INSERT INTO m_permission (id, name) VALUES ('USER_CHANGE_ROLE', 'ユーザーロール変更');")
    op.execute("UPDATE role_permission SET permission_id = 'USER_CHANGE_ROLE' WHERE permission_id = 'USER_EDIT';")
    op.execute("DELETE FROM m_permission WHERE id = 'USER_EDIT'")
    pass
