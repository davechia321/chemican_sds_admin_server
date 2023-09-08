"""add_concentration_unit_column_to_section3

Revision ID: f531a19fb999
Revises: 1b183dd16b0b
Create Date: 2023-08-14 13:50:05.961695

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "f531a19fb999"
down_revision = "1b183dd16b0b"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds_section3",
        sa.Column(
            "concentration_inequarity_sign_min",
            sa.String(),
            nullable=False,
            server_default="",
        ),
    )
    op.add_column(
        "sds_section3",
        sa.Column(
            "concentration_inequarity_sign_max",
            sa.String(),
            nullable=False,
            server_default="",
        ),
    )
    op.add_column(
        "sds_section3",
        sa.Column("concentration_unit", sa.String(), nullable=False, server_default=""),
    )
    op.add_column(
        "sds_section3",
        sa.Column("concentration_min", sa.Float(), nullable=False, server_default="0"),
    )
    op.add_column(
        "sds_section3",
        sa.Column("concentration_max", sa.Float(), nullable=False, server_default="0"),
    )
    op.execute(
        """
UPDATE sds_section3 SET
concentration_min = coalesce((SELECT array_agg(i) FROM (SELECT (regexp_matches(concentration, '([0-9]+(?:\.[0-9]+)?)', 'g'))[1] i)t)[1]::float, 0),
concentration_max = coalesce(
    (SELECT array_agg(i) FROM (SELECT (regexp_matches(concentration, '([0-9]+(?:\.[0-9]+)?)', 'g'))[1] i)t)[2]::float,
    coalesce((SELECT array_agg(i) FROM (SELECT (regexp_matches(concentration, '([0-9]+(?:\.[0-9]+)?)', 'g'))[1] i)t)[1]::float, 0)
),
concentration_unit = coalesce((SELECT (regexp_matches(concentration, '(%)', 'g'))[1] LIMIT 1), ''),
concentration_inequarity_sign_min = CASE
    WHEN SUBSTRING(concentration, '((>=)|(＞＝)|>|＞)') = '>=' THEN '≦'
    WHEN SUBSTRING(concentration, '((>=)|(＞＝)|>|＞)') = '＞＝' THEN '≦'
    WHEN SUBSTRING(concentration, '((>=)|(＞＝)|>|＞)') = '＞' THEN '<'
    WHEN SUBSTRING(concentration, '((>=)|(＞＝)|>|＞)') = '>' THEN '<'
    WHEN SUBSTRING(concentration, '≧') = '≧' THEN '≦'
    WHEN SUBSTRING(concentration, '≥') = '≥' THEN '≦'
    WHEN SUBSTRING(concentration, '-') = '-' THEN '<'
    WHEN SUBSTRING(concentration, '~') = '~' THEN '<'
    WHEN SUBSTRING(concentration, '～') = '～' THEN '<'
    WHEN SUBSTRING(concentration, '以上') = '以上' THEN '≦'
    WHEN SUBSTRING(concentration, '(min)') ~ 'min' THEN '>'
    ELSE '='
END,
concentration_inequarity_sign_max = CASE
    WHEN SUBSTRING(concentration, '(<|＜|(<=)|(＜＝))') = '<=' THEN '≦'
    WHEN SUBSTRING(concentration, '(<|＜|(<=)|(＜＝))') = '＜＝' THEN '≦'
    WHEN SUBSTRING(concentration, '(<|＜|(<=)|(＜＝))') = '<' THEN '<'
    WHEN SUBSTRING(concentration, '(<|＜|(<=)|(＜＝))') = '＜' THEN '<'
    WHEN SUBSTRING(concentration, '≦') = '≦' THEN '≦'
    WHEN SUBSTRING(concentration, '-') = '-' THEN '<'
    WHEN SUBSTRING(concentration, '~') = '~' THEN '<'
    WHEN SUBSTRING(concentration, '～') = '～' THEN '<'
    WHEN SUBSTRING(concentration, '以下') = '以下' THEN '≦'
    WHEN SUBSTRING(concentration, '未満') = '未満' THEN '<'
    WHEN SUBSTRING(concentration, '(max)') ~ 'max' THEN '≦'
    ELSE '='
END;
"""
    )

    pass


def downgrade():
    op.drop_column("sds_section3", "concentration_inequarity_sign_min")
    op.drop_column("sds_section3", "concentration_inequarity_sign_max")
    op.drop_column("sds_section3", "concentration_unit")
    op.drop_column("sds_section3", "concentration_min")
    op.drop_column("sds_section3", "concentration_max")
    pass
