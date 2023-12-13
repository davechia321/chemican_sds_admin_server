"""create_sds_section2_hazard_table

Revision ID: f06041292821
Revises: 94cf0b838f22
Create Date: 2023-12-05 13:38:35.158024

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision = 'f06041292821'
down_revision = '94cf0b838f22'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "sds_section2_hazard",
        sa.Column("id", sa.Integer(), autoincrement=True, nullable=False),
        sa.Column(
            "sds_id",
            sa.String(),
            sa.ForeignKey("sds.uuid"),
            nullable=False,
            index=True,
        ),
        sa.Column(
            "sds_section2_id",
            sa.Integer(),
            sa.ForeignKey("sds_section2.id"),
            nullable=False,
            index=True,
        ),
        sa.Column(
            "hazard_id",
            sa.Integer(),
            sa.ForeignKey("m_sds_section2_ghs_hazard.id"),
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
    # 生殖毒性 / Reproductive toxicity
    op.execute("""
INSERT INTO sds_section2_hazard(
    sds_id,
    sds_section2_id,
    hazard_id
)
SELECT
    ss2.sds_id,
    ss2.id,
    3029000
FROM sds_section2 AS ss2
WHERE ss2.item_id = 1029000
AND ss2.sds_section2_ghs_text LIKE '%授乳に対するまたは授乳を介した影響 ; Effects on or Through Lactation%';
               """)
    op.execute("""
INSERT INTO sds_section2_hazard(
    sds_id,
    sds_section2_id,
    hazard_id
)
SELECT
    ss2.sds_id,
    ss2.id,
    3029001
FROM sds_section2 AS ss2
WHERE ss2.item_id = 1029000
AND ss2.sds_section2_ghs_text LIKE '%授乳影響 ; Lactation Effects%';
               """)
    op.execute("""
INSERT INTO sds_section2_hazard(
    sds_id,
    sds_section2_id,
    hazard_id
)
SELECT
    ss2.sds_id,
    ss2.id,
    3029002
FROM sds_section2 AS ss2
WHERE ss2.item_id = 1029000
AND ss2.sds_section2_ghs_text LIKE '%奇形 ; Malformations%';
               """)
    op.execute("""
INSERT INTO sds_section2_hazard(
    sds_id,
    sds_section2_id,
    hazard_id
)
SELECT
    ss2.sds_id,
    ss2.id,
    3029003
FROM sds_section2 AS ss2
WHERE ss2.item_id = 1029000
AND ss2.sds_section2_ghs_text LIKE '%体重減少 ; Weight Loss%';
               """)
    op.execute("""
INSERT INTO sds_section2_hazard(
    sds_id,
    sds_section2_id,
    hazard_id
)
SELECT
    ss2.sds_id,
    ss2.id,
    3029004
FROM sds_section2 AS ss2
WHERE ss2.item_id = 1029000
AND ss2.sds_section2_ghs_text LIKE '%水頭症 ; Hydrocephalus%';
               """)
    op.execute("""
INSERT INTO sds_section2_hazard(
    sds_id,
    sds_section2_id,
    hazard_id
)
SELECT
    ss2.sds_id,
    ss2.id,
    3029005
FROM sds_section2 AS ss2
WHERE ss2.item_id = 1029000
AND ss2.sds_section2_ghs_text LIKE '%骨化遅延 ; Ossification Delay%';
               """)
    op.execute("""
INSERT INTO sds_section2_hazard(
    sds_id,
    sds_section2_id,
    hazard_id
)
SELECT
    ss2.sds_id,
    ss2.id,
    3029006
FROM sds_section2 AS ss2
WHERE ss2.item_id = 1029000
AND ss2.sds_section2_ghs_text LIKE '%発生への影響 ; Developmental Effects%';
               """)
    op.execute("""
INSERT INTO sds_section2_hazard(
    sds_id,
    sds_section2_id,
    hazard_id
)
SELECT
    ss2.sds_id,
    ss2.id,
    0
FROM sds_section2 AS ss2
WHERE ss2.item_id = 1029000
AND ss2.sds_section2_ghs_text LIKE '%(-)%';
               """)

    # 特定標的臓器・全身毒性（単回ばく露） / Specific target organ toxicity - Single exposure
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030000 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%気道刺激性%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030001 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%麻酔性%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030002 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%麻酔作用%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030003 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%麻酔効果%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030004 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%眠気又はめまいのおそれ%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030005 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%呼吸器系 ; Respiratory System%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030006 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%呼吸器 ; Respiratory Tract%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030007 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%気管支%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030008 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%気道%' AND ss2.sds_section2_ghs_text NOT LIKE '%気道刺激性%' AND ss2.sds_section2_ghs_text NOT LIKE '%上気道%' AND ss2.sds_section2_ghs_text NOT LIKE '%下気道%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030009 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%上気道%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030010 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%鼻腔%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030011 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%鼻粘膜%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030012 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%鼻咽頭%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030013 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%鼻組織%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030014 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%下気道%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030015 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%喉頭%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030016 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%気管%' AND ss2.sds_section2_ghs_text NOT LIKE '%気管支%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030017 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%肺 ; Lung%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030018 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%じん肺%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030019 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%脳%' AND ss2.sds_section2_ghs_text NOT LIKE '%脳神経系%' AND ss2.sds_section2_ghs_text NOT LIKE '%脳血管%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030020 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%脊髄%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030021 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%神経%' AND ss2.sds_section2_ghs_text NOT LIKE '%神経系%' AND ss2.sds_section2_ghs_text NOT LIKE '%中枢神経%' AND ss2.sds_section2_ghs_text NOT LIKE '%脳神経%' AND ss2.sds_section2_ghs_text NOT LIKE '%視神経%' AND ss2.sds_section2_ghs_text NOT LIKE '%末梢神経%' AND ss2.sds_section2_ghs_text NOT LIKE '%自律神経%' AND ss2.sds_section2_ghs_text NOT LIKE '%運動神経%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030022 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%神経系 ; Nervous System%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030023 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%中枢神経%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030024 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%脳神経%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030025 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%視神経%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030026 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%末梢神経系%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030027 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%自律神経系%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030028 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%運動神経系%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030029 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%感覚器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030030 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%視覚%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030031 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%眼%' AND ss2.sds_section2_ghs_text NOT LIKE '%眼網膜%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030032 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%眼網膜%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030033 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%聴覚%' AND ss2.sds_section2_ghs_text NOT LIKE '%聴覚器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030034 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%聴覚器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030035 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%血液系%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030036 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%血液凝固%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030037 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%造血%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030038 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%血液%' AND ss2.sds_section2_ghs_text NOT LIKE '%血液系%' AND ss2.sds_section2_ghs_text NOT LIKE '%血液凝固系%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030039 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%骨髄%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030040 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%リンパ系%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030041 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%リンパ節%' AND ss2.sds_section2_ghs_text NOT LIKE '%腸間膜リンパ節%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030042 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%腸間膜リンパ節%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030043 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%胸腺%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030044 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%脾臓%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030045 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%免疫系%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030046 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%循環器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030047 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%心臓%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030048 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%心血管%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030049 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%血管系 ; Vascular System%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030050 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%脳血管%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030051 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%臓器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030052 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%消化器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030053 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%消化管%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030054 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%口腔%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030055 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%食道%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030056 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%胃%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030057 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%腸管%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030058 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%小腸%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030059 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%十二指腸%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030060 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%大腸%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030061 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%唾液腺%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030062 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%顎下腺%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030063 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%膵臓%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030064 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%歯%' AND ss2.sds_section2_ghs_text NOT LIKE '%歯肉%' AND ss2.sds_section2_ghs_text NOT LIKE '%歯周組織%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030065 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%歯肉%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030066 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%歯周組織%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030067 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%肝臓%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030068 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%胆嚢%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030069 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%泌尿器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030070 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%腎臓%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030071 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%膀胱%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030072 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%生殖器系%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030073 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%副生殖器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030074 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%男性生殖器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030075 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%精巣%' AND ss2.sds_section2_ghs_text NOT LIKE '%精巣上体%' AND ss2.sds_section2_ghs_text NOT LIKE '%精巣付属器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030076 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%精巣上体%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030077 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%精巣付属器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030078 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%前立腺%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030079 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%女性生殖器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030080 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%卵巣%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030081 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%子宮%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030082 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%内分泌%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030083 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%下垂体%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030084 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%甲状腺%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030085 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%上皮小体%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030086 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%副腎%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030087 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%皮膚%' AND ss2.sds_section2_ghs_text NOT LIKE '%皮膚付属器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030088 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%皮膚付属器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030089 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%体毛%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030090 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%筋肉%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030091 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%下腿筋%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030092 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%骨格筋%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030093 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%骨格系%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030094 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%骨化遅延%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030095 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%骨%' AND ss2.sds_section2_ghs_text NOT LIKE '%骨髄%' AND ss2.sds_section2_ghs_text NOT LIKE '%骨格筋%' AND ss2.sds_section2_ghs_text NOT LIKE '%骨格系%' AND ss2.sds_section2_ghs_text NOT LIKE '%骨化遅延%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030096 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%関節%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030097 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%全身毒性%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030098 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%全身%' AND ss2.sds_section2_ghs_text NOT LIKE '%全身毒性%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030099 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%吸入%' AND ss2.sds_section2_ghs_text NOT LIKE '%全身（吸入）%' AND ss2.sds_section2_ghs_text NOT LIKE '%呼吸器（吸入）%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030100 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%全身（吸入）%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030101 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%呼吸器（吸入）%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3030102 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%肺（吸入）%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 0 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1030000 AND ss2.sds_section2_ghs_text LIKE '%(-)%';")  # noqa E501

    # 特定標的臓器・全身毒性（反復ばく露） / Specific target organ toxicity - Repeated exposure
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031000 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%気道刺激性%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031001 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%麻酔性%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031002 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%麻酔作用%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031003 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%麻酔効果%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031004 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%眠気又はめまいのおそれ%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031005 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%呼吸器系 ; Respiratory System%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031006 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%呼吸器 ; Respiratory Tract%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031007 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%気管支%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031008 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%気道%' AND ss2.sds_section2_ghs_text NOT LIKE '%気道刺激性%' AND ss2.sds_section2_ghs_text NOT LIKE '%上気道%' AND ss2.sds_section2_ghs_text NOT LIKE '%下気道%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031009 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%上気道%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031010 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%鼻腔%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031011 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%鼻粘膜%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031012 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%鼻咽頭%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031013 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%鼻組織%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031014 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%下気道%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031015 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%喉頭%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031016 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%気管%' AND ss2.sds_section2_ghs_text NOT LIKE '%気管支%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031017 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%肺 ; Lung%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031018 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%じん肺%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031019 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%脳%' AND ss2.sds_section2_ghs_text NOT LIKE '%脳神経系%' AND ss2.sds_section2_ghs_text NOT LIKE '%脳血管%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031020 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%脊髄%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031021 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%神経%' AND ss2.sds_section2_ghs_text NOT LIKE '%神経系%' AND ss2.sds_section2_ghs_text NOT LIKE '%中枢神経%' AND ss2.sds_section2_ghs_text NOT LIKE '%脳神経%' AND ss2.sds_section2_ghs_text NOT LIKE '%視神経%' AND ss2.sds_section2_ghs_text NOT LIKE '%末梢神経%' AND ss2.sds_section2_ghs_text NOT LIKE '%自律神経%' AND ss2.sds_section2_ghs_text NOT LIKE '%運動神経%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031022 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%神経系 ; Nervous System%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031023 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%中枢神経%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031024 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%脳神経%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031025 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%視神経%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031026 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%末梢神経系%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031027 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%自律神経系%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031028 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%運動神経系%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031029 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%感覚器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031030 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%視覚%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031031 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%眼%' AND ss2.sds_section2_ghs_text NOT LIKE '%眼網膜%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031032 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%眼網膜%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031033 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%聴覚%' AND ss2.sds_section2_ghs_text NOT LIKE '%聴覚器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031034 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%聴覚器 ; Auditory System%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031035 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%血液系%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031036 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%血液凝固%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031037 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%造血%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031038 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%血液%' AND ss2.sds_section2_ghs_text NOT LIKE '%血液系%' AND ss2.sds_section2_ghs_text NOT LIKE '%血液凝固系%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031039 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%骨髄%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031040 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%リンパ系%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031041 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%リンパ節%' AND ss2.sds_section2_ghs_text NOT LIKE '%腸間膜リンパ節%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031042 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%腸間膜リンパ節%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031043 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%胸腺%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031044 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%脾臓%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031045 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%免疫系%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031046 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%循環器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031047 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%心臓%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031048 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%心血管%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031049 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%血管系 ; Vascular System%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031050 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%脳血管%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031051 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%臓器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031052 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%消化器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031053 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%消化管%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031054 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%口腔%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031055 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%食道%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031056 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%胃%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031057 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%腸管%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031058 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%小腸%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031059 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%十二指腸%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031060 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%大腸%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031061 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%唾液腺%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031062 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%顎下腺%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031063 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%膵臓%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031064 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%歯%' AND ss2.sds_section2_ghs_text NOT LIKE '%歯肉%' AND ss2.sds_section2_ghs_text NOT LIKE '%歯周組織%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031065 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%歯肉%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031066 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%歯周組織%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031067 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%肝臓%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031068 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%胆嚢%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031069 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%泌尿器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031070 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%腎臓%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031071 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%膀胱%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031072 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%生殖器系%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031073 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%副生殖器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031074 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%男性生殖器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031075 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%精巣%' AND ss2.sds_section2_ghs_text NOT LIKE '%精巣上体%' AND ss2.sds_section2_ghs_text NOT LIKE '%精巣付属器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031076 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%精巣上体%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031077 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%精巣付属器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031078 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%前立腺%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031079 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%女性生殖器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031080 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%卵巣%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031081 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%子宮%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031082 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%内分泌%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031083 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%下垂体%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031084 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%甲状腺%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031085 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%上皮小体%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031086 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%副腎%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031087 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%皮膚%' AND ss2.sds_section2_ghs_text NOT LIKE '%皮膚付属器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031088 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%皮膚付属器%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031089 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%体毛%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031090 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%筋肉%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031091 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%下腿筋%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031092 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%骨格筋%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031093 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%骨格系%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031094 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%骨化遅延%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031095 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%骨%' AND ss2.sds_section2_ghs_text NOT LIKE '%骨髄%' AND ss2.sds_section2_ghs_text NOT LIKE '%骨格筋%' AND ss2.sds_section2_ghs_text NOT LIKE '%骨格系%' AND ss2.sds_section2_ghs_text NOT LIKE '%骨化遅延%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031096 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%関節%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031097 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%全身毒性%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031098 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%全身%' AND ss2.sds_section2_ghs_text NOT LIKE '%全身毒性%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031099 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%吸入%' AND ss2.sds_section2_ghs_text NOT LIKE '%全身（吸入）%' AND ss2.sds_section2_ghs_text NOT LIKE '%呼吸器（吸入）%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031100 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%全身（吸入）%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031101 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%呼吸器（吸入）%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 3031102 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%肺（吸入）%';")  # noqa E501
    op.execute("INSERT INTO sds_section2_hazard (sds_id, sds_section2_id, hazard_id) SELECT ss2.sds_id, ss2.id, 0 FROM sds_section2 AS ss2 WHERE ss2.item_id = 1031000 AND ss2.sds_section2_ghs_text LIKE '%(-)%';")  # noqa E501


def downgrade():
    op.drop_table("sds_section2_hazard")
