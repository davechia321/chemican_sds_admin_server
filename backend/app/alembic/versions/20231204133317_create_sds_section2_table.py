"""create_sds_section2_table

Revision ID: 94cf0b838f22
Revises: 5e548e666484
Create Date: 2023-12-04 13:33:17.816457

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# revision identifiers, used by Alembic.
revision = '94cf0b838f22'
down_revision = '5e548e666484'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "sds_section2",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column(
            "sds_id",
            sa.String(),
            sa.ForeignKey("sds.uuid"),
            nullable=False,
            index=True,
        ),
        sa.Column(
            "sds_product_id",
            sa.Integer(),
            sa.ForeignKey("sds_product.id"),
            nullable=False,
            index=True,
        ),
        # マイグレーションのために一時的に作成したカラム
        sa.Column(
            "sds_section2_ghs_id",
            sa.Integer(),
            sa.ForeignKey("sds_section2_ghs.id"),
            nullable=True,
            index=True,
        ),
        # マイグレーションのために一時的に作成したカラム
        sa.Column(
            "sds_section2_ghs_reproductive_toxicity_id",
            sa.Integer(),
            sa.ForeignKey("sds_section2_ghs_reproductive_toxicity.id"),
            nullable=True,
            index=True,
        ),
        # マイグレーションのために一時的に作成したカラム
        sa.Column(
            "sds_section2_ghs_single_exposure_id",
            sa.Integer(),
            sa.ForeignKey("sds_section2_ghs_toxicity_single_exposure.id"),
            nullable=True,
            index=True,
        ),
        # マイグレーションのために一時的に作成したカラム
        sa.Column(
            "sds_section2_ghs_repeated_exposure_id",
            sa.Integer(),
            sa.ForeignKey("sds_section2_ghs_toxicity_repeated_exposure.id"),
            nullable=True,
            index=True,
        ),
        # マイグレーションのために一時的に作成したカラム
        sa.Column(
            "sds_section2_ghs_text",
            sa.String(),
            nullable=True,
            default="",
            index=True,
        ),
        sa.Column(
            "item_id",
            sa.Integer(),
            sa.ForeignKey("m_sds_section2_ghs_item.id"),
            nullable=False,
            index=True,
        ),
        sa.Column(
            "category_id",
            sa.Integer(),
            sa.ForeignKey("m_sds_section2_ghs_category.id"),
            nullable=False,
            index=True,
        ),
        sa.Column(
            'created_at',
            postgresql.TIMESTAMP(),
            server_default=sa.text('CURRENT_TIMESTAMP'),
            nullable=False,
            comment='登録日時',
        ),
        sa.Column(
            'updated_at',
            postgresql.TIMESTAMP(),
            server_default=sa.text('CURRENT_TIMESTAMP'),
            nullable=False,
            comment='最終更新日時',
        ),
        sa.Column(
            'deleted_at',
            postgresql.TIMESTAMP(),
            nullable=True,
            comment='削除日時',
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    # 火薬類・爆発物 / Explosives
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.explosives,
    1000000,
    CASE
        WHEN ss2g.explosives LIKE '%不安定爆発物 ; Unstable Explosive%' THEN 2000000
        WHEN ss2g.explosives LIKE '%等級 1.1 ; Division 1.1%' THEN 2000001
        WHEN ss2g.explosives LIKE '%等級 1.2 ; Division 1.2%' THEN 2000002
        WHEN ss2g.explosives LIKE '%等級 1.3 ; Division 1.3%' THEN 2000003
        WHEN ss2g.explosives LIKE '%等級 1.4 ; Division 1.4%' THEN 2000004
        WHEN ss2g.explosives LIKE '%等級 1.5 ; Division 1.5%' THEN 2000005
        WHEN ss2g.explosives LIKE '%等級 1.6 ; Division 1.6%' THEN 2000006
        WHEN ss2g.explosives LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.explosives LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.explosives, '|')) AS explosives
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    # 可燃性・引火性ガス / Flammable gases （including chemically unstable gases）
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.flammable_gases,
    1001000,
    CASE
        WHEN ss2g.flammable_gases LIKE '%区分1 ; Category1%' THEN 2001000
        WHEN ss2g.flammable_gases LIKE '%区分1A ; Category1A%' THEN 2001001
        WHEN ss2g.flammable_gases LIKE '%区分1B ; Category1B%' THEN 2001002
        WHEN ss2g.flammable_gases LIKE '%区分1C ; Category1C%' THEN 2001003
        WHEN ss2g.flammable_gases LIKE '%区分2 ; Category2%' THEN 2001004
        WHEN ss2g.flammable_gases LIKE '%区分2A ; Category2A%' THEN 2001005
        WHEN ss2g.flammable_gases LIKE '%区分2B ; Category2B%' THEN 2001006
        WHEN ss2g.flammable_gases LIKE '%区分2C ; Category2C%' THEN 2001007
        WHEN ss2g.flammable_gases LIKE '%区分3 ; Category3%' THEN 2001008
        WHEN ss2g.flammable_gases LIKE '%区分3A ; Category3A%' THEN 2001009
        WHEN ss2g.flammable_gases LIKE '%区分3B ; Category3B%' THEN 2001010
        WHEN ss2g.flammable_gases LIKE '%区分3C ; Category3C%' THEN 2001011
        WHEN ss2g.flammable_gases LIKE '%区分4 ; Category4%' THEN 2001012
        WHEN ss2g.flammable_gases LIKE '%区分4A ; Category4A%' THEN 2001013
        WHEN ss2g.flammable_gases LIKE '%区分4B ; Category4B%' THEN 2001014
        WHEN ss2g.flammable_gases LIKE '%区分4C ; Category4C%' THEN 2001015
        WHEN ss2g.flammable_gases LIKE '%区分5 ; Category5%' THEN 2001016
        WHEN ss2g.flammable_gases LIKE '%区分5A ; Category5A%' THEN 2001017
        WHEN ss2g.flammable_gases LIKE '%区分5B ; Category5B%' THEN 2001018
        WHEN ss2g.flammable_gases LIKE '%区分5C ; Category5C%' THEN 2001019
        WHEN ss2g.flammable_gases LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.flammable_gases LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.flammable_gases, '|')) AS flammable_gases
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    # 可燃性・引火性エアゾール / Aerosols
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.aerosols,
    1002000,
    CASE
        WHEN ss2g.aerosols LIKE '%区分1 ; Category1%' THEN 2002000
        WHEN ss2g.aerosols LIKE '%区分1A ; Category1A%' THEN 2002001
        WHEN ss2g.aerosols LIKE '%区分1B ; Category1B%' THEN 2002002
        WHEN ss2g.aerosols LIKE '%区分1C ; Category1C%' THEN 2002003
        WHEN ss2g.aerosols LIKE '%区分2 ; Category2%' THEN 2002004
        WHEN ss2g.aerosols LIKE '%区分2A ; Category2A%' THEN 2002005
        WHEN ss2g.aerosols LIKE '%区分2B ; Category2B%' THEN 2002006
        WHEN ss2g.aerosols LIKE '%区分2C ; Category2C%' THEN 2002007
        WHEN ss2g.aerosols LIKE '%区分3 ; Category3%' THEN 2002008
        WHEN ss2g.aerosols LIKE '%区分3A ; Category3A%' THEN 2002009
        WHEN ss2g.aerosols LIKE '%区分3B ; Category3B%' THEN 2002010
        WHEN ss2g.aerosols LIKE '%区分3C ; Category3C%' THEN 2002011
        WHEN ss2g.aerosols LIKE '%区分4 ; Category4%' THEN 2002012
        WHEN ss2g.aerosols LIKE '%区分4A ; Category4A%' THEN 2002013
        WHEN ss2g.aerosols LIKE '%区分4B ; Category4B%' THEN 2002014
        WHEN ss2g.aerosols LIKE '%区分4C ; Category4C%' THEN 2002015
        WHEN ss2g.aerosols LIKE '%区分5 ; Category5%' THEN 2002016
        WHEN ss2g.aerosols LIKE '%区分5A ; Category5A%' THEN 2002017
        WHEN ss2g.aerosols LIKE '%区分5B ; Category5B%' THEN 2002018
        WHEN ss2g.aerosols LIKE '%区分5C ; Category5C%' THEN 2002019
        WHEN ss2g.aerosols LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.aerosols LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.aerosols, '|')) AS aerosols
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    # 支燃性・酸化性ガス / Oxidizing gases
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.oxidizing_gases,
    1003000,
    CASE
        WHEN ss2g.oxidizing_gases LIKE '%区分1 ; Category1%' THEN 2003000
        WHEN ss2g.oxidizing_gases LIKE '%区分1A ; Category1A%' THEN 2003001
        WHEN ss2g.oxidizing_gases LIKE '%区分1B ; Category1B%' THEN 2003002
        WHEN ss2g.oxidizing_gases LIKE '%区分1C ; Category1C%' THEN 2003003
        WHEN ss2g.oxidizing_gases LIKE '%区分2 ; Category2%' THEN 2003004
        WHEN ss2g.oxidizing_gases LIKE '%区分2A ; Category2A%' THEN 2003005
        WHEN ss2g.oxidizing_gases LIKE '%区分2B ; Category2B%' THEN 2003006
        WHEN ss2g.oxidizing_gases LIKE '%区分2C ; Category2C%' THEN 2003007
        WHEN ss2g.oxidizing_gases LIKE '%区分3 ; Category3%' THEN 2003008
        WHEN ss2g.oxidizing_gases LIKE '%区分3A ; Category3A%' THEN 2003009
        WHEN ss2g.oxidizing_gases LIKE '%区分3B ; Category3B%' THEN 2003010
        WHEN ss2g.oxidizing_gases LIKE '%区分3C ; Category3C%' THEN 2003011
        WHEN ss2g.oxidizing_gases LIKE '%区分4 ; Category4%' THEN 2003012
        WHEN ss2g.oxidizing_gases LIKE '%区分4A ; Category4A%' THEN 2003013
        WHEN ss2g.oxidizing_gases LIKE '%区分4B ; Category4B%' THEN 2003014
        WHEN ss2g.oxidizing_gases LIKE '%区分4C ; Category4C%' THEN 2003015
        WHEN ss2g.oxidizing_gases LIKE '%区分5 ; Category5%' THEN 2003016
        WHEN ss2g.oxidizing_gases LIKE '%区分5A ; Category5A%' THEN 2003017
        WHEN ss2g.oxidizing_gases LIKE '%区分5B ; Category5B%' THEN 2003018
        WHEN ss2g.oxidizing_gases LIKE '%区分5C ; Category5C%' THEN 2003019
        WHEN ss2g.oxidizing_gases LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.oxidizing_gases LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.oxidizing_gases, '|')) AS oxidizing_gases
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)

    # 高圧ガス / Gases under pressure
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.gases_under_pressure,
    1004000,
    CASE
        WHEN ss2g.gases_under_pressure LIKE '%圧縮ガス ; Compressed gas%' THEN 2004000
        WHEN ss2g.gases_under_pressure LIKE '%液化ガス ; Liquefied gas%' THEN 2004001
        WHEN ss2g.gases_under_pressure LIKE '%深冷液化ガス ; Refrigerated liquefied gas%' THEN 2004002
        WHEN ss2g.gases_under_pressure LIKE '%溶解ガス ; Dissolved gas%' THEN 2004003
        WHEN ss2g.gases_under_pressure LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.gases_under_pressure LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.gases_under_pressure, '|')) AS gases_under_pressure
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    # 引火性液体 / Flammable liquids
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.flammable_liquids,
    1005000,
    CASE
        WHEN ss2g.flammable_liquids LIKE '%区分1 ; Category1%' THEN 2005000
        WHEN ss2g.flammable_liquids LIKE '%区分1A ; Category1A%' THEN 2005001
        WHEN ss2g.flammable_liquids LIKE '%区分1B ; Category1B%' THEN 2005002
        WHEN ss2g.flammable_liquids LIKE '%区分1C ; Category1C%' THEN 2005003
        WHEN ss2g.flammable_liquids LIKE '%区分2 ; Category2%' THEN 2005004
        WHEN ss2g.flammable_liquids LIKE '%区分2A ; Category2A%' THEN 2005005
        WHEN ss2g.flammable_liquids LIKE '%区分2B ; Category2B%' THEN 2005006
        WHEN ss2g.flammable_liquids LIKE '%区分2C ; Category2C%' THEN 2005007
        WHEN ss2g.flammable_liquids LIKE '%区分3 ; Category3%' THEN 2005008
        WHEN ss2g.flammable_liquids LIKE '%区分3A ; Category3A%' THEN 2005009
        WHEN ss2g.flammable_liquids LIKE '%区分3B ; Category3B%' THEN 2005010
        WHEN ss2g.flammable_liquids LIKE '%区分3C ; Category3C%' THEN 2005011
        WHEN ss2g.flammable_liquids LIKE '%区分4 ; Category4%' THEN 2005012
        WHEN ss2g.flammable_liquids LIKE '%区分4A ; Category4A%' THEN 2005013
        WHEN ss2g.flammable_liquids LIKE '%区分4B ; Category4B%' THEN 2005014
        WHEN ss2g.flammable_liquids LIKE '%区分4C ; Category4C%' THEN 2005015
        WHEN ss2g.flammable_liquids LIKE '%区分5 ; Category5%' THEN 2005016
        WHEN ss2g.flammable_liquids LIKE '%区分5A ; Category5A%' THEN 2005017
        WHEN ss2g.flammable_liquids LIKE '%区分5B ; Category5B%' THEN 2005018
        WHEN ss2g.flammable_liquids LIKE '%区分5C ; Category5C%' THEN 2005019
        WHEN ss2g.flammable_liquids LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.flammable_liquids LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.flammable_liquids, '|')) AS flammable_liquids
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    # 可燃性固体 / Flammable solids
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.flammable_solids,
    1006000,
    CASE
        WHEN ss2g.flammable_solids LIKE '%区分1 ; Category1%' THEN 2006000
        WHEN ss2g.flammable_solids LIKE '%区分1A ; Category1A%' THEN 2006001
        WHEN ss2g.flammable_solids LIKE '%区分1B ; Category1B%' THEN 2006002
        WHEN ss2g.flammable_solids LIKE '%区分1C ; Category1C%' THEN 2006003
        WHEN ss2g.flammable_solids LIKE '%区分2 ; Category2%' THEN 2006004
        WHEN ss2g.flammable_solids LIKE '%区分2A ; Category2A%' THEN 2006005
        WHEN ss2g.flammable_solids LIKE '%区分2B ; Category2B%' THEN 2006006
        WHEN ss2g.flammable_solids LIKE '%区分2C ; Category2C%' THEN 2006007
        WHEN ss2g.flammable_solids LIKE '%区分3 ; Category3%' THEN 2006008
        WHEN ss2g.flammable_solids LIKE '%区分3A ; Category3A%' THEN 2006009
        WHEN ss2g.flammable_solids LIKE '%区分3B ; Category3B%' THEN 2006010
        WHEN ss2g.flammable_solids LIKE '%区分3C ; Category3C%' THEN 2006011
        WHEN ss2g.flammable_solids LIKE '%区分4 ; Category4%' THEN 2006012
        WHEN ss2g.flammable_solids LIKE '%区分4A ; Category4A%' THEN 2006013
        WHEN ss2g.flammable_solids LIKE '%区分4B ; Category4B%' THEN 2006014
        WHEN ss2g.flammable_solids LIKE '%区分4C ; Category4C%' THEN 2006015
        WHEN ss2g.flammable_solids LIKE '%区分5 ; Category5%' THEN 2006016
        WHEN ss2g.flammable_solids LIKE '%区分5A ; Category5A%' THEN 2006017
        WHEN ss2g.flammable_solids LIKE '%区分5B ; Category5B%' THEN 2006018
        WHEN ss2g.flammable_solids LIKE '%区分5C ; Category5C%' THEN 2006019
        WHEN ss2g.flammable_solids LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.flammable_solids LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.flammable_solids, '|')) AS flammable_solids
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)

    # 自己反応性化学品 / Self-reactive substances and mixtures
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.self_reactive,
    1007000,
    CASE
        WHEN ss2g.self_reactive LIKE '%タイプ A ; TypeA%' THEN 2007000
        WHEN ss2g.self_reactive LIKE '%タイプ B ; TypeB%' THEN 2007001
        WHEN ss2g.self_reactive LIKE '%タイプ C ; TypeC%' THEN 2007002
        WHEN ss2g.self_reactive LIKE '%タイプ D ; TypeD%' THEN 2007003
        WHEN ss2g.self_reactive LIKE '%タイプ E ; TypeE%' THEN 2007004
        WHEN ss2g.self_reactive LIKE '%タイプ F ; TypeF%' THEN 2007005
        WHEN ss2g.self_reactive LIKE '%タイプ G ; TypeG%' THEN 2007006
        WHEN ss2g.self_reactive LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.self_reactive LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.self_reactive, '|')) AS self_reactive
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    # 自然発火性液体 / Pyrophoric liquids
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.pyrophoric_liquids,
    1008000,
    CASE
        WHEN ss2g.pyrophoric_liquids LIKE '%区分1 ; Category1%' THEN 2008000
        WHEN ss2g.pyrophoric_liquids LIKE '%区分1A ; Category1A%' THEN 2008001
        WHEN ss2g.pyrophoric_liquids LIKE '%区分1B ; Category1B%' THEN 2008002
        WHEN ss2g.pyrophoric_liquids LIKE '%区分1C ; Category1C%' THEN 2008003
        WHEN ss2g.pyrophoric_liquids LIKE '%区分2 ; Category2%' THEN 2008004
        WHEN ss2g.pyrophoric_liquids LIKE '%区分2A ; Category2A%' THEN 2008005
        WHEN ss2g.pyrophoric_liquids LIKE '%区分2B ; Category2B%' THEN 2008006
        WHEN ss2g.pyrophoric_liquids LIKE '%区分2C ; Category2C%' THEN 2008007
        WHEN ss2g.pyrophoric_liquids LIKE '%区分3 ; Category3%' THEN 2008008
        WHEN ss2g.pyrophoric_liquids LIKE '%区分3A ; Category3A%' THEN 2008009
        WHEN ss2g.pyrophoric_liquids LIKE '%区分3B ; Category3B%' THEN 2008010
        WHEN ss2g.pyrophoric_liquids LIKE '%区分3C ; Category3C%' THEN 2008011
        WHEN ss2g.pyrophoric_liquids LIKE '%区分4 ; Category4%' THEN 2008012
        WHEN ss2g.pyrophoric_liquids LIKE '%区分4A ; Category4A%' THEN 2008013
        WHEN ss2g.pyrophoric_liquids LIKE '%区分4B ; Category4B%' THEN 2008014
        WHEN ss2g.pyrophoric_liquids LIKE '%区分4C ; Category4C%' THEN 2008015
        WHEN ss2g.pyrophoric_liquids LIKE '%区分5 ; Category5%' THEN 2008016
        WHEN ss2g.pyrophoric_liquids LIKE '%区分5A ; Category5A%' THEN 2008017
        WHEN ss2g.pyrophoric_liquids LIKE '%区分5B ; Category5B%' THEN 2008018
        WHEN ss2g.pyrophoric_liquids LIKE '%区分5C ; Category5C%' THEN 2008019
        WHEN ss2g.pyrophoric_liquids LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.pyrophoric_liquids LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.pyrophoric_liquids, '|')) AS pyrophoric_liquids
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    # 自然発火性固体 / Pyrophoric solids
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.pyrophoric_solids,
    1009000,
    CASE
        WHEN ss2g.pyrophoric_solids LIKE '%区分1 ; Category1%' THEN 2009000
        WHEN ss2g.pyrophoric_solids LIKE '%区分1A ; Category1A%' THEN 2009001
        WHEN ss2g.pyrophoric_solids LIKE '%区分1B ; Category1B%' THEN 2009002
        WHEN ss2g.pyrophoric_solids LIKE '%区分1C ; Category1C%' THEN 2009003
        WHEN ss2g.pyrophoric_solids LIKE '%区分2 ; Category2%' THEN 2009004
        WHEN ss2g.pyrophoric_solids LIKE '%区分2A ; Category2A%' THEN 2009005
        WHEN ss2g.pyrophoric_solids LIKE '%区分2B ; Category2B%' THEN 2009006
        WHEN ss2g.pyrophoric_solids LIKE '%区分2C ; Category2C%' THEN 2009007
        WHEN ss2g.pyrophoric_solids LIKE '%区分3 ; Category3%' THEN 2009008
        WHEN ss2g.pyrophoric_solids LIKE '%区分3A ; Category3A%' THEN 2009009
        WHEN ss2g.pyrophoric_solids LIKE '%区分3B ; Category3B%' THEN 2009010
        WHEN ss2g.pyrophoric_solids LIKE '%区分3C ; Category3C%' THEN 2009011
        WHEN ss2g.pyrophoric_solids LIKE '%区分4 ; Category4%' THEN 2009012
        WHEN ss2g.pyrophoric_solids LIKE '%区分4A ; Category4A%' THEN 2009013
        WHEN ss2g.pyrophoric_solids LIKE '%区分4B ; Category4B%' THEN 2009014
        WHEN ss2g.pyrophoric_solids LIKE '%区分4C ; Category4C%' THEN 2009015
        WHEN ss2g.pyrophoric_solids LIKE '%区分5 ; Category5%' THEN 2009016
        WHEN ss2g.pyrophoric_solids LIKE '%区分5A ; Category5A%' THEN 2009017
        WHEN ss2g.pyrophoric_solids LIKE '%区分5B ; Category5B%' THEN 2009018
        WHEN ss2g.pyrophoric_solids LIKE '%区分5C ; Category5C%' THEN 2009019
        WHEN ss2g.pyrophoric_solids LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.pyrophoric_solids LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.pyrophoric_solids, '|')) AS pyrophoric_solids
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    # 自己発熱性化学品 / Self-heating substances and mixtures
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.self_heating,
    1010000,
    CASE
        WHEN ss2g.self_heating LIKE '%区分1 ; Category1%' THEN 2010000
        WHEN ss2g.self_heating LIKE '%区分1A ; Category1A%' THEN 2010001
        WHEN ss2g.self_heating LIKE '%区分1B ; Category1B%' THEN 2010002
        WHEN ss2g.self_heating LIKE '%区分1C ; Category1C%' THEN 2010003
        WHEN ss2g.self_heating LIKE '%区分2 ; Category2%' THEN 2010004
        WHEN ss2g.self_heating LIKE '%区分2A ; Category2A%' THEN 2010005
        WHEN ss2g.self_heating LIKE '%区分2B ; Category2B%' THEN 2010006
        WHEN ss2g.self_heating LIKE '%区分2C ; Category2C%' THEN 2010007
        WHEN ss2g.self_heating LIKE '%区分3 ; Category3%' THEN 2010008
        WHEN ss2g.self_heating LIKE '%区分3A ; Category3A%' THEN 2010009
        WHEN ss2g.self_heating LIKE '%区分3B ; Category3B%' THEN 2010010
        WHEN ss2g.self_heating LIKE '%区分3C ; Category3C%' THEN 2010011
        WHEN ss2g.self_heating LIKE '%区分4 ; Category4%' THEN 2010012
        WHEN ss2g.self_heating LIKE '%区分4A ; Category4A%' THEN 2010013
        WHEN ss2g.self_heating LIKE '%区分4B ; Category4B%' THEN 2010014
        WHEN ss2g.self_heating LIKE '%区分4C ; Category4C%' THEN 2010015
        WHEN ss2g.self_heating LIKE '%区分5 ; Category5%' THEN 2010016
        WHEN ss2g.self_heating LIKE '%区分5A ; Category5A%' THEN 2010017
        WHEN ss2g.self_heating LIKE '%区分5B ; Category5B%' THEN 2010018
        WHEN ss2g.self_heating LIKE '%区分5C ; Category5C%' THEN 2010019
        WHEN ss2g.self_heating LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.self_heating LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.self_heating, '|')) AS self_heating
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    # 水反応可燃性化学品 / Substances and mixtures which, in contact with water, emit flamm
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.substances_and_mixtures,
    1011000,
    CASE
        WHEN ss2g.substances_and_mixtures LIKE '%区分1 ; Category1%' THEN 2011000
        WHEN ss2g.substances_and_mixtures LIKE '%区分1A ; Category1A%' THEN 2011001
        WHEN ss2g.substances_and_mixtures LIKE '%区分1B ; Category1B%' THEN 2011002
        WHEN ss2g.substances_and_mixtures LIKE '%区分1C ; Category1C%' THEN 2011003
        WHEN ss2g.substances_and_mixtures LIKE '%区分2 ; Category2%' THEN 2011004
        WHEN ss2g.substances_and_mixtures LIKE '%区分2A ; Category2A%' THEN 2011005
        WHEN ss2g.substances_and_mixtures LIKE '%区分2B ; Category2B%' THEN 2011006
        WHEN ss2g.substances_and_mixtures LIKE '%区分2C ; Category2C%' THEN 2011007
        WHEN ss2g.substances_and_mixtures LIKE '%区分3 ; Category3%' THEN 2011008
        WHEN ss2g.substances_and_mixtures LIKE '%区分3A ; Category3A%' THEN 2011009
        WHEN ss2g.substances_and_mixtures LIKE '%区分3B ; Category3B%' THEN 2011010
        WHEN ss2g.substances_and_mixtures LIKE '%区分3C ; Category3C%' THEN 2011011
        WHEN ss2g.substances_and_mixtures LIKE '%区分4 ; Category4%' THEN 2011012
        WHEN ss2g.substances_and_mixtures LIKE '%区分4A ; Category4A%' THEN 2011013
        WHEN ss2g.substances_and_mixtures LIKE '%区分4B ; Category4B%' THEN 2011014
        WHEN ss2g.substances_and_mixtures LIKE '%区分4C ; Category4C%' THEN 2011015
        WHEN ss2g.substances_and_mixtures LIKE '%区分5 ; Category5%' THEN 2011016
        WHEN ss2g.substances_and_mixtures LIKE '%区分5A ; Category5A%' THEN 2011017
        WHEN ss2g.substances_and_mixtures LIKE '%区分5B ; Category5B%' THEN 2011018
        WHEN ss2g.substances_and_mixtures LIKE '%区分5C ; Category5C%' THEN 2011019
        WHEN ss2g.substances_and_mixtures LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.substances_and_mixtures LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.substances_and_mixtures, '|')) AS substances_and_mixtures
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    # 酸化性液体 / Oxidizing liquids
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.oxidizing_liquids,
    1012000,
    CASE
        WHEN ss2g.oxidizing_liquids LIKE '%区分1 ; Category1%' THEN 2012000
        WHEN ss2g.oxidizing_liquids LIKE '%区分1A ; Category1A%' THEN 2012001
        WHEN ss2g.oxidizing_liquids LIKE '%区分1B ; Category1B%' THEN 2012002
        WHEN ss2g.oxidizing_liquids LIKE '%区分1C ; Category1C%' THEN 2012003
        WHEN ss2g.oxidizing_liquids LIKE '%区分2 ; Category2%' THEN 2012004
        WHEN ss2g.oxidizing_liquids LIKE '%区分2A ; Category2A%' THEN 2012005
        WHEN ss2g.oxidizing_liquids LIKE '%区分2B ; Category2B%' THEN 2012006
        WHEN ss2g.oxidizing_liquids LIKE '%区分2C ; Category2C%' THEN 2012007
        WHEN ss2g.oxidizing_liquids LIKE '%区分3 ; Category3%' THEN 2012008
        WHEN ss2g.oxidizing_liquids LIKE '%区分3A ; Category3A%' THEN 2012009
        WHEN ss2g.oxidizing_liquids LIKE '%区分3B ; Category3B%' THEN 2012010
        WHEN ss2g.oxidizing_liquids LIKE '%区分3C ; Category3C%' THEN 2012011
        WHEN ss2g.oxidizing_liquids LIKE '%区分4 ; Category4%' THEN 2012012
        WHEN ss2g.oxidizing_liquids LIKE '%区分4A ; Category4A%' THEN 2012013
        WHEN ss2g.oxidizing_liquids LIKE '%区分4B ; Category4B%' THEN 2012014
        WHEN ss2g.oxidizing_liquids LIKE '%区分4C ; Category4C%' THEN 2012015
        WHEN ss2g.oxidizing_liquids LIKE '%区分5 ; Category5%' THEN 2012016
        WHEN ss2g.oxidizing_liquids LIKE '%区分5A ; Category5A%' THEN 2012017
        WHEN ss2g.oxidizing_liquids LIKE '%区分5B ; Category5B%' THEN 2012018
        WHEN ss2g.oxidizing_liquids LIKE '%区分5C ; Category5C%' THEN 2012019
        WHEN ss2g.oxidizing_liquids LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.oxidizing_liquids LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.oxidizing_liquids, '|')) AS oxidizing_liquids
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)

    # 酸化性固体 / Oxidizing solids
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.oxidizing_solids,
    1013000,
    CASE
        WHEN ss2g.oxidizing_solids LIKE '%区分1 ; Category1%' THEN 2013000
        WHEN ss2g.oxidizing_solids LIKE '%区分1A ; Category1A%' THEN 2013001
        WHEN ss2g.oxidizing_solids LIKE '%区分1B ; Category1B%' THEN 2013002
        WHEN ss2g.oxidizing_solids LIKE '%区分1C ; Category1C%' THEN 2013003
        WHEN ss2g.oxidizing_solids LIKE '%区分2 ; Category2%' THEN 2013004
        WHEN ss2g.oxidizing_solids LIKE '%区分2A ; Category2A%' THEN 2013005
        WHEN ss2g.oxidizing_solids LIKE '%区分2B ; Category2B%' THEN 2013006
        WHEN ss2g.oxidizing_solids LIKE '%区分2C ; Category2C%' THEN 2013007
        WHEN ss2g.oxidizing_solids LIKE '%区分3 ; Category3%' THEN 2013008
        WHEN ss2g.oxidizing_solids LIKE '%区分3A ; Category3A%' THEN 2013009
        WHEN ss2g.oxidizing_solids LIKE '%区分3B ; Category3B%' THEN 2013010
        WHEN ss2g.oxidizing_solids LIKE '%区分3C ; Category3C%' THEN 2013011
        WHEN ss2g.oxidizing_solids LIKE '%区分4 ; Category4%' THEN 2013012
        WHEN ss2g.oxidizing_solids LIKE '%区分4A ; Category4A%' THEN 2013013
        WHEN ss2g.oxidizing_solids LIKE '%区分4B ; Category4B%' THEN 2013014
        WHEN ss2g.oxidizing_solids LIKE '%区分4C ; Category4C%' THEN 2013015
        WHEN ss2g.oxidizing_solids LIKE '%区分5 ; Category5%' THEN 2013016
        WHEN ss2g.oxidizing_solids LIKE '%区分5A ; Category5A%' THEN 2013017
        WHEN ss2g.oxidizing_solids LIKE '%区分5B ; Category5B%' THEN 2013018
        WHEN ss2g.oxidizing_solids LIKE '%区分5C ; Category5C%' THEN 2013019
        WHEN ss2g.oxidizing_solids LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.oxidizing_solids LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.oxidizing_solids, '|')) AS oxidizing_solids
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    # 有機過酸化物 / Organic peroxides
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.organic_peroxides,
    1014000,
    CASE
        WHEN ss2g.organic_peroxides LIKE '%タイプ A ; TypeA%' THEN 2014000
        WHEN ss2g.organic_peroxides LIKE '%タイプ B ; TypeB%' THEN 2014001
        WHEN ss2g.organic_peroxides LIKE '%タイプ C ; TypeC%' THEN 2014002
        WHEN ss2g.organic_peroxides LIKE '%タイプ D ; TypeD%' THEN 2014003
        WHEN ss2g.organic_peroxides LIKE '%タイプ E ; TypeE%' THEN 2014004
        WHEN ss2g.organic_peroxides LIKE '%タイプ F ; TypeF%' THEN 2014005
        WHEN ss2g.organic_peroxides LIKE '%タイプ G ; TypeG%' THEN 2014006
        WHEN ss2g.organic_peroxides LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.organic_peroxides LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.organic_peroxides, '|')) AS organic_peroxides
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    # 金属腐食性物質 / Corrosive to metals
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.corrosive_to_metals,
    1015000,
    CASE
        WHEN ss2g.corrosive_to_metals LIKE '%区分1 ; Category1%' THEN 2015000
        WHEN ss2g.corrosive_to_metals LIKE '%区分1A ; Category1A%' THEN 2015001
        WHEN ss2g.corrosive_to_metals LIKE '%区分1B ; Category1B%' THEN 2015002
        WHEN ss2g.corrosive_to_metals LIKE '%区分1C ; Category1C%' THEN 2015003
        WHEN ss2g.corrosive_to_metals LIKE '%区分2 ; Category2%' THEN 2015004
        WHEN ss2g.corrosive_to_metals LIKE '%区分2A ; Category2A%' THEN 2015005
        WHEN ss2g.corrosive_to_metals LIKE '%区分2B ; Category2B%' THEN 2015006
        WHEN ss2g.corrosive_to_metals LIKE '%区分2C ; Category2C%' THEN 2015007
        WHEN ss2g.corrosive_to_metals LIKE '%区分3 ; Category3%' THEN 2015008
        WHEN ss2g.corrosive_to_metals LIKE '%区分3A ; Category3A%' THEN 2015009
        WHEN ss2g.corrosive_to_metals LIKE '%区分3B ; Category3B%' THEN 2015010
        WHEN ss2g.corrosive_to_metals LIKE '%区分3C ; Category3C%' THEN 2015011
        WHEN ss2g.corrosive_to_metals LIKE '%区分4 ; Category4%' THEN 2015012
        WHEN ss2g.corrosive_to_metals LIKE '%区分4A ; Category4A%' THEN 2015013
        WHEN ss2g.corrosive_to_metals LIKE '%区分4B ; Category4B%' THEN 2015014
        WHEN ss2g.corrosive_to_metals LIKE '%区分4C ; Category4C%' THEN 2015015
        WHEN ss2g.corrosive_to_metals LIKE '%区分5 ; Category5%' THEN 2015016
        WHEN ss2g.corrosive_to_metals LIKE '%区分5A ; Category5A%' THEN 2015017
        WHEN ss2g.corrosive_to_metals LIKE '%区分5B ; Category5B%' THEN 2015018
        WHEN ss2g.corrosive_to_metals LIKE '%区分5C ; Category5C%' THEN 2015019
        WHEN ss2g.corrosive_to_metals LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.corrosive_to_metals LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.corrosive_to_metals, '|')) AS corrosive_to_metals
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    # 鈍性化爆発物 / Desensitized explosives
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.desensitized_explosives,
    1016000,
    CASE
        WHEN ss2g.desensitized_explosives LIKE '%区分1 ; Category1%' THEN 2016000
        WHEN ss2g.desensitized_explosives LIKE '%区分1A ; Category1A%' THEN 2016001
        WHEN ss2g.desensitized_explosives LIKE '%区分1B ; Category1B%' THEN 2016002
        WHEN ss2g.desensitized_explosives LIKE '%区分1C ; Category1C%' THEN 2016003
        WHEN ss2g.desensitized_explosives LIKE '%区分2 ; Category2%' THEN 2016004
        WHEN ss2g.desensitized_explosives LIKE '%区分2A ; Category2A%' THEN 2016005
        WHEN ss2g.desensitized_explosives LIKE '%区分2B ; Category2B%' THEN 2016006
        WHEN ss2g.desensitized_explosives LIKE '%区分2C ; Category2C%' THEN 2016007
        WHEN ss2g.desensitized_explosives LIKE '%区分3 ; Category3%' THEN 2016008
        WHEN ss2g.desensitized_explosives LIKE '%区分3A ; Category3A%' THEN 2016009
        WHEN ss2g.desensitized_explosives LIKE '%区分3B ; Category3B%' THEN 2016010
        WHEN ss2g.desensitized_explosives LIKE '%区分3C ; Category3C%' THEN 2016011
        WHEN ss2g.desensitized_explosives LIKE '%区分4 ; Category4%' THEN 2016012
        WHEN ss2g.desensitized_explosives LIKE '%区分4A ; Category4A%' THEN 2016013
        WHEN ss2g.desensitized_explosives LIKE '%区分4B ; Category4B%' THEN 2016014
        WHEN ss2g.desensitized_explosives LIKE '%区分4C ; Category4C%' THEN 2016015
        WHEN ss2g.desensitized_explosives LIKE '%区分5 ; Category5%' THEN 2016016
        WHEN ss2g.desensitized_explosives LIKE '%区分5A ; Category5A%' THEN 2016017
        WHEN ss2g.desensitized_explosives LIKE '%区分5B ; Category5B%' THEN 2016018
        WHEN ss2g.desensitized_explosives LIKE '%区分5C ; Category5C%' THEN 2016019
        WHEN ss2g.desensitized_explosives LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.desensitized_explosives LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.desensitized_explosives, '|')) AS desensitized_explosives
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    # 急性毒性（経口） / Acute toxicity （Oral）
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.acute_toxicity_oral,
    1017000,
    CASE
        WHEN ss2g.acute_toxicity_oral LIKE '%区分1 ; Category1%' THEN 2017000
        WHEN ss2g.acute_toxicity_oral LIKE '%区分1A ; Category1A%' THEN 2017001
        WHEN ss2g.acute_toxicity_oral LIKE '%区分1B ; Category1B%' THEN 2017002
        WHEN ss2g.acute_toxicity_oral LIKE '%区分1C ; Category1C%' THEN 2017003
        WHEN ss2g.acute_toxicity_oral LIKE '%区分2 ; Category2%' THEN 2017004
        WHEN ss2g.acute_toxicity_oral LIKE '%区分2A ; Category2A%' THEN 2017005
        WHEN ss2g.acute_toxicity_oral LIKE '%区分2B ; Category2B%' THEN 2017006
        WHEN ss2g.acute_toxicity_oral LIKE '%区分2C ; Category2C%' THEN 2017007
        WHEN ss2g.acute_toxicity_oral LIKE '%区分3 ; Category3%' THEN 2017008
        WHEN ss2g.acute_toxicity_oral LIKE '%区分3A ; Category3A%' THEN 2017009
        WHEN ss2g.acute_toxicity_oral LIKE '%区分3B ; Category3B%' THEN 2017010
        WHEN ss2g.acute_toxicity_oral LIKE '%区分3C ; Category3C%' THEN 2017011
        WHEN ss2g.acute_toxicity_oral LIKE '%区分4 ; Category4%' THEN 2017012
        WHEN ss2g.acute_toxicity_oral LIKE '%区分4A ; Category4A%' THEN 2017013
        WHEN ss2g.acute_toxicity_oral LIKE '%区分4B ; Category4B%' THEN 2017014
        WHEN ss2g.acute_toxicity_oral LIKE '%区分4C ; Category4C%' THEN 2017015
        WHEN ss2g.acute_toxicity_oral LIKE '%区分5 ; Category5%' THEN 2017016
        WHEN ss2g.acute_toxicity_oral LIKE '%区分5A ; Category5A%' THEN 2017017
        WHEN ss2g.acute_toxicity_oral LIKE '%区分5B ; Category5B%' THEN 2017018
        WHEN ss2g.acute_toxicity_oral LIKE '%区分5C ; Category5C%' THEN 2017019
        WHEN ss2g.acute_toxicity_oral LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.acute_toxicity_oral LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.acute_toxicity_oral, '|')) AS acute_toxicity_oral
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    # 急性毒性（経皮） / Acute toxicity （Dermal）
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.acute_toxicity_dermal,
    1018000,
    CASE
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分1 ; Category1%' THEN 2018000
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分1A ; Category1A%' THEN 2018001
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分1B ; Category1B%' THEN 2018002
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分1C ; Category1C%' THEN 2018003
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分2 ; Category2%' THEN 2018004
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分2A ; Category2A%' THEN 2018005
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分2B ; Category2B%' THEN 2018006
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分2C ; Category2C%' THEN 2018007
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分3 ; Category3%' THEN 2018008
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分3A ; Category3A%' THEN 2018009
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分3B ; Category3B%' THEN 2018010
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分3C ; Category3C%' THEN 2018011
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分4 ; Category4%' THEN 2018012
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分4A ; Category4A%' THEN 2018013
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分4B ; Category4B%' THEN 2018014
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分4C ; Category4C%' THEN 2018015
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分5 ; Category5%' THEN 2018016
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分5A ; Category5A%' THEN 2018017
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分5B ; Category5B%' THEN 2018018
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分5C ; Category5C%' THEN 2018019
        WHEN ss2g.acute_toxicity_dermal LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.acute_toxicity_dermal LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.acute_toxicity_dermal, '|')) AS acute_toxicity_dermal
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    #  急性毒性（吸入：気体・ガス） / Acute toxicity （Inhalation: Gases）
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.acute_toxicity_inhalation_gases,
    1019000,
    CASE
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分1 ; Category1%' THEN 2019000
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分1A ; Category1A%' THEN 2019001
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分1B ; Category1B%' THEN 2019002
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分1C ; Category1C%' THEN 2019003
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分2 ; Category2%' THEN 2019004
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分2A ; Category2A%' THEN 2019005
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分2B ; Category2B%' THEN 2019006
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分2C ; Category2C%' THEN 2019007
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分3 ; Category3%' THEN 2019008
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分3A ; Category3A%' THEN 2019009
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分3B ; Category3B%' THEN 2019010
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分3C ; Category3C%' THEN 2019011
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分4 ; Category4%' THEN 2019012
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分4A ; Category4A%' THEN 2019013
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分4B ; Category4B%' THEN 2019014
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分4C ; Category4C%' THEN 2019015
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分5 ; Category5%' THEN 2019016
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分5A ; Category5A%' THEN 2019017
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分5B ; Category5B%' THEN 2019018
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分5C ; Category5C%' THEN 2019019
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.acute_toxicity_inhalation_gases LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.acute_toxicity_inhalation_gases, '|')) AS acute_toxicity_inhalation_gases
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    #  急性毒性（吸入：蒸気） / Acute toxicity （Inhalation: Vapours）
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.acute_toxicity_inhalation_vapours,
    1020000,
    CASE
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分1 ; Category1%' THEN 2020000
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分1A ; Category1A%' THEN 2020001
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分1B ; Category1B%' THEN 2020002
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分1C ; Category1C%' THEN 2020003
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分2 ; Category2%' THEN 2020004
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分2A ; Category2A%' THEN 2020005
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分2B ; Category2B%' THEN 2020006
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分2C ; Category2C%' THEN 2020007
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分3 ; Category3%' THEN 2020008
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分3A ; Category3A%' THEN 2020009
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分3B ; Category3B%' THEN 2020010
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分3C ; Category3C%' THEN 2020011
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分4 ; Category4%' THEN 2020012
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分4A ; Category4A%' THEN 2020013
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分4B ; Category4B%' THEN 2020014
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分4C ; Category4C%' THEN 2020015
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分5 ; Category5%' THEN 2020016
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分5A ; Category5A%' THEN 2020017
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分5B ; Category5B%' THEN 2020018
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分5C ; Category5C%' THEN 2020019
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.acute_toxicity_inhalation_vapours LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.acute_toxicity_inhalation_vapours, '|')) AS acute_toxicity_inhalation_vapours
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    #  急性毒性（吸入：粉じん） / Acute toxicity （Inhalation: Dusts）
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.acute_toxicity_inhalation_dusts,
    1021000,
    CASE
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分1 ; Category1%' THEN 2021000
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分1A ; Category1A%' THEN 2021001
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分1B ; Category1B%' THEN 2021002
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分1C ; Category1C%' THEN 2021003
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分2 ; Category2%' THEN 2021004
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分2A ; Category2A%' THEN 2021005
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分2B ; Category2B%' THEN 2021006
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分2C ; Category2C%' THEN 2021007
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分3 ; Category3%' THEN 2021008
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分3A ; Category3A%' THEN 2021009
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分3B ; Category3B%' THEN 2021010
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分3C ; Category3C%' THEN 2021011
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分4 ; Category4%' THEN 2021012
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分4A ; Category4A%' THEN 2021013
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分4B ; Category4B%' THEN 2021014
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分4C ; Category4C%' THEN 2021015
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分5 ; Category5%' THEN 2021016
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分5A ; Category5A%' THEN 2021017
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分5B ; Category5B%' THEN 2021018
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分5C ; Category5C%' THEN 2021019
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.acute_toxicity_inhalation_dusts LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.acute_toxicity_inhalation_dusts, '|')) AS acute_toxicity_inhalation_dusts
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    #  急性毒性（吸入：ミスト） / Acute toxicity （Inhalation: Mists）
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.acute_toxicity_inhalation_mists,
    1022000,
    CASE
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分1 ; Category1%' THEN 2022000
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分1A ; Category1A%' THEN 2022001
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分1B ; Category1B%' THEN 2022002
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分1C ; Category1C%' THEN 2022003
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分2 ; Category2%' THEN 2022004
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分2A ; Category2A%' THEN 2022005
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分2B ; Category2B%' THEN 2022006
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分2C ; Category2C%' THEN 2022007
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分3 ; Category3%' THEN 2022008
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分3A ; Category3A%' THEN 2022009
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分3B ; Category3B%' THEN 2022010
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分3C ; Category3C%' THEN 2022011
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分4 ; Category4%' THEN 2022012
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分4A ; Category4A%' THEN 2022013
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分4B ; Category4B%' THEN 2022014
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分4C ; Category4C%' THEN 2022015
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分5 ; Category5%' THEN 2022016
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分5A ; Category5A%' THEN 2022017
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分5B ; Category5B%' THEN 2022018
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分5C ; Category5C%' THEN 2022019
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.acute_toxicity_inhalation_mists LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.acute_toxicity_inhalation_mists, '|')) AS acute_toxicity_inhalation_mists
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    #  皮膚腐食性・刺激性 / Skin corrosion/irritation
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.skin_corrosion_irritation,
    1023000,
    CASE
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分1 ; Category1%' THEN 2023000
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分1A ; Category1A%' THEN 2023001
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分1B ; Category1B%' THEN 2023002
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分1C ; Category1C%' THEN 2023003
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分2 ; Category2%' THEN 2023004
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分2A ; Category2A%' THEN 2023005
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分2B ; Category2B%' THEN 2023006
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分2C ; Category2C%' THEN 2023007
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分3 ; Category3%' THEN 2023008
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分3A ; Category3A%' THEN 2023009
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分3B ; Category3B%' THEN 2023010
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分3C ; Category3C%' THEN 2023011
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分4 ; Category4%' THEN 2023012
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分4A ; Category4A%' THEN 2023013
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分4B ; Category4B%' THEN 2023014
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分4C ; Category4C%' THEN 2023015
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分5 ; Category5%' THEN 2023016
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分5A ; Category5A%' THEN 2023017
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分5B ; Category5B%' THEN 2023018
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分5C ; Category5C%' THEN 2023019
        WHEN ss2g.skin_corrosion_irritation LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.skin_corrosion_irritation LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.skin_corrosion_irritation, '|')) AS skin_corrosion_irritation
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    #  眼に対する重篤な損傷・眼刺激性 / Serious eye damage/eye irritation
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.serious_eye_damage_irritation,
    1024000,
    CASE
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分1 ; Category1%' THEN 2024000
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分1A ; Category1A%' THEN 2024001
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分1B ; Category1B%' THEN 2024002
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分1C ; Category1C%' THEN 2024003
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分2 ; Category2%' THEN 2024004
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分2A ; Category2A%' THEN 2024005
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分2B ; Category2B%' THEN 2024006
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分2C ; Category2C%' THEN 2024007
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分3 ; Category3%' THEN 2024008
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分3A ; Category3A%' THEN 2024009
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分3B ; Category3B%' THEN 2024010
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分3C ; Category3C%' THEN 2024011
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分4 ; Category4%' THEN 2024012
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分4A ; Category4A%' THEN 2024013
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分4B ; Category4B%' THEN 2024014
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分4C ; Category4C%' THEN 2024015
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分5 ; Category5%' THEN 2024016
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分5A ; Category5A%' THEN 2024017
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分5B ; Category5B%' THEN 2024018
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分5C ; Category5C%' THEN 2024019
        WHEN ss2g.serious_eye_damage_irritation LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.serious_eye_damage_irritation LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.serious_eye_damage_irritation, '|')) AS serious_eye_damage_irritation
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    #  呼吸器感作性 / Respiratory sensitization
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.respiratory_sensitization,
    1025000,
    CASE
        WHEN ss2g.respiratory_sensitization LIKE '%区分1 ; Category1%' THEN 2025000
        WHEN ss2g.respiratory_sensitization LIKE '%区分1A ; Category1A%' THEN 2025001
        WHEN ss2g.respiratory_sensitization LIKE '%区分1B ; Category1B%' THEN 2025002
        WHEN ss2g.respiratory_sensitization LIKE '%区分1C ; Category1C%' THEN 2025003
        WHEN ss2g.respiratory_sensitization LIKE '%区分2 ; Category2%' THEN 2025004
        WHEN ss2g.respiratory_sensitization LIKE '%区分2A ; Category2A%' THEN 2025005
        WHEN ss2g.respiratory_sensitization LIKE '%区分2B ; Category2B%' THEN 2025006
        WHEN ss2g.respiratory_sensitization LIKE '%区分2C ; Category2C%' THEN 2025007
        WHEN ss2g.respiratory_sensitization LIKE '%区分3 ; Category3%' THEN 2025008
        WHEN ss2g.respiratory_sensitization LIKE '%区分3A ; Category3A%' THEN 2025009
        WHEN ss2g.respiratory_sensitization LIKE '%区分3B ; Category3B%' THEN 2025010
        WHEN ss2g.respiratory_sensitization LIKE '%区分3C ; Category3C%' THEN 2025011
        WHEN ss2g.respiratory_sensitization LIKE '%区分4 ; Category4%' THEN 2025012
        WHEN ss2g.respiratory_sensitization LIKE '%区分4A ; Category4A%' THEN 2025013
        WHEN ss2g.respiratory_sensitization LIKE '%区分4B ; Category4B%' THEN 2025014
        WHEN ss2g.respiratory_sensitization LIKE '%区分4C ; Category4C%' THEN 2025015
        WHEN ss2g.respiratory_sensitization LIKE '%区分5 ; Category5%' THEN 2025016
        WHEN ss2g.respiratory_sensitization LIKE '%区分5A ; Category5A%' THEN 2025017
        WHEN ss2g.respiratory_sensitization LIKE '%区分5B ; Category5B%' THEN 2025018
        WHEN ss2g.respiratory_sensitization LIKE '%区分5C ; Category5C%' THEN 2025019
        WHEN ss2g.respiratory_sensitization LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.respiratory_sensitization LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.respiratory_sensitization, '|')) AS respiratory_sensitization
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    #  皮膚感作性 / Skin sensitization
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.skin_sensitization,
    1026000,
    CASE
        WHEN ss2g.skin_sensitization LIKE '%区分1 ; Category1%' THEN 2026000
        WHEN ss2g.skin_sensitization LIKE '%区分1A ; Category1A%' THEN 2026001
        WHEN ss2g.skin_sensitization LIKE '%区分1B ; Category1B%' THEN 2026002
        WHEN ss2g.skin_sensitization LIKE '%区分1C ; Category1C%' THEN 2026003
        WHEN ss2g.skin_sensitization LIKE '%区分2 ; Category2%' THEN 2026004
        WHEN ss2g.skin_sensitization LIKE '%区分2A ; Category2A%' THEN 2026005
        WHEN ss2g.skin_sensitization LIKE '%区分2B ; Category2B%' THEN 2026006
        WHEN ss2g.skin_sensitization LIKE '%区分2C ; Category2C%' THEN 2026007
        WHEN ss2g.skin_sensitization LIKE '%区分3 ; Category3%' THEN 2026008
        WHEN ss2g.skin_sensitization LIKE '%区分3A ; Category3A%' THEN 2026009
        WHEN ss2g.skin_sensitization LIKE '%区分3B ; Category3B%' THEN 2026010
        WHEN ss2g.skin_sensitization LIKE '%区分3C ; Category3C%' THEN 2026011
        WHEN ss2g.skin_sensitization LIKE '%区分4 ; Category4%' THEN 2026012
        WHEN ss2g.skin_sensitization LIKE '%区分4A ; Category4A%' THEN 2026013
        WHEN ss2g.skin_sensitization LIKE '%区分4B ; Category4B%' THEN 2026014
        WHEN ss2g.skin_sensitization LIKE '%区分4C ; Category4C%' THEN 2026015
        WHEN ss2g.skin_sensitization LIKE '%区分5 ; Category5%' THEN 2026016
        WHEN ss2g.skin_sensitization LIKE '%区分5A ; Category5A%' THEN 2026017
        WHEN ss2g.skin_sensitization LIKE '%区分5B ; Category5B%' THEN 2026018
        WHEN ss2g.skin_sensitization LIKE '%区分5C ; Category5C%' THEN 2026019
        WHEN ss2g.skin_sensitization LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.skin_sensitization LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.skin_sensitization, '|')) AS skin_sensitization
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    #  生殖細胞変異原性 / Germ cell mutagenicity
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.germ_cell_mutagenicity,
    1027000,
    CASE
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分1 ; Category1%' THEN 2027000
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分1A ; Category1A%' THEN 2027001
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分1B ; Category1B%' THEN 2027002
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分1C ; Category1C%' THEN 2027003
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分2 ; Category2%' THEN 2027004
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分2A ; Category2A%' THEN 2027005
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分2B ; Category2B%' THEN 2027006
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分2C ; Category2C%' THEN 2027007
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分3 ; Category3%' THEN 2027008
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分3A ; Category3A%' THEN 2027009
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分3B ; Category3B%' THEN 2027010
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分3C ; Category3C%' THEN 2027011
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分4 ; Category4%' THEN 2027012
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分4A ; Category4A%' THEN 2027013
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分4B ; Category4B%' THEN 2027014
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分4C ; Category4C%' THEN 2027015
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分5 ; Category5%' THEN 2027016
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分5A ; Category5A%' THEN 2027017
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分5B ; Category5B%' THEN 2027018
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分5C ; Category5C%' THEN 2027019
        WHEN ss2g.germ_cell_mutagenicity LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.germ_cell_mutagenicity LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.germ_cell_mutagenicity, '|')) AS germ_cell_mutagenicity
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)

    #  発がん性 / Carcinogenicity
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.carcinogenicity,
    1028000,
    CASE
        WHEN ss2g.carcinogenicity LIKE '%区分1 ; Category1%' THEN 2028000
        WHEN ss2g.carcinogenicity LIKE '%区分1A ; Category1A%' THEN 2028001
        WHEN ss2g.carcinogenicity LIKE '%区分1B ; Category1B%' THEN 2028002
        WHEN ss2g.carcinogenicity LIKE '%区分1C ; Category1C%' THEN 2028003
        WHEN ss2g.carcinogenicity LIKE '%区分2 ; Category2%' THEN 2028004
        WHEN ss2g.carcinogenicity LIKE '%区分2A ; Category2A%' THEN 2028005
        WHEN ss2g.carcinogenicity LIKE '%区分2B ; Category2B%' THEN 2028006
        WHEN ss2g.carcinogenicity LIKE '%区分2C ; Category2C%' THEN 2028007
        WHEN ss2g.carcinogenicity LIKE '%区分3 ; Category3%' THEN 2028008
        WHEN ss2g.carcinogenicity LIKE '%区分3A ; Category3A%' THEN 2028009
        WHEN ss2g.carcinogenicity LIKE '%区分3B ; Category3B%' THEN 2028010
        WHEN ss2g.carcinogenicity LIKE '%区分3C ; Category3C%' THEN 2028011
        WHEN ss2g.carcinogenicity LIKE '%区分4 ; Category4%' THEN 2028012
        WHEN ss2g.carcinogenicity LIKE '%区分4A ; Category4A%' THEN 2028013
        WHEN ss2g.carcinogenicity LIKE '%区分4B ; Category4B%' THEN 2028014
        WHEN ss2g.carcinogenicity LIKE '%区分4C ; Category4C%' THEN 2028015
        WHEN ss2g.carcinogenicity LIKE '%区分5 ; Category5%' THEN 2028016
        WHEN ss2g.carcinogenicity LIKE '%区分5A ; Category5A%' THEN 2028017
        WHEN ss2g.carcinogenicity LIKE '%区分5B ; Category5B%' THEN 2028018
        WHEN ss2g.carcinogenicity LIKE '%区分5C ; Category5C%' THEN 2028019
        WHEN ss2g.carcinogenicity LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.carcinogenicity LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.carcinogenicity, '|')) AS carcinogenicity
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    #  生殖毒性 / Reproductive toxicity
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    NULL,
    ss2g.id,
    NULL,
    NULL,
    ss2g.text,
    1029000,
    CASE
        WHEN ss2g.text LIKE '%区分1 ; Category1%' THEN 2029000
        WHEN ss2g.text LIKE '%区分1A ; Category1A%' THEN 2029001
        WHEN ss2g.text LIKE '%区分1B ; Category1B%' THEN 2029002
        WHEN ss2g.text LIKE '%区分1C ; Category1C%' THEN 2029003
        WHEN ss2g.text LIKE '%区分2 ; Category2%' THEN 2029004
        WHEN ss2g.text LIKE '%区分2A ; Category2A%' THEN 2029005
        WHEN ss2g.text LIKE '%区分2B ; Category2B%' THEN 2029006
        WHEN ss2g.text LIKE '%区分2C ; Category2C%' THEN 2029007
        WHEN ss2g.text LIKE '%区分3 ; Category3%' THEN 2029008
        WHEN ss2g.text LIKE '%区分3A ; Category3A%' THEN 2029009
        WHEN ss2g.text LIKE '%区分3B ; Category3B%' THEN 2029010
        WHEN ss2g.text LIKE '%区分3C ; Category3C%' THEN 2029011
        WHEN ss2g.text LIKE '%区分4 ; Category4%' THEN 2029012
        WHEN ss2g.text LIKE '%区分4A ; Category4A%' THEN 2029013
        WHEN ss2g.text LIKE '%区分4B ; Category4B%' THEN 2029014
        WHEN ss2g.text LIKE '%区分4C ; Category4C%' THEN 2029015
        WHEN ss2g.text LIKE '%区分5 ; Category5%' THEN 2029016
        WHEN ss2g.text LIKE '%区分5A ; Category5A%' THEN 2029017
        WHEN ss2g.text LIKE '%区分5B ; Category5B%' THEN 2029018
        WHEN ss2g.text LIKE '%区分5C ; Category5C%' THEN 2029019
        WHEN ss2g.text LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.text LIKE '-(%' THEN 0
    ELSE 0 END
FROM sds_section2_ghs_reproductive_toxicity AS ss2g
               """)
    # 特定標的臓器・全身毒性（単回ばく露） / Specific target organ toxicity - Single exposure
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    NULL,
    NULL,
    ss2g.id,
    NULL,
    ss2g.text,
    1030000,
    CASE
        WHEN ss2g.text LIKE '%区分1 ; Category1%' THEN 2030000
        WHEN ss2g.text LIKE '%区分1A ; Category1A%' THEN 2030001
        WHEN ss2g.text LIKE '%区分1B ; Category1B%' THEN 2030002
        WHEN ss2g.text LIKE '%区分1C ; Category1C%' THEN 2030003
        WHEN ss2g.text LIKE '%区分2 ; Category2%' THEN 2030004
        WHEN ss2g.text LIKE '%区分2A ; Category2A%' THEN 2030005
        WHEN ss2g.text LIKE '%区分2B ; Category2B%' THEN 2030006
        WHEN ss2g.text LIKE '%区分2C ; Category2C%' THEN 2030007
        WHEN ss2g.text LIKE '%区分3 ; Category3%' THEN 2030008
        WHEN ss2g.text LIKE '%区分3A ; Category3A%' THEN 2030009
        WHEN ss2g.text LIKE '%区分3B ; Category3B%' THEN 2030010
        WHEN ss2g.text LIKE '%区分3C ; Category3C%' THEN 2030011
        WHEN ss2g.text LIKE '%区分4 ; Category4%' THEN 2030012
        WHEN ss2g.text LIKE '%区分4A ; Category4A%' THEN 2030013
        WHEN ss2g.text LIKE '%区分4B ; Category4B%' THEN 2030014
        WHEN ss2g.text LIKE '%区分4C ; Category4C%' THEN 2030015
        WHEN ss2g.text LIKE '%区分5 ; Category5%' THEN 2030016
        WHEN ss2g.text LIKE '%区分5A ; Category5A%' THEN 2030017
        WHEN ss2g.text LIKE '%区分5B ; Category5B%' THEN 2030018
        WHEN ss2g.text LIKE '%区分5C ; Category5C%' THEN 2030019
        WHEN ss2g.text LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.text LIKE '-(%' THEN 0
    ELSE 0 END
FROM sds_section2_ghs_toxicity_single_exposure AS ss2g
               """)
    # 特定標的臓器・全身毒性（反復ばく露） / Specific target organ toxicity - Repeated exposure
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    NULL,
    NULL,
    NULL,
    ss2g.id,
    ss2g.text, 
    1031000,
    CASE
        WHEN ss2g.text LIKE '%区分1 ; Category1%' THEN 2031000
        WHEN ss2g.text LIKE '%区分1A ; Category1A%' THEN 2031001
        WHEN ss2g.text LIKE '%区分1B ; Category1B%' THEN 2031002
        WHEN ss2g.text LIKE '%区分1C ; Category1C%' THEN 2031003
        WHEN ss2g.text LIKE '%区分2 ; Category2%' THEN 2031004
        WHEN ss2g.text LIKE '%区分2A ; Category2A%' THEN 2031005
        WHEN ss2g.text LIKE '%区分2B ; Category2B%' THEN 2031006
        WHEN ss2g.text LIKE '%区分2C ; Category2C%' THEN 2031007
        WHEN ss2g.text LIKE '%区分3 ; Category3%' THEN 2031008
        WHEN ss2g.text LIKE '%区分3A ; Category3A%' THEN 2031009
        WHEN ss2g.text LIKE '%区分3B ; Category3B%' THEN 2031010
        WHEN ss2g.text LIKE '%区分3C ; Category3C%' THEN 2031011
        WHEN ss2g.text LIKE '%区分4 ; Category4%' THEN 2031012
        WHEN ss2g.text LIKE '%区分4A ; Category4A%' THEN 2031013
        WHEN ss2g.text LIKE '%区分4B ; Category4B%' THEN 2031014
        WHEN ss2g.text LIKE '%区分4C ; Category4C%' THEN 2031015
        WHEN ss2g.text LIKE '%区分5 ; Category5%' THEN 2031016
        WHEN ss2g.text LIKE '%区分5A ; Category5A%' THEN 2031017
        WHEN ss2g.text LIKE '%区分5B ; Category5B%' THEN 2031018
        WHEN ss2g.text LIKE '%区分5C ; Category5C%' THEN 2031019
        WHEN ss2g.text LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.text LIKE '-(%' THEN 0
    ELSE 0 END
FROM sds_section2_ghs_toxicity_repeated_exposure AS ss2g
               """)
    # 吸引性呼吸器有害性・誤えん有害性 / Aspiration hazard
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.aspiration_hazard,
    1032000,
    CASE
        WHEN ss2g.aspiration_hazard LIKE '%区分1 ; Category1%' THEN 2032000
        WHEN ss2g.aspiration_hazard LIKE '%区分1A ; Category1A%' THEN 2032001
        WHEN ss2g.aspiration_hazard LIKE '%区分1B ; Category1B%' THEN 2032002
        WHEN ss2g.aspiration_hazard LIKE '%区分1C ; Category1C%' THEN 2032003
        WHEN ss2g.aspiration_hazard LIKE '%区分2 ; Category2%' THEN 2032004
        WHEN ss2g.aspiration_hazard LIKE '%区分2A ; Category2A%' THEN 2032005
        WHEN ss2g.aspiration_hazard LIKE '%区分2B ; Category2B%' THEN 2032006
        WHEN ss2g.aspiration_hazard LIKE '%区分2C ; Category2C%' THEN 2032007
        WHEN ss2g.aspiration_hazard LIKE '%区分3 ; Category3%' THEN 2032008
        WHEN ss2g.aspiration_hazard LIKE '%区分3A ; Category3A%' THEN 2032009
        WHEN ss2g.aspiration_hazard LIKE '%区分3B ; Category3B%' THEN 2032010
        WHEN ss2g.aspiration_hazard LIKE '%区分3C ; Category3C%' THEN 2032011
        WHEN ss2g.aspiration_hazard LIKE '%区分4 ; Category4%' THEN 2032012
        WHEN ss2g.aspiration_hazard LIKE '%区分4A ; Category4A%' THEN 2032013
        WHEN ss2g.aspiration_hazard LIKE '%区分4B ; Category4B%' THEN 2032014
        WHEN ss2g.aspiration_hazard LIKE '%区分4C ; Category4C%' THEN 2032015
        WHEN ss2g.aspiration_hazard LIKE '%区分5 ; Category5%' THEN 2032016
        WHEN ss2g.aspiration_hazard LIKE '%区分5A ; Category5A%' THEN 2032017
        WHEN ss2g.aspiration_hazard LIKE '%区分5B ; Category5B%' THEN 2032018
        WHEN ss2g.aspiration_hazard LIKE '%区分5C ; Category5C%' THEN 2032019
        WHEN ss2g.aspiration_hazard LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.aspiration_hazard LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.aspiration_hazard, '|')) AS aspiration_hazard
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    # 水生環境急性有害性（短期急性） / Hazardous to the aquatic environment (Acute)・aquatic toxicity (Acute)
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.hazardous_to_the_aquatic_environment_acute,
    1033000,
    CASE
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分1 ; Category1%' THEN 2033000
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分1A ; Category1A%' THEN 2033001
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分1B ; Category1B%' THEN 2033002
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分1C ; Category1C%' THEN 2033003
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分2 ; Category2%' THEN 2033004
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分2A ; Category2A%' THEN 2033005
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分2B ; Category2B%' THEN 2033006
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分2C ; Category2C%' THEN 2033007
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分3 ; Category3%' THEN 2033008
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分3A ; Category3A%' THEN 2033009
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分3B ; Category3B%' THEN 2033010
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分3C ; Category3C%' THEN 2033011
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分4 ; Category4%' THEN 2033012
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分4A ; Category4A%' THEN 2033013
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分4B ; Category4B%' THEN 2033014
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分4C ; Category4C%' THEN 2033015
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分5 ; Category5%' THEN 2033016
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分5A ; Category5A%' THEN 2033017
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分5B ; Category5B%' THEN 2033018
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分5C ; Category5C%' THEN 2033019
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.hazardous_to_the_aquatic_environment_acute LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.hazardous_to_the_aquatic_environment_acute, '|')) AS hazardous_to_the_aquatic_environment_acute
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    # 水生環境慢性有害性（長期慢性） / Hazardous to the aquatic environment (Long-term・Chronic)・aquatic toxicity (Long-term)
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.hazardous_to_the_aquatic_environment_long_term,
    1034000,
    CASE
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分1 ; Category1%' THEN 2034000
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分1A ; Category1A%' THEN 2034001
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分1B ; Category1B%' THEN 2034002
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分1C ; Category1C%' THEN 2034003
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分2 ; Category2%' THEN 2034004
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分2A ; Category2A%' THEN 2034005
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分2B ; Category2B%' THEN 2034006
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分2C ; Category2C%' THEN 2034007
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分3 ; Category3%' THEN 2034008
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分3A ; Category3A%' THEN 2034009
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分3B ; Category3B%' THEN 2034010
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分3C ; Category3C%' THEN 2034011
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分4 ; Category4%' THEN 2034012
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分4A ; Category4A%' THEN 2034013
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分4B ; Category4B%' THEN 2034014
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分4C ; Category4C%' THEN 2034015
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分5 ; Category5%' THEN 2034016
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分5A ; Category5A%' THEN 2034017
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分5B ; Category5B%' THEN 2034018
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分5C ; Category5C%' THEN 2034019
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.hazardous_to_the_aquatic_environment_long_term LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.hazardous_to_the_aquatic_environment_long_term, '|')) AS hazardous_to_the_aquatic_environment_long_term
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)
    # オゾン層への有害性 / Hazardous to the ozone layer
    op.execute("""
INSERT INTO sds_section2(
    sds_id,
    sds_product_id,
    sds_section2_ghs_id,
    sds_section2_ghs_reproductive_toxicity_id,
    sds_section2_ghs_single_exposure_id,
    sds_section2_ghs_repeated_exposure_id,
    sds_section2_ghs_text,
    item_id,
    category_id
)
SELECT
    ss2g.sds_id,
    ss2g.sds_product_id,
    ss2g.id,
    NULL,
    NULL,
    NULL,
    ss2g.hazardous_to_the_ozone_layer,
    1035000,
    CASE
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分1 ; Category1%' THEN 2035000
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分1A ; Category1A%' THEN 2035001
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分1B ; Category1B%' THEN 2035002
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分1C ; Category1C%' THEN 2035003
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分2 ; Category2%' THEN 2035004
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分2A ; Category2A%' THEN 2035005
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分2B ; Category2B%' THEN 2035006
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分2C ; Category2C%' THEN 2035007
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分3 ; Category3%' THEN 2035008
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分3A ; Category3A%' THEN 2035009
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分3B ; Category3B%' THEN 2035010
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分3C ; Category3C%' THEN 2035011
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分4 ; Category4%' THEN 2035012
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分4A ; Category4A%' THEN 2035013
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分4B ; Category4B%' THEN 2035014
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分4C ; Category4C%' THEN 2035015
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分5 ; Category5%' THEN 2035016
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分5A ; Category5A%' THEN 2035017
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分5B ; Category5B%' THEN 2035018
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分5C ; Category5C%' THEN 2035019
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '%区分外 ; Not classified%' THEN 9999999
        WHEN ss2g.hazardous_to_the_ozone_layer LIKE '-(%' THEN 0
    ELSE 0 END
FROM (
SELECT ss2g.id, ss2g.sds_id, ss2g.sds_product_id, unnest(string_to_array(ss2g.hazardous_to_the_ozone_layer, '|')) AS hazardous_to_the_ozone_layer
FROM sds_section2_ghs AS ss2g) AS ss2g;
               """)


def downgrade():
    op.drop_table("sds_section2")
