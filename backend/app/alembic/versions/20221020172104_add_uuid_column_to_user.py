"""add_uuid_column_to_user_table

Revision ID: dac9d299c4a1
Revises: 0c0bcd8c282f
Create Date: 2022-10-20 17:21:04.202916

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "dac9d299c4a1"
down_revision = "0c0bcd8c282f"
branch_labels = None
depends_on = None


def upgrade():
    op.drop_column("user", "id")
    op.add_column(
        "user",
        sa.Column(
            "uuid",
            sa.String(45),
            nullable=False,
            server_default=sa.text("gen_random_uuid()"),
            primary_key=True,
        ),
    )
    op.create_primary_key("user_pkey", "user", ["uuid"])
    pass


def downgrade():
    op.drop_column("user", "uuid")
    op.add_column(
        "user",
        sa.Column(
            "id",
            sa.Integer(),
            nullable=False,
            autoincrement=True,
            primary_key=True,
        ),
    )
    pass
