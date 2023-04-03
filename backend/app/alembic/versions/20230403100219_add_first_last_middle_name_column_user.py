"""add_first_last_middle_name_column_user

Revision ID: 3bf91f1a773c
Revises: aa4c3e672565
Create Date: 2023-04-03 10:02:19.974529

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "3bf91f1a773c"
down_revision = "aa4c3e672565"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "user", sa.Column("first_name", sa.String(), server_default="",),
    )
    op.add_column(
        "user", sa.Column("last_name", sa.String(), server_default="",),
    )
    op.add_column(
        "user", sa.Column("middle_name", sa.String(), server_default="",),
    )
    op.create_index(op.f("ix_first_name"), "user", ["first_name"], unique=False)
    op.create_index(op.f("ix_last_name"), "user", ["last_name"], unique=False)
    op.create_index(op.f("ix_middle_name"), "user", ["middle_name"], unique=False)
    op.execute(
        'UPDATE "user" SET last_name = split_part("user".name, \' \', 1), first_name = split_part("user".name, \' \', 2) FROM (SELECT u.uuid, u.name FROM "user" AS u) AS users WHERE "user".uuid = users.uuid;'  # noqa
    )
    op.drop_column("user", "name")
    pass


def downgrade():
    op.add_column(
        "user", sa.Column("name", sa.String(), server_default="",),
    )
    op.create_index(op.f("ix_user_name"), "user", ["name"], unique=False)
    op.execute("UPDATE \"user\" SET name = concat(last_name, ' ', first_name);")
    op.drop_column("user", "first_name")
    op.drop_column("user", "last_name")
    op.drop_column("user", "middle_name")
    pass
