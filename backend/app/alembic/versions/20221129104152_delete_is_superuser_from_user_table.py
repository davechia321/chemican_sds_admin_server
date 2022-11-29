"""delete_is_superuser_from_user_table

Revision ID: 18999ae352e0
Revises: 86f243e1ab49
Create Date: 2022-11-29 10:41:52.484579

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "18999ae352e0"
down_revision = "86f243e1ab49"
branch_labels = None
depends_on = None


def upgrade():
    op.drop_column("user", "is_superuser")
    pass


def downgrade():
    op.add_column(
        "user",
        sa.Column(
            "is_superuser",
            sa.Boolean(),
            nullable=False,
            server_default="FALSE",
        ),
    )

    pass
