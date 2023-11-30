"""create_m_regulation_table

Revision ID: e9a5ef11dc9b
Revises: 5e1a348f12ff
Create Date: 2023-11-17 18:11:01.398089

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql.functions import current_timestamp


# revision identifiers, used by Alembic.
revision = 'e9a5ef11dc9b'
down_revision = '5e1a348f12ff'
branch_labels = None
depends_on = None


def upgrade():
    m_regulation = op.create_table(
        "m_regulation",
        sa.Column("id", sa.Integer(), nullable=False,
                  autoincrement=True, index=True),
        sa.Column("name", sa.String(), nullable=False, server_default=""),
        sa.Column(
            "created_at",
            sa.DateTime(),
            nullable=False,
            server_default=current_timestamp(),
        ),
        sa.Column(
            "updated_at",
            sa.DateTime(),
            nullable=False,
            server_default=current_timestamp(),
        ),
        sa.PrimaryKeyConstraint("id"),
    )
    if m_regulation is None:
        return
    op.bulk_insert(
        m_regulation,
        [
            {
                "id": 0,
                "name": "",
            },
            {
                "id": 200000000,
                "name": "第一種特定化学物質 ; Class I Specified Chemical Substances",
            },
            {
                "id": 200000001,
                "name": "第二種特定化学物質 ; Class II Specified Chemical Substances",
            },
            {
                "id": 200000002,
                "name": "監視化学物質 ; Monitoring Chemical Substances",
            },
            {
                "id": 200000003,
                "name": "優先評価化学物質 ; Priority Assessment Chemical Substances",
            },
            {
                "id": 200000004,
                "name": "（取消）優先評価化学物質 ; Canceled Priority Assessment Chemical Substances",
            },
            {
                "id": 200000005,
                "name": "新規公示化学物質 ; Newly Announced Chemical Substances",
            },
            {
                "id": 200000006,
                "name": "新規公示化学物質（2011年4月1日以降届出） ; Newly Announced Chemical Substances (notified on and after April 1, 2011)",
            },
            {
                "id": 200000007,
                "name": "新規公示化学物質（2011年3月31日以前届出） ; Newly Announced Chemical Substances (notified by March 31, 2011)",
            },
            {
                "id": 200000008,
                "name": "既存化学物質 ; Existing Chemical Substances",
            },
            {
                "id": 200000009,
                "name": "旧第二種監視化学物質 ; Type II Monitoring Chemical Substances (before amendment)",
            },
            {
                "id": 200000010,
                "name": "旧第三種監視化学物質 ; Type III Monitoring Chemical Substances (before amendment)",
            },
            {
                "id": 200000011,
                "name": "製造輸入量の届出を要しない物質（届出不要物質） ; Chemical Substances exempted from notification of manufacturing or import amount",
            },
            {
                "id": 200010000,
                "name": "指定化学物質",
            },
            {
                "id": 200010001,
                "name": "第一種指定化学物質 ; Class I",
            },
            {
                "id": 200010002,
                "name": "第二種指定化学物質 ; Class II",
            },
            {
                "id": 200010003,
                "name": "特定第一種指定化学物質 ; Specified Class I",
            },
            {
                "id": 200010004,
                "name": "2023年3月31日まで　第一種指定化学物質 ; Class I (notified by March 31, 2023)",
            },
            {
                "id": 200010005,
                "name": "2023年3月31日まで　第二種指定化学物質 ; Class II (notified by March 31, 2023)",
            },
            {
                "id": 200010006,
                "name": "2023年3月31日まで　特定第一種指定化学物質 ; Specified Class I (notified by March 31, 2023)",
            },
            {
                "id": 200010007,
                "name": "2023年4月1日から　第一種指定化学物質 ; Class I (notified on and after April 1, 2023)",
            },
            {
                "id": 200010008,
                "name": "2023年4月1日から　第二種指定化学物質 ; Class II (notified on and after April 1, 2023)",
            },
            {
                "id": 200010009,
                "name": "2023年4月1日から　特定第一種指定化学物質 ; Specified Class I (notified on and after April 1, 2023)",
            },
            {
                "id": 200010010,
                "name": "2023年3月31日まで",
            },
            {
                "id": 200010011,
                "name": "2023年4月1日から",
            },
            {
                "id": 200020000,
                "name": "既存化学物質（名称公表化学物質、新規名称公表化学物質）;Existing Chemical Substances (including Newly Announced Chemical Substances)",
            },
            {
                "id": 200020001,
                "name": "新規名称公表化学物質 ; Newly Announced Chemical Substances",
            },
            {
                "id": 200020002,
                "name": "製造等が禁止される有害物等 ; Chemical Substances Prohibited to Manufacturing, etc",
            },
            {
                "id": 200020003,
                "name": "製造の許可を受けるべき有害物 ; Chemical Substances Requiring Permission for Manufacture, etc",
            },
            {
                "id": 200020004,
                "name": "表示又は通知対象物質（名称等を表示し、又は通知すべき危険物及び有害物）_第57条・施行令第18条 ; Chemical Substances Requiring Labeling and Delivery of Documents, etc.",
            },
            {
                "id": 200020005,
                "name": "第 28 条第３項 健康障害を防止するための指針（がん原性に係る指針対象物質） ; Guidelines for Carcinogenic Substances",
            },
            {
                "id": 200020006,
                "name": "危険物 ; Dangerous",
            },
            {
                "id": 200020007,
                "name": "特定化学物質障害予防規則（特定化学物質等・特化則） ; Specified Chemical Substances",
            },
            {
                "id": 200020008,
                "name": "有機溶剤中毒予防規則（有機溶剤等・有機則） ; Ordinance on Prevention of Organic Solvent Poisoning",
            },
            {
                "id": 200020009,
                "name": "強い変異原性が認められた化学物質（変異原性:57条の4） ; Strong Mutagenic Chemical Substances",
            },
            {
                "id": 200020010,
                "name": "変異原性が認められた化学物質（変異原性:57条の5） ; Mutagenic Chemical Substances",
            },
            {
                "id": 200020011,
                "name": "変異原性が認められた化学物質（変異原性:57条の5）既存化学物質 ; Mutagenic Chemical Substances",
            },
            {
                "id": 200020012,
                "name": "変異原性が認められた化学物質（変異原性:57条の5）新規届出化学物質 ; Mutagenic Chemical Substances",
            },
            {
                "id": 200020013,
                "name": "鉛等（鉛中毒予防規則） ; Ordinance on Prevention of Lead Poisoning",
            },
            {
                "id": 200020014,
                "name": "四アルキル鉛等（四アルキル鉛中毒予防規則） ; Ordinance on Prevention of Tetraalkyl Lead Poisoning, etc",
            },
            {
                "id": 200020015,
                "name": "作業環境評価基準で定める管理濃度 ; Administrative Control Levels of Working Environment Evaluation Standards",
            },
            {
                "id": 200020016,
                "name": "粉塵障害防止規則 ; Ordinance on Prevention of Hazards due to Dust",
            },
            {
                "id": 200020017,
                "name": "腐食性液体 ; Corrosive Liquids",
            },
            {
                "id": 200020018,
                "name": "健康診断対象物質 ; Substances Subject to Medical Examination",
            },
            {
                "id": 200020019,
                "name": "酸素欠乏症防止規則 ; Ordinance on Prevention of Anoxia",
            },
            {
                "id": 200020020,
                "name": "事務所衛生基準規則 ; Ordinance on Health Standards in the Office",
            },
            {
                "id": 200020021,
                "name": "リスクアセスメント対象物質 ; Substances requiring Risk Assessment",
            },
            {
                "id": 200020022,
                "name": "危険有害化学物質等(規則第24条の14)",
            },
            {
                "id": 200020023,
                "name": "特定危険有害化学物質等(規則第24条の15)",
            },
            {
                "id": 200020024,
                "name": "皮膚吸収性有害物質 ; Skin Absorbable Hazardous Substances",
            },
            {
                "id": 200020025,
                "name": "がん原性物質（作業記録等の30年保存対象物質） ; Carcinogenicity",
            },
            {
                "id": 200020026,
                "name": "名称公表化学物質 ; Existing Chemical Substances",
            },
            {
                "id": 200020027,
                "name": "がん原性に係る指針対象物質（健康障害を防止するための指針） ; Guidelines for Carcinogenic Substances",
            },
            {
                "id": 200020028,
                "name": "特定化学物質等（特化則） ; Specified Chemical Substances",
            },
            {
                "id": 200020029,
                "name": "第一類特定化学物質 ; Class I",
            },
            {
                "id": 200020030,
                "name": "第二類特定化学物質 ; Class II",
            },
            {
                "id": 200020031,
                "name": "第三類特定化学物質 ; Class III",
            },
            {
                "id": 200020032,
                "name": "危険有害化学物質等(規則第24条の14)",
            },
            {
                "id": 200020033,
                "name": "特定危険有害化学物質等(規則第24条の15)",
            },
            {
                "id": 300020000,
                "name": "発火性 ; Ignitable",
            },
            {
                "id": 300020001,
                "name": "酸化性 ; Oxidizing",
            },
            {
                "id": 300020002,
                "name": "可燃性ガス ; Flammable Gas",
            },
            {
                "id": 300020003,
                "name": "引火性 ; Dangerous Substances_Flammable",
            },
            {
                "id": 300020004,
                "name": "第一類特定化学物質 ; Class I",
            },
            {
                "id": 300020005,
                "name": "第二類特定化学物質 ; Class II",
            },
            {
                "id": 300020006,
                "name": "第三類特定化学物質 ; Class III",
            },
            {
                "id": 300020007,
                "name": "第一種有機溶剤 ; Class I",
            },
            {
                "id": 300020008,
                "name": "第二種有機溶剤 ; Class II",
            },
            {
                "id": 300020009,
                "name": "第三種有機溶剤 ; Class III",
            },
            {
                "id": 300020010,
                "name": "既存化学物質 ; Strong Mutagenic Chemical Substances_Existing Chemical Substances",
            },
            {
                "id": 300020011,
                "name": "新規届出化学物質 ; Newly Announced Chemical Substances",
            },
            {
                "id": 300020012,
                "name": "爆発性 ; Explosive",
            },
            {
                "id": 200030000,
                "name": "有機シアン化合物から除かれるもの ; Substances Excluded from Organic Cyanide Compounds",
            },
            {
                "id": 200030001,
                "name": "毒物（法令） ; Poisonous Substances",
            },
            {
                "id": 200030002,
                "name": "毒物（政令） ; Poisonous Substances",
            },
            {
                "id": 200030003,
                "name": "劇物（法令） ; Deleterious Substances",
            },
            {
                "id": 200030004,
                "name": "劇物（政令） ; Deleterious Substances",
            },
            {
                "id": 200030005,
                "name": "特定毒物（法令） ; Specified Poisonous Substances",
            },
            {
                "id": 200030006,
                "name": "特定毒物（政令） ; Specified Poisonous Substances",
            },
            {
                "id": 200030007,
                "name": "法律・毒物／政令・毒物 ; Poisonous Substances",
            },
            {
                "id": 200030008,
                "name": "法律・劇物／政令・劇物 ; Deleterious Substances",
            },
            {
                "id": 200030009,
                "name": "法律・特定毒物／政令・特定毒物 ; Specified Poisonous Substances",
            },
            {
                "id": 200030010,
                "name": "毒物 ; Poisonous Substances",
            },
            {
                "id": 200030011,
                "name": "劇物 ; Deleterious Substances",
            },
            {
                "id": 200030012,
                "name": "特定毒物 ; Specified Poisonous Substances",
            },
            {
                "id": 200040000,
                "name": "第1類 ; Category1",
            },
            {
                "id": 200040001,
                "name": "第2類 ; Category2",
            },
            {
                "id": 200040002,
                "name": "第3類 ; Category3",
            },
            {
                "id": 200040003,
                "name": "第4類 ; Category4",
            },
            {
                "id": 200040004,
                "name": "第5類 ; Category5",
            },
            {
                "id": 200040005,
                "name": "第6類 ; Category6",
            },
            {
                "id": 200040007,
                "name": "指定可燃物 ; Specified Combustibles",
            },
            {
                "id": 200040008,
                "name": "貯蔵等の届出を要する物質（法第9条の3） ; Article 9-3 Substances requiring notification of storage",
            },
            {
                "id": 200040009,
                "name": "火災予防条例 ; Fire Prevention Ordinance",
            },
            {
                "id": 200040010,
                "name": "危険等級 I ; Hazard Class 1",
            },
            {
                "id": 200040011,
                "name": "危険等級 II ; Hazard Class 2",
            },
            {
                "id": 200040012,
                "name": "危険等級 III ; Hazard Class 3",
            },
            {
                "id": 200040013,
                "name": "危険等級 - 非該当 ; Non Hazard Class",
            },
            {
                "id": 200040014,
                "name": "非危険物 ; Non-Hazardous Material",
            },
            {
                "id": 300040001,
                "name": "自己反応性物質 ; Self-Reactive Substances",
            },
            {
                "id": 300040002,
                "name": "酸化性固体 ; Oxidizing Solids",
            },
            {
                "id": 300040003,
                "name": "酸化性液体 ; Oxidizing Liquids",
            },
            {
                "id": 300040004,
                "name": "可燃性固体 ; Flammable Solids",
            },
            {
                "id": 300040005,
                "name": "引火性液体 ; Flammable Liquids",
            },
            {
                "id": 300040000,
                "name": "自然発火性及び禁水性物質 ; Pyrophoric And Water-Prohibiting Substances",
            },
            {
                "id": 400040000,
                "name": "第1種 ; Class1",
            },
            {
                "id": 400040001,
                "name": "第2種 ; Class2",
            },
            {
                "id": 400040002,
                "name": "第3種 ; Class3",
            },
            {
                "id": 400040003,
                "name": "特殊引火物 ; Special Inflammable Materials",
            },
            {
                "id": 400040004,
                "name": "アルコール類 ; Alcohols",
            },
            {
                "id": 400040005,
                "name": "第1石油類 ; Class I Petroleums",
            },
            {
                "id": 400040006,
                "name": "第2石油類 ; Class II Petroleums",
            },
            {
                "id": 400040007,
                "name": "第3石油類 ; Class III Petroleums",
            },
            {
                "id": 400040008,
                "name": "第4石油類 ; Class IV Petroleums",
            },
            {
                "id": 400040009,
                "name": "動植物油類 ; Oil Extracted From Plants And Animals",
            },
            {
                "id": 500040000,
                "name": "非水溶性 ; Water-Insoluble",
            },
            {
                "id": 500040001,
                "name": "水溶性 ; Water-Soluble",
            },
            {
                "id": 200050000,
                "name": "輸出貿易管理令別表第 1 の 16 の項 キャッチオール規制 ; Catch-All Controls (Export Trade Control Order Article 1 Appended table 1)",
            },
            {
                "id": 200050001,
                "name": "輸出貿易管理令別表第二 輸出の承認 ; Export Trade Control Appended Table 2 (Export Approval)",
            },
            {
                "id": 200060000,
                "name": "特定物質 ; Specified substance",
            },
            {
                "id": 200060001,
                "name": "特定物質代替物質 ; Alternatives",
            },
            {
                "id": 200070000,
                "name": "ばい煙（有害物質） ; Soot and Smoke (Hazardous Substances)",

            },
            {
                "id": 200070001,
                "name": "ばい煙 ; Soot and Smoke",
            },
            {
                "id": 200070002,
                "name": "揮発性有機化合物（VOC） ; Volatile Organic Compound (VOC)",

            },
            {
                "id": 200070003,
                "name": "VOCの除外物質 ; VOC Excluded Substances",
            },
            {
                "id": 200070004,
                "name": "特定粉じん ; Specified Particulates",
            },
            {
                "id": 200070005,
                "name": "水銀等 ; Mercury and Its Compounds",
            },
            {
                "id": 200070006,
                "name": "有害大気汚染物質（優先取組） ; Hazardous Air Pollutant (Priority Chemicals)",
            },
            {
                "id": 200070007,
                "name": "有害大気汚染物質（指定物質） ; Hazardous Air Pollutant (Designated Substance)",
            },
            {
                "id": 200070008,
                "name": "有害大気汚染物質 ; Hazardous Air Pollutant",
            },
            {
                "id": 200070009,
                "name": "自動車排出ガス ; Automobile Exhaust",
            },
            {
                "id": 200070010,
                "name": "特定物質 ; Specified Substance",
            },
            {
                "id": 200080000,
                "name": "有害物質 ; Harmful Substances",
            },
            {
                "id": 200080001,
                "name": "指定物質 ; Designated Substances",
            },
            {
                "id": 200080002,
                "name": "排出規制 ; Effluent Regulation",
            },
            {
                "id": 200080003,
                "name": "油分排出規制 ; Oil Effluent Regulation",
            },
            {
                "id": 200080004,
                "name": "個別輸送（個品運送） ; Individual Transportation",
            },
            {
                "id": 200080005,
                "name": "個品運送P ; Individual Transportation P",
            },
            {
                "id": 200090000,
                "name": "特定有害物質 ; Designated Hazardous Substances",
            },
            {
                "id": 200090001,
                "name": "第一種特定有害物質 ; Class 1 Designated Hazardous Substances",
            },
            {
                "id": 200090002,
                "name": "第二種特定有害物質 ; Class 2 Designated Hazardous Substances",
            },
            {
                "id": 200090003,
                "name": "第三種特定有害物質 ; Class 3 Designated Hazardous Substances",
            },
            {
                "id": 200100000,
                "name": "基ポリマー（プラスチック） ; Base polymers (Plastics)",
            },
            {
                "id": 200100001,
                "name": "基ポリマー（コーティング等） ;  Base polymers (Coatings)",
            },
            {
                "id": 200100002,
                "name": "基ポリマー（微量モノマー） ; Base polymers (Trace amount monomer)",
            },
            {
                "id": 200100003,
                "name": "基ポリマー ; Base polymers",
            },
            {
                "id": 200100004,
                "name": "添加剤 ; Additives",
            },
            {
                "id": 200100005,
                "name": "指定添加物 ; Additives",
            },
            {
                "id": 200100006,
                "name": "人の健康を損なう恐れのない添加物 ; Additives",
            },
            {
                "id": 200100007,
                "name": "食品包装として使用する場合",
            },
            {
                "id": 200110000,
                "name": "有害液体物質（Z類物質） ; Harmful Liquid Substances (Z)",
            },
            {
                "id": 200110001,
                "name": "火薬類 ; Explosives",
            },
            {
                "id": 200110002,
                "name": "高圧ガス ; High-pressure gases",
            },
            {
                "id": 200110003,
                "name": "引火性液体類 ; Inflammable liquids",
            },
            {
                "id": 200110004,
                "name": "可燃性物質類 ; Flammable substances",
            },
            {
                "id": 200110005,
                "name": "酸化性物質類 ; Oxidizing Substances",
            },
            {
                "id": 200110006,
                "name": "毒物類 ; Poisons",
            },
            {
                "id": 200110007,
                "name": "放射性物質等 ; Radioactive substances",
            },
            {
                "id": 200110008,
                "name": "腐食性物質 ; Corrosive substances",
            },
            {
                "id": 200110009,
                "name": "有害性物質 ; Toxic substances",
            },
            {
                "id": 200110010,
                "name": "危険物船舶運送及び貯蔵規則（危規則）; Regulations for the Carriage and Storage of Dangerous Goods in Ship",
            },
            {
                "id": 200130000,
                "name": "第３号　引火性液体 ; Class. 3 Inflammable liquids",
            },
            {
                "id": 200130001,
                "name": "第１号　火薬類 ; Class. 1 Explosives",
            },
            {
                "id": 200130002,
                "name": "第２号　高圧ガス（引火性ガス、毒性ガス、その他のガス） ; Class. 2 High pressure gases (flammable gases, toxic gases, other gases)",
            },
            {
                "id": 200130003,
                "name": "第３号　引火性液体 ; Class. 3 Inflammable liquids",
            },
            {
                "id": 200130004,
                "name": "第４号　可燃性物質類（可燃性物質、自然発火性物質、水反応可燃性物質） ; Class. 4 Combustible substances (combustible substances, spontaneous combustible substances, water-reactive combustible substances)",
            },
            {
                "id": 200130005,
                "name": "第５号　酸化性物質類（酸化性物質、有機過酸化物） ; Class. 5 Oxidizing substances (oxidizing substances, organic peroxides)",
            },
            {
                "id": 200130006,
                "name": "第６号　毒物類（毒物、病毒を移しやすい物質） ; Class. 6 PoisoClassus substances (poisoClassus substances, substances that can easily transfer disease or poison)",
            },
            {
                "id": 200130007,
                "name": "'第６号　毒物類（毒物、病毒を移しやすい物質） ; Class. 6 PoisoClassus substances (poisoClassus substances, substances that can easily transfer disease or poison)",
            },
            {
                "id": 200130008,
                "name": "第７号　放射性物質等 ; Class. 7 Radioactive substances, etc.",
            },
            {
                "id": 200130009,
                "name": "第８号　腐食性物質 ; Class. 8 Corrosive substances",
            },
            {
                "id": 200130010,
                "name": "第９号　その他の有害物件 ; Class. 9 Other harmful substances",
            },
            {
                "id": 200130011,
                "name": "第１０号　凶器 ; Class. 10 Weapons",
            },
            {
                "id": 300130000,
                "name": "施行規則第194条危険物告示別表第1",
            },
            {
                "id": 200140000,
                "name": "その他の危険物・腐食性物質 ; Other Harmful or Corrosive Substances",
            },
            {
                "id": 200150000,
                "name": "特別管理産業廃棄物 ; Specially Controlled Industrial Waste",
            },
            {
                "id": 200150001,
                "name": "産業廃棄物 ; Industrial waste",
            },
            {
                "id": 200170000,
                "name": "有害物質 ; Hazardous Substances",
            },
            {
                "id": 200170001,
                "name": "特定芳香族アミン ; Specific Aromatic Amine",
            },
            {
                "id": 200230000,
                "name": "有害物質 ; Harmful Substances",
            },
            {
                "id": 200240000,
                "name": "鉱油類排出規制 ; Mineral oil emission regulations",
            },
            {
                "id": 200250000,
                "name": "エポキシ樹脂の硬化剤による健康障害防止",
            },
        ]
    )
    pass


def downgrade():
    op.drop_table("m_regulation")
    pass
