"""add_inequality_sign_column_to_boiling_point

Revision ID: 20c37dbb5848
Revises: 7db67d5eb104
Create Date: 2023-10-26 13:17:34.713962

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '20c37dbb5848'
down_revision = '7db67d5eb104'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds_section9_boiling_point",
        sa.Column(
            "boiling_point_inequality_sign",
            sa.Integer(),
            sa.ForeignKey("m_inequality_sign.id"),
            server_default="0",
            nullable=False,
        ),
    )
    op.execute("""
UPDATE sds_section9_boiling_point SET
boiling_point_inequality_sign = CASE
    WHEN boiling_point_min IS NULL AND boiling_point_max IS NULL THEN 0
    WHEN boiling_point_inequarity_sign_min = '=' AND boiling_point_inequarity_sign_max = '=' THEN 1
    WHEN boiling_point_max = 1000000 AND boiling_point_inequarity_sign_min = '≧' THEN 2
    WHEN boiling_point_max = 1000000 AND boiling_point_inequarity_sign_min = '>' THEN 3
    WHEN boiling_point_min = -1000000 AND boiling_point_inequarity_sign_max = '≦' THEN 4
    WHEN boiling_point_min = -1000000 AND boiling_point_inequarity_sign_max = '<' THEN 5
    WHEN boiling_point_inequarity_sign_min = '≧' AND boiling_point_inequarity_sign_max = '≦' THEN 6
    WHEN boiling_point_inequarity_sign_min = '≧' AND boiling_point_inequarity_sign_max = '<' THEN 7
    WHEN boiling_point_inequarity_sign_min = '>' AND boiling_point_inequarity_sign_max = '≦' THEN 8
    WHEN boiling_point_inequarity_sign_min = '>' AND boiling_point_inequarity_sign_max = '<' THEN 9
    ELSE 0
END;
    """)
    op.drop_column(
        "sds_section9_boiling_point",
        "boiling_point_inequarity_sign_min",
    )
    op.drop_column(
        "sds_section9_boiling_point",
        "boiling_point_inequarity_sign_max",
    )
    pass


def downgrade():
    op.add_column(
        "sds_section9_boiling_point",
        sa.Column(
            "boiling_point_inequarity_sign_min",
            sa.String(),
            nullable=False,
            server_default="",
            index=True,
        ),
    )
    op.add_column(
        "sds_section9_boiling_point",
        sa.Column(
            "boiling_point_inequarity_sign_max",
            sa.String(),
            nullable=False,
            server_default="",
            index=True,
        ),
    )
    op.execute("""
UPDATE sds_section9_boiling_point SET
boiling_point_inequarity_sign_min = CASE
    WHEN boiling_point_inequality_sign = 0 THEN ''
    WHEN boiling_point_inequality_sign = 1 THEN '='
    WHEN boiling_point_inequality_sign = 2 THEN '≧'
    WHEN boiling_point_inequality_sign = 3 THEN '>'
    WHEN boiling_point_inequality_sign = 4 THEN '≧'
    WHEN boiling_point_inequality_sign = 5 THEN '≧'
    WHEN boiling_point_inequality_sign = 6 THEN '≧'
    WHEN boiling_point_inequality_sign = 7 THEN '≧'
    WHEN boiling_point_inequality_sign = 8 THEN '>'
    WHEN boiling_point_inequality_sign = 9 THEN '>'
    ELSE ''
END;
    """)
    op.execute("""
UPDATE sds_section9_boiling_point SET
boiling_point_inequarity_sign_max = CASE
    WHEN boiling_point_inequality_sign = 0 THEN ''
    WHEN boiling_point_inequality_sign = 1 THEN '='
    WHEN boiling_point_inequality_sign = 2 THEN '≦'
    WHEN boiling_point_inequality_sign = 3 THEN '≦'
    WHEN boiling_point_inequality_sign = 4 THEN '≦'
    WHEN boiling_point_inequality_sign = 5 THEN '<'
    WHEN boiling_point_inequality_sign = 6 THEN '≦'
    WHEN boiling_point_inequality_sign = 7 THEN '<'
    WHEN boiling_point_inequality_sign = 8 THEN '≦'
    WHEN boiling_point_inequality_sign = 9 THEN '<'
    ELSE ''
END;
    """)
    op.drop_column(
        "sds_section9_boiling_point",
        "boiling_point_inequality_sign",
    )
    pass
