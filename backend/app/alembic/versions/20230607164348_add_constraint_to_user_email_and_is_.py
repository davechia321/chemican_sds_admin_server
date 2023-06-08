"""add_constraint_to_user_email_and_is_active

Revision ID: 1b60b72af8db
Revises: 6b23b8631a35
Create Date: 2023-06-07 16:43:48.603939

"""
from alembic import op


# revision identifiers, used by Alembic.
revision = "1b60b72af8db"
down_revision = "6b23b8631a35"
branch_labels = None
depends_on = None


def upgrade():
    op.execute(
        'CREATE UNIQUE INDEX unique_user_email_is_active ON "user" (email) WHERE deleted_at IS NULL;'
    )
    pass


def downgrade():
    op.execute("DROP INDEX unique_user_email_is_active")
    pass
