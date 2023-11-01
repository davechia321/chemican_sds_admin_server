"""add_inequality_sign_column_to_flash_point_boiling_point

Revision ID: 7db67d5eb104
Revises: 79bd19fca446
Create Date: 2023-10-26 11:14:17.132012

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '7db67d5eb104'
down_revision = '79bd19fca446'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds_section9_flash_point",
        sa.Column(
            "flash_point_inequality_sign",
            sa.Integer(),
            sa.ForeignKey("m_inequality_sign.id"),
            server_default="0",
            nullable=False,
        ),
    )
    op.execute("""
UPDATE sds_section9_flash_point SET
flash_point_inequality_sign = CASE
    WHEN flash_point_min IS NULL AND flash_point_max IS NULL THEN 0
    WHEN flash_point_inequarity_sign_min = '=' AND flash_point_inequarity_sign_max = '=' THEN 1
    WHEN flash_point_min = -1000000 AND flash_point_inequarity_sign_max = '<' THEN 2
    WHEN flash_point_min = -1000000 AND flash_point_inequarity_sign_max = '≦' THEN 3
    WHEN flash_point_max = 1000000 AND flash_point_inequarity_sign_min = '>' THEN 4
    WHEN flash_point_max = 1000000 AND flash_point_inequarity_sign_min = '≧' THEN 5
    WHEN flash_point_inequarity_sign_min = '>' AND flash_point_inequarity_sign_max = '<' THEN 6
    WHEN flash_point_inequarity_sign_min = '≧' AND flash_point_inequarity_sign_max = '<' THEN 7
    WHEN flash_point_inequarity_sign_min = '>' AND flash_point_inequarity_sign_max = '≦' THEN 8
    WHEN flash_point_inequarity_sign_min = '≧' AND flash_point_inequarity_sign_max = '≦' THEN 9
    ELSE 0
END;
    """)
    op.drop_column(
        "sds_section9_flash_point",
        "flash_point_inequarity_sign_min",
    )
    op.drop_column(
        "sds_section9_flash_point",
        "flash_point_inequarity_sign_max",
    )
    pass


def downgrade():
    op.add_column(
        "sds_section9_flash_point",
        sa.Column(
            "flash_point_inequarity_sign_min",
            sa.String(),
            nullable=False,
            server_default="",
            index=True,
        ),
    )
    op.add_column(
        "sds_section9_flash_point",
        sa.Column(
            "flash_point_inequarity_sign_max",
            sa.String(),
            nullable=False,
            server_default="",
            index=True,
        ),
    )
    op.execute("""
UPDATE sds_section9_flash_point SET
flash_point_inequarity_sign_min = CASE
    WHEN flash_point_inequality_sign = 0 THEN ''
    WHEN flash_point_inequality_sign = 1 THEN '='
    WHEN flash_point_inequality_sign = 2 THEN '≧'
    WHEN flash_point_inequality_sign = 3 THEN '>'
    WHEN flash_point_inequality_sign = 4 THEN '≧'
    WHEN flash_point_inequality_sign = 5 THEN '≧'
    WHEN flash_point_inequality_sign = 6 THEN '≧'
    WHEN flash_point_inequality_sign = 7 THEN '≧'
    WHEN flash_point_inequality_sign = 8 THEN '>'
    WHEN flash_point_inequality_sign = 9 THEN '>'
    ELSE ''
END;
    """)
    op.execute("""
UPDATE sds_section9_flash_point SET
flash_point_inequarity_sign_max = CASE
    WHEN flash_point_inequality_sign = 0 THEN ''
    WHEN flash_point_inequality_sign = 1 THEN '='
    WHEN flash_point_inequality_sign = 2 THEN '≦'
    WHEN flash_point_inequality_sign = 3 THEN '<'
    WHEN flash_point_inequality_sign = 4 THEN '≦'
    WHEN flash_point_inequality_sign = 5 THEN '<'
    WHEN flash_point_inequality_sign = 6 THEN '≦'
    WHEN flash_point_inequality_sign = 7 THEN '<'
    WHEN flash_point_inequality_sign = 8 THEN '≦'
    WHEN flash_point_inequality_sign = 9 THEN '<'
    ELSE ''
END;
    """)
    op.drop_column(
        "sds_section9_flash_point",
        "flash_point_inequality_sign",
    )
    pass
