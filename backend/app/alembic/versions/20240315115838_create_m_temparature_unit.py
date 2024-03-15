"""create_m_temparature_unit

Revision ID: a71ecf07d1ce
Revises: c7d5e0633ab6
Create Date: 2024-03-15 11:58:38.155224

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'a71ecf07d1ce'
down_revision = 'c7d5e0633ab6'
branch_labels = None
depends_on = None


def upgrade():
    m_temparature_unit = op.create_table(
        "m_temparature_unit",
        sa.Column("id", sa.Integer(), nullable=False,
                  autoincrement=True, index=True),
        sa.Column("name", sa.String(), nullable=False, server_default=""),
        sa.Column(
            "created_at",
            sa.DateTime(),
            nullable=False,
            server_default=sa.text('CURRENT_TIMESTAMP'),
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(),
            nullable=False,
            server_default=sa.text('CURRENT_TIMESTAMP'),
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    if m_temparature_unit is not None:
        op.bulk_insert(
            m_temparature_unit,
            [
                {
                    "id": 100,
                    "name": "℃",
                },
                {
                    "id": 101,
                    "name": "℉",
                },
                {
                    "id": 102,
                    "name": "K",
                },
            ]
        )
    op.add_column(
        "sds_section9_flash_point",
        sa.Column(
            "unit_id",
            sa.Integer(),
            sa.ForeignKey("m_temparature_unit.id"),
            index=False,
            server_default="100",
            nullable=False,
            comment="温度の単位",
        ),
    )
    op.add_column(
        "sds_section9_boiling_point",
        sa.Column(
            "unit_id",
            sa.Integer(),
            sa.ForeignKey("m_temparature_unit.id"),
            index=False,
            server_default="100",
            nullable=False,
            comment="温度の単位",
        ),
    )
    op.execute("""
UPDATE sds_section9_flash_point
SET unit_id = CASE
    WHEN flash_point_unit = '°' THEN 100
    WHEN flash_point_unit = 'C' THEN 100
    WHEN flash_point_unit = '℃' THEN 100
    WHEN flash_point_unit = '°C' THEN 100
    WHEN flash_point_unit = '℉' THEN 101
    WHEN flash_point_unit = '°F' THEN 101
    WHEN flash_point_unit = 'F' THEN 101
    WHEN flash_point_unit = 'K' THEN 102
ELSE 100 END
    """)
    op.execute("""
UPDATE sds_section9_boiling_point
SET unit_id = CASE
    WHEN boiling_point_unit = '°' THEN 100
    WHEN boiling_point_unit = 'C' THEN 100
    WHEN boiling_point_unit = '℃' THEN 100
    WHEN boiling_point_unit = '°C' THEN 100
    WHEN boiling_point_unit = '℉' THEN 101
    WHEN boiling_point_unit = '°F' THEN 101
    WHEN boiling_point_unit = 'F' THEN 101
    WHEN boiling_point_unit = 'K' THEN 102
ELSE 100 END
    """)
    op.drop_column("sds_section9_flash_point", "flash_point_unit")
    op.drop_column("sds_section9_boiling_point", "boiling_point_unit")


def downgrade():
    op.drop_table("m_temparature_unit")
    op.add_column(
        "sds_section9_flash_point",
        sa.Column(
            "flash_point_unit",
            sa.String(),
            index=False,
            server_default="",
            nullable=False,
            comment="温度の単位",
        ),
    )
    op.add_column(
        "sds_section9_boiling_point",
        sa.Column(
            "boiling_point_unit",
            sa.String(),
            index=False,
            server_default="",
            nullable=False,
            comment="温度の単位",
        ),
    )
    op.execute("""
UPDATE sds_section9_flash_point
SET flash_point_unit = CASE
    WHEN unit_id = 100 THEN '℃'
    WHEN unit_id = 101 THEN '℉'
    WHEN unit_id = 102 THEN 'K'
ELSE '℃' END
    """)
    op.execute("""
UPDATE sds_section9_boiling_point
SET boiling_point_unit = CASE
    WHEN unit_id = 100 THEN '℃'
    WHEN unit_id = 101 THEN '℉'
    WHEN unit_id = 102 THEN 'K'
ELSE '℃' END
    """)
    op.drop_column("sds_section9_flash_point", "unit_id")
    op.drop_column("sds_section9_boiling_point", "unit_id")
