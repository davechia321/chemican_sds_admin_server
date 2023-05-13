"""delete_user_email_unique_index

Revision ID: 6b23b8631a35
Revises: 17b5defb5348
Create Date: 2023-05-10 14:41:07.145360

"""
from alembic import op

# revision identifiers, used by Alembic.
revision = "6b23b8631a35"
down_revision = "17b5defb5348"
branch_labels = None
depends_on = None


def upgrade():
    op.drop_index("ix_user_email", "user")
    pass


def downgrade():
    op.create_index(op.f("ix_user_email"), "user", ["email"], unique=True)
    pass
