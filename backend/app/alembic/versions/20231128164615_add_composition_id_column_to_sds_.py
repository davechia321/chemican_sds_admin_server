"""add_composition_id_column_to_sds_section3

Revision ID: ee97580fd12a
Revises: aa03514743d2
Create Date: 2023-11-28 16:46:15.031411

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'ee97580fd12a'
down_revision = 'aa03514743d2'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds_section3",
        sa.Column(
            "composition_id",
            sa.Integer(),
            sa.ForeignKey("m_composition.id"),
            index=True,
            server_default="0",
            nullable=False,
        ),
    )
    op.execute("""
UPDATE sds_section3
    SET composition_id = CASE
        WHEN composition LIKE '%なし ; None%' THEN 0
        WHEN composition LIKE '%単一製品・化学物質%' THEN 100
        WHEN composition LIKE '%混合物%' THEN 101
        WHEN composition LIKE '%UVCB%' THEN 102
    ELSE 0 END
               """)

    op.drop_column("sds_section3", "composition")

    pass


def downgrade():
    op.add_column(
        "sds_section3",
        sa.Column(
            "composition",
            sa.String(),
            index=True,
            server_default="なし ; None",
            nullable=False,
        ),
    )
    op.execute("""
UPDATE sds_section3
    SET composition = CASE
        WHEN composition_id = 0 THEN 'なし ; None'
        WHEN composition_id = 100 THEN '単一製品・化学物質'
        WHEN composition_id = 101 THEN '混合物'
        WHEN composition_id = 102 THEN 'UVCB'
    ELSE 'なし ; None' END
               """)
    op.drop_column("sds_section3", "composition_id")
    pass
