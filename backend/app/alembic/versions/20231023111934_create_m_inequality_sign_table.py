"""add_m_inequality_sign

Revision ID: 75b61dd1bdc1
Revises: da231126feb6
Create Date: 2023-10-23 11:19:34.634157

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql.functions import current_timestamp

# revision identifiers, used by Alembic.
revision = '75b61dd1bdc1'
down_revision = 'da231126feb6'
branch_labels = None
depends_on = None


def upgrade():
    m_inequality_sign = op.create_table(
        "m_inequality_sign",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True, index=True),
        sa.Column("name", sa.String(), nullable=False, server_default=""),
        sa.Column(
            "created_at",
            sa.DateTime(),
            nullable=False,
            server_default=current_timestamp(),
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(),
            nullable=False,
            server_default=current_timestamp(),
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    if m_inequality_sign is None:
        return
    op.bulk_insert(
        m_inequality_sign,
        [
            {
                "id": 0,
                "name": "非公開",
            },
            {
                "id": 1,
                "name": "と等しい(=)",
            },
            {
                "id": 2,
                "name": "以上(≧)",
            },
            {
                "id": 3,
                "name": "より大きい(>)",
            },
            {
                "id": 4,
                "name": "以下(≦)",
            },
            {
                "id": 5,
                "name": "未満(<)",
            },
            {
                "id": 6,
                "name": "以上(≧)、以下(≦)",
            },
            {
                "id": 7,
                "name": "以上(≧)、未満(<)",
            },
            {
                "id": 8,
                "name": "より大きい(>)、以下(≦)",
            },
            {
                "id": 9,
                "name": "より大きい(>)、未満(<)",
            },
        ]
    )

    pass


def downgrade():
    op.drop_table("m_inequality_sign")
    pass
