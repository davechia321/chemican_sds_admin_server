"""add_category_id_to_section8

Revision ID: 79bd19fca446
Revises: 4b7327de150b
Create Date: 2023-10-24 22:38:50.439342

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '79bd19fca446'
down_revision = '4b7327de150b'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds_section8_acgih",
        sa.Column(
            "category_id",
            sa.Integer(),
            sa.ForeignKey("m_sds_section8_category.id"),
            index=True,
            server_default="0",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section8_jsoh",
        sa.Column(
            "category_concentration_id",
            sa.Integer(),
            sa.ForeignKey("m_sds_section8_category.id"),
            index=True,
            server_default="0",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section8_jsoh",
        sa.Column(
            "category_dust_id",
            sa.Integer(),
            sa.ForeignKey("m_sds_section8_category.id"),
            index=True,
            server_default="0",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section8_jsoh",
        sa.Column(
            "category_dust_respirable_id",
            sa.Integer(),
            sa.ForeignKey("m_sds_section8_category.id"),
            index=True,
            server_default="0",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section8_dnel_dmel",
        sa.Column(
            "category_user_id",
            sa.Integer(),
            sa.ForeignKey("m_sds_section8_category.id"),
            index=True,
            server_default="0",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section8_dnel_dmel",
        sa.Column(
            "category_term_id",
            sa.Integer(),
            sa.ForeignKey("m_sds_section8_category.id"),
            index=True,
            server_default="0",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section8_dnel_dmel",
        sa.Column(
            "category_dust_route_id",
            sa.Integer(),
            sa.ForeignKey("m_sds_section8_category.id"),
            index=True,
            server_default="0",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section8_dnel_dmel",
        sa.Column(
            "category_measurement_id",
            sa.Integer(),
            sa.ForeignKey("m_sds_section8_category.id"),
            index=True,
            server_default="0",
            nullable=False,
        ),
    )

    op.execute("""
UPDATE sds_section8_acgih SET
category_id = CASE
    WHEN category = '-' THEN 0
    WHEN category = 'TLV-TWA' THEN 100
    WHEN category = 'TLV-STEL' THEN 101
    WHEN category = 'C(Ceiling)' THEN 102
    ELSE 0
END;
    """)

    op.execute("""
UPDATE sds_section8_dnel_dmel SET
category_user_id = CASE
    WHEN category_user = '-' THEN 0
    WHEN category_user = '作業者 ; Worker' THEN 200
    WHEN category_user = '消費者 ; Consumer' THEN 201
    WHEN category_user = 'その他 ; Other' THEN 202
    ELSE 0
END;
    """)

    op.execute("""
UPDATE sds_section8_dnel_dmel SET
category_term_id = CASE
    WHEN category_term = '-' THEN 0
    WHEN category_term = 'Long-term' THEN 300
    WHEN category_term = 'Short-term' THEN 301
    ELSE 0
END;
    """)

    op.execute("""
UPDATE sds_section8_dnel_dmel SET
category_dust_route_id = CASE
    WHEN category_dust_route = '-' THEN 0
    WHEN category_dust_route = '経皮 ; Dermal' THEN 400
    WHEN category_dust_route = '吸入 ; Inhalation' THEN 401
    WHEN category_dust_route = '経口 ; Oral' THEN 402
    WHEN category_dust_route = 'その他 ; Other' THEN 403
    ELSE 0
END;
    """)

    op.execute("""
UPDATE sds_section8_dnel_dmel SET
category_measurement_id = CASE
    WHEN category_measurement = '-' THEN 0
    WHEN category_measurement = 'Systemic' THEN 500
    WHEN category_measurement = 'Local' THEN 501
    ELSE 0
END;
    """)

    op.execute("""
UPDATE sds_section8_jsoh SET
category_concentration_id = CASE
    WHEN category_concentration = '-' THEN 0
    WHEN category_concentration = '許容濃度 ; Allowable Concentration' THEN 600
    WHEN category_concentration = '最大許容濃度 ; Maximum Permissible Concentration ; Ceiling' THEN 601
    ELSE 0
END;
    """)

    op.execute("""
UPDATE sds_section8_jsoh SET
category_dust_id = CASE
    WHEN category_dust = '-' THEN 0
    WHEN category_dust = '第1種粉塵 ; Class1' THEN 700
    WHEN category_dust = '第2種粉塵 ; Class2' THEN 701
    WHEN category_dust = '第3種粉塵 ; Class3' THEN 702
    ELSE 0
END;
    """)

    op.execute("""
UPDATE sds_section8_jsoh SET
category_dust_respirable_id = CASE
    WHEN category_dust_respirable = '-' THEN 0
    WHEN category_dust_respirable = '吸入性粉じん ; Inhalant' THEN 800
    WHEN category_dust_respirable = '総粉じん ; Total' THEN 801
    WHEN category_dust_respirable = 'その他 ; Other' THEN 802
    ELSE 0
END;
    """)

    op.drop_column("sds_section8_acgih", "category")
    op.drop_column("sds_section8_dnel_dmel", "category_user")
    op.drop_column("sds_section8_dnel_dmel", "category_term")
    op.drop_column("sds_section8_dnel_dmel", "category_dust_route")
    op.drop_column("sds_section8_dnel_dmel", "category_measurement")
    op.drop_column("sds_section8_jsoh", "category_concentration")
    op.drop_column("sds_section8_jsoh", "category_dust")
    op.drop_column("sds_section8_jsoh", "category_dust_respirable")    
    pass


def downgrade():
    op.add_column(
        "sds_section8_acgih",
        sa.Column(
            "category",
            sa.String(),
            index=True,
            server_default="",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section8_jsoh",
        sa.Column(
            "category_concentration",
            sa.String(),
            index=True,
            server_default="",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section8_jsoh",
        sa.Column(
            "category_dust",
            sa.String(),
            index=True,
            server_default="",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section8_jsoh",
        sa.Column(
            "category_dust_respirable",
            sa.String(),
            index=True,
            server_default="",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section8_dnel_dmel",
        sa.Column(
            "category_user",
            sa.String(),
            index=True,
            server_default="",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section8_dnel_dmel",
        sa.Column(
            "category_term",
            sa.String(),
            index=True,
            server_default="",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section8_dnel_dmel",
        sa.Column(
            "category_dust_route",
            sa.String(),
            index=True,
            server_default="",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section8_dnel_dmel",
        sa.Column(
            "category_measurement",
            sa.String(),
            index=True,
            server_default="",
            nullable=False,
        ),
    )

    op.execute("""
UPDATE sds_section8_acgih SET
category = CASE
    WHEN category_id = 0 THEN '-'
    WHEN category_id = 100 THEN 'TLV-TWA'
    WHEN category_id = 101 THEN 'TLV-STEL'
    WHEN category_id = 102 THEN 'C(Ceiling)'
    ELSE '-'
END;
    """)

    op.execute("""
UPDATE sds_section8_dnel_dmel SET
category_user = CASE
    WHEN category_user_id = 0 THEN '-'
    WHEN category_user_id = 200 THEN '作業者 ; Worker'
    WHEN category_user_id = 201 THEN '消費者 ; Consumer'
    WHEN category_user_id = 202 THEN 'その他 ; Other'
    ELSE '-'
END;
    """)

    op.execute("""
UPDATE sds_section8_dnel_dmel SET
category_term = CASE
    WHEN category_term_id = 0 THEN '-'
    WHEN category_term_id = 300 THEN 'Long-term'
    WHEN category_term_id = 301 THEN 'Short-term'
    ELSE '-'
END;
    """)

    op.execute("""
UPDATE sds_section8_dnel_dmel SET
category_dust_route = CASE
    WHEN category_dust_route_id = 0 THEN '-'
    WHEN category_dust_route_id = 400 THEN '経皮 ; Dermal'
    WHEN category_dust_route_id = 401 THEN '吸入 ; Inhalation'
    WHEN category_dust_route_id = 402 THEN '経口 ; Oral'
    WHEN category_dust_route_id = 403 THEN 'その他 ; Other'
    ELSE '-'
END;
    """)

    op.execute("""
UPDATE sds_section8_dnel_dmel SET
category_measurement = CASE
    WHEN category_measurement_id = 0 THEN '-'
    WHEN category_measurement_id = 500 THEN 'Systemic'
    WHEN category_measurement_id = 501 THEN 'Local'
    ELSE '-'
END;
    """)

    op.execute("""
UPDATE sds_section8_jsoh SET
category_concentration = CASE
    WHEN category_concentration_id = 0 THEN '-'
    WHEN category_concentration_id = 600 THEN '許容濃度 ; Allowable Concentration'
    WHEN category_concentration_id = 601 THEN '最大許容濃度 ; Maximum Permissible Concentration ; Ceiling'
    ELSE '-'
END;
    """)

    op.execute("""
UPDATE sds_section8_jsoh SET
category_dust = CASE
    WHEN category_dust_id = 0 THEN '-'
    WHEN category_dust_id = 700 THEN '第1種粉塵 ; Class1'
    WHEN category_dust_id = 701 THEN '第2種粉塵 ; Class2'
    WHEN category_dust_id = 702 THEN '第3種粉塵 ; Class3'
    ELSE '-'
END;
    """)

    op.execute("""
UPDATE sds_section8_jsoh SET
category_dust_respirable = CASE
    WHEN category_dust_respirable_id = 0 THEN '-'
    WHEN category_dust_respirable_id = 800 THEN '吸入性粉じん ; Inhalant'
    WHEN category_dust_respirable_id = 801 THEN '総粉じん ; Total'
    WHEN category_dust_respirable_id = 802 THEN 'その他 ; Other'
    ELSE '-'
END;
    """)

    op.drop_column("sds_section8_acgih", "category_id")
    op.drop_column("sds_section8_jsoh", "category_concentration_id")
    op.drop_column("sds_section8_jsoh", "category_dust_id")
    op.drop_column("sds_section8_jsoh", "category_dust_respirable_id")
    op.drop_column("sds_section8_dnel_dmel", "category_user_id")
    op.drop_column("sds_section8_dnel_dmel", "category_term_id")
    op.drop_column("sds_section8_dnel_dmel", "category_dust_route_id")
    op.drop_column("sds_section8_dnel_dmel", "category_measurement_id")
    pass
