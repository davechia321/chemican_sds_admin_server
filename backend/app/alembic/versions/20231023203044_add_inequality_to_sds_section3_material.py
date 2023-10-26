"""add_inequality_to_section3_material

Revision ID: 8bfea97cfbd2
Revises: 75b61dd1bdc1
Create Date: 2023-10-23 20:30:44.926265

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '8bfea97cfbd2'
down_revision = '75b61dd1bdc1'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds_section3_material",
        sa.Column(
            "concentration_inequality_sign",
            sa.Integer(),
            sa.ForeignKey("m_inequality_sign.id"),
            index=True,
            server_default="0",
            nullable=False,
        ),
    )
    op.execute("""
UPDATE sds_section3_material SET
concentration_inequality_sign = CASE
    WHEN concentration_min IS NULL AND concentration_max IS NULL THEN 0
    WHEN concentration_inequarity_sign_min = '=' AND concentration_inequarity_sign_max = '=' THEN 1
    WHEN concentration_min = 0 AND concentration_inequarity_sign_max = '<' THEN 2
    WHEN concentration_min = 0 AND concentration_inequarity_sign_max = '≦' THEN 3
    WHEN concentration_max = 100 AND concentration_inequarity_sign_min = '>' THEN 4
    WHEN concentration_max = 100 AND concentration_inequarity_sign_min = '≧' THEN 5
    WHEN concentration_inequarity_sign_min = '>' AND concentration_inequarity_sign_max = '<' THEN 6
    WHEN concentration_inequarity_sign_min = '≧' AND concentration_inequarity_sign_max = '<' THEN 7
    WHEN concentration_inequarity_sign_min = '>' AND concentration_inequarity_sign_max = '≦' THEN 8
    WHEN concentration_inequarity_sign_min = '≧' AND concentration_inequarity_sign_max = '≦' THEN 9
    ELSE 0
END;
    """)
    op.drop_column(
        "sds_section3_material",
        "concentration_inequarity_sign_min",
    )
    op.drop_column(
        "sds_section3_material",
        "concentration_inequarity_sign_max",
    )
    pass


def downgrade():
    op.add_column(
        "sds_section3_material",
        sa.Column(
            "concentration_inequarity_sign_min",
            sa.String(),
            nullable=False,
            server_default=None,
            index=True,
        ),
    )
    op.add_column(
        "sds_section3_material",
        sa.Column(
            "concentration_inequarity_sign_max",
            sa.String(),
            nullable=False,
            server_default=None,
            index=True,
        ),
    )
    op.execute("""
UPDATE sds_section3_material SET
concentration_inequarity_sign_min = CASE
    WHEN concentration_inequality_sign = 0 THEN NULL
    WHEN concentration_inequality_sign = 1 THEN '='
    WHEN concentration_inequality_sign = 2 THEN '≧'
    WHEN concentration_inequality_sign = 3 THEN '>'
    WHEN concentration_inequality_sign = 4 THEN '≧'
    WHEN concentration_inequality_sign = 5 THEN '≧'
    WHEN concentration_inequality_sign = 6 THEN '≧'
    WHEN concentration_inequality_sign = 7 THEN '≧'
    WHEN concentration_inequality_sign = 8 THEN '>'
    WHEN concentration_inequality_sign = 9 THEN '>'
    ELSE NULL
END;
    """)
    op.execute("""
UPDATE sds_section3_material SET
concentration_inequarity_sign_max = CASE
    WHEN concentration_inequality_sign = 0 THEN NULL
    WHEN concentration_inequality_sign = 1 THEN '='
    WHEN concentration_inequality_sign = 2 THEN '≦'
    WHEN concentration_inequality_sign = 3 THEN 'v'
    WHEN concentration_inequality_sign = 4 THEN '≦'
    WHEN concentration_inequality_sign = 5 THEN '<'
    WHEN concentration_inequality_sign = 6 THEN '≦'
    WHEN concentration_inequality_sign = 7 THEN '<'
    WHEN concentration_inequality_sign = 8 THEN '≦'
    WHEN concentration_inequality_sign = 9 THEN '<'
    ELSE NULL
END;
    """)
    op.drop_column(
        "sds_section3_material",
        "concentration_inequality_sign",
    )
    pass
