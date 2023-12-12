"""create_m_sds_section2_ghs_item_table

Revision ID: d2b9323918be
Revises: ee97580fd12a
Create Date: 2023-10-27 11:26:40.806441

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# revision identifiers, used by Alembic.
revision = 'd2b9323918be'
down_revision = 'ee97580fd12a'
branch_labels = None
depends_on = None


def upgrade():
    m_section2_ghs_item = op.create_table(
        "m_sds_section2_ghs_item",
        sa.Column("id", sa.Integer(), nullable=False,
                  autoincrement=True, index=True),
        sa.Column("name", sa.String(), nullable=False, server_default=""),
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
        sa.PrimaryKeyConstraint("id"),
    )
    if m_section2_ghs_item is None:
        return
    op.bulk_insert(
        m_section2_ghs_item,
        [
            {
                "id": 0,
                "name": "",
            },
            {
                "id": 1000000,
                "name": "火薬類・爆発物 / Explosives",
            },
            {
                "id": 1001000,
                "name": "可燃性・引火性ガス / Flammable gases （including chemically unstable gases）",
            },
            {
                "id": 1002000,
                "name": "可燃性・引火性エアゾール / Aerosols",
            },
            {
                "id": 1003000,
                "name": "支燃性・酸化性ガス / Oxidizing gases",
            },
            {
                "id": 1004000,
                "name": "高圧ガス / Gases under pressure",
            },
            {
                "id": 1005000,
                "name": "引火性液体 / Flammable liquids",
            },
            {
                "id": 1006000,
                "name": "可燃性固体 / Flammable solids",
            },
            {
                "id": 1007000,
                "name": "自己反応性化学品 / Self-reactive substances and mixtures",
            },
            {
                "id": 1008000,
                "name": "自然発火性液体 / Pyrophoric liquids",
            },
            {
                "id": 1009000,
                "name": "自然発火性固体 / Pyrophoric solids",
            },
            {
                "id": 1010000,
                "name": "自己発熱性化学品 / Self-heating substances and mixtures",
            },
            {
                "id": 1011000,
                "name": "水反応可燃性化学品 / Substances and mixtures which, in contact with water, emit flamm",
            },
            {
                "id": 1012000,
                "name": "酸化性液体 / Oxidizing liquids",
            },
            {
                "id": 1013000,
                "name": "酸化性固体 / Oxidizing solids",
            },
            {
                "id": 1014000,
                "name": "有機過酸化物 / Organic peroxides",
            },
            {
                "id": 1015000,
                "name": "金属腐食性物質 / Corrosive to metals",
            },
            {
                "id": 1016000,
                "name": "鈍性化爆発物 / Desensitized explosives",
            },
            {
                "id": 1017000,
                "name": "急性毒性（経口） / Acute toxicity （Oral）",
            },
            {
                "id": 1018000,
                "name": "急性毒性（経皮） / Acute toxicity （Dermal）",
            },
            {
                "id": 1019000,
                "name": "急性毒性（吸入：気体・ガス） / Acute toxicity （Inhalation: Gases）",
            },
            {
                "id": 1020000,
                "name": "急性毒性（吸入：蒸気） / Acute toxicity （Inhalation: Vapours）",
            },
            {
                "id": 1021000,
                "name": "急性毒性（吸入：粉じん） / Acute toxicity （Inhalation: Dusts）",
            },
            {
                "id": 1022000,
                "name": "急性毒性（吸入：ミスト） / Acute toxicity （Inhalation: Mists）",
            },
            {
                "id": 1023000,
                "name": "皮膚腐食性・刺激性 / Skin corrosion/irritation",
            },
            {
                "id": 1024000,
                "name": "眼に対する重篤な損傷・眼刺激性 / Serious eye damage/eye irritation",
            },
            {
                "id": 1025000,
                "name": "呼吸器感作性 / Respiratory sensitization",
            },
            {
                "id": 1026000,
                "name": "皮膚感作性 / Skin sensitization",
            },
            {
                "id": 1027000,
                "name": "生殖細胞変異原性 / Germ cell mutagenicity",
            },
            {
                "id": 1028000,
                "name": "発がん性 / Carcinogenicity",
            },
            {
                "id": 1029000,
                "name": "生殖毒性 / Reproductive toxicity",
            },
            {
                "id": 1030000,
                "name": "特定標的臓器・全身毒性（単回ばく露） / Specific target organ toxicity - Single exposure",
            },
            {
                "id": 1031000,
                "name": "特定標的臓器・全身毒性（反復ばく露） / Specific target organ toxicity - Repeated exposure",
            },
            {
                "id": 1032000,
                "name": "吸引性呼吸器有害性・誤えん有害性 / Aspiration hazard",
            },
            {
                "id": 1033000,
                "name": "水生環境急性有害性（短期急性） / Hazardous to the aquatic environment (Acute)・aquatic toxicity (Acute)",
            },
            {
                "id": 1034000,
                "name": "水生環境慢性有害性（長期慢性） / Hazardous to the aquatic environment (Long-term・Chronic)・aquatic toxicity (Long-term)",  # noqa
            },
            {
                "id": 1035000,
                "name": "オゾン層への有害性 / Hazardous to the ozone layer",
            },
        ]
    )


def downgrade():
    op.drop_table("m_sds_section2_ghs_item")
