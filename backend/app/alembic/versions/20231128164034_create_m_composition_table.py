"""create_m_composition_table

Revision ID: aa03514743d2
Revises: f10537a50fe4
Create Date: 2023-11-28 16:40:34.065869

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql.functions import current_timestamp


# revision identifiers, used by Alembic.
revision = 'aa03514743d2'
down_revision = 'f10537a50fe4'
branch_labels = None
depends_on = None


def upgrade():
    m_composition = op.create_table(
        "m_composition",
        sa.Column("id", sa.Integer(), nullable=False,
                  autoincrement=True, index=True),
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
    if m_composition is not None:
        op.bulk_insert(
            m_composition,
            [
                {
                    "id": 0,
                    "name": "なし ; None",
                },
                {
                    "id": 100,
                    "name": "単一製品・化学物質 ; Substance",
                },
                {
                    "id": 101,
                    "name": "混合物 ; Mixtures (preparation)",
                },
                {
                    "id": 102,
                    "name": "UVCB物質 ; UVCB",
                },
            ]
        )
    pass


def downgrade():
    op.drop_table("m_composition")
    pass
