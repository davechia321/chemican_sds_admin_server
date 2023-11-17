"""delete_law_id_regulation_id_column_sds_section15_table

Revision ID: f10537a50fe4
Revises: c7c4405e2b05
Create Date: 2023-11-19 14:27:11.331086

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'f10537a50fe4'
down_revision = 'c7c4405e2b05'
branch_labels = None
depends_on = None


def upgrade():
    op.drop_column("sds_section15", "law")
    op.drop_column("sds_section15", "regulation1")
    op.drop_column("sds_section15", "regulation2")
    op.drop_column("sds_section15", "regulation3")
    op.drop_column("sds_section15", "regulation4")
    op.drop_column("sds_section15", "regulation5")
    pass


def downgrade():
    op.add_column(
        "sds_section15",
        sa.Column(
            "law",
            sa.String(),
            index=True,
            server_default="",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section15",
        sa.Column(
            "regulation1",
            sa.String(),
            index=True,
            server_default="",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section15",
        sa.Column(
            "regulation2",
            sa.String(),
            index=True,
            server_default="",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section15",
        sa.Column(
            "regulation3",
            sa.String(),
            index=True,
            server_default="",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section15",
        sa.Column(
            "regulation4",
            sa.String(),
            index=True,
            server_default="",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section15",
        sa.Column(
            "regulation5",
            sa.String(),
            index=True,
            server_default="",
            nullable=False,
        ),
    )
    op.execute("""
    UPDATE sds_section15
        SET law = CASE
            WHEN law_id = 100000000 THEN '化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS'
            WHEN law_id = 100010000 THEN '化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR'
            WHEN law_id = 100020000 THEN '労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL'
            WHEN law_id = 100030000 THEN '毒物及び劇物取締法 ; 毒劇法 ; Poisonous and Deleterious Substances Control Act ; -'
            WHEN law_id = 100040000 THEN '消防法 ; - ; Fire Service Act ; -'
            WHEN law_id = 100050000 THEN '外国為替及び外国貿易法 ; 外為法 ; Foreign Exchange and Foreign Trade Act ; -'
            WHEN law_id = 100060000 THEN '特定物質等の規制等によるオゾン層の保護に関する法律 ; オゾン層保護法 ; Act on the Protection of the Ozone Layer through the Control and Other Measures on Specified Substances and Other Substances ; -'
            WHEN law_id = 100070000 THEN '大気汚染防止法 ; - ; Air Pollution Control Act ; -'
            WHEN law_id = 100080000 THEN '水質汚濁防止法 ; - ; Water Pollution Prevention Act ; -'
            WHEN law_id = 100090000 THEN '土壌汚染対策法 ; - ; Soil Contamination Countermeasures Act ; -'
            WHEN law_id = 100100000 THEN '食品衛生法 ; - ; Food Sanitation Act ; -'
            WHEN law_id = 100110000 THEN '海洋汚染等及び海上災害の防止に関する法律 ; 海洋汚染防止法 ; Act on Prevention of Marine Pollution and Maritime Disaster ; -'
            WHEN law_id = 100120000 THEN '船舶安全法 ; - ; Ship Safety Law ; -'
            WHEN law_id = 100130000 THEN '航空法 ; - ; Civil Aeronautics Act ; -'
            WHEN law_id = 100140000 THEN '港則法  ; - ; Port Regulations Act ; -'
            WHEN law_id = 100150000 THEN '廃棄物の処理及び清掃に関する法律 ; 廃棄物処理法 | 廃掃法 ; Waste Management and Public Cleansing Act ; -'
            WHEN law_id = 100160000 THEN '化学兵器の禁止及び特定物質の規制等に関する法律 ; 化学兵器禁止法 ; Act on Prohibition of Chemical Weapons and Control, etc. of Specific Chemicals ; -'
            WHEN law_id = 100170000 THEN '有害物質を含有する家庭用品の規制に関する法律 ; 家庭用品規制法 ; Act on the Control of Household Products Containing Harmful Substances ; -'
            WHEN law_id = 100180000 THEN '高圧ガス保安法 ; - ; High Pressure Gas Safety Act ; -'
            WHEN law_id = 100190000 THEN 'じん肺法 ; - ; The Pneumoconiosis Law ; -'
            WHEN law_id = 100200000 THEN 'アルコール事業法 ; - ; Ethanol Business Act ; -'
            WHEN law_id = 100210000 THEN '酒税法 ; - ; Liquor Tax Law ; -'
            WHEN law_id = 100220000 THEN '地球温暖化対策の推進に関わる法律 ; 地球温暖化対策推進法 ; Act on Promotion of Global Warming Countermeasures ; -'
            WHEN law_id = 100230000 THEN '水道法 ; - ; Water Supply Act ; -'
            WHEN law_id = 100240000 THEN '下水道法 ; - ; Sewerage Act ; -'
            WHEN law_id = 100250000 THEN '労働基準法 ; - ; Labor Standards Act ; -'
            WHEN law_id = 100260000 THEN '道路法 ; - ; Road Act ; -'
            WHEN law_id = 100270000 THEN '特定有害廃棄物輸出入規制法（バーゼル法） ; - ; Act on Control of Export, Import and Others of Specified Hazardous Wastes and Other Wastes ; -'
            WHEN law_id = 100280000 THEN '農薬取締法 ; - ; Order for Enforcement of the Agricultural Chemicals Regulation Act ; -'
            WHEN law_id = 100290000 THEN '悪臭防止法 ; - ; Offensive Odor Control Act ; -'
            WHEN law_id = 100300000 THEN '医薬品医療機器等法 ; 薬機法 ; Pharmaceutical and Medical Device Act ; PMD Act'
            WHEN law_id = 100310000 THEN '火薬類取締法 ; - ; Explosives Control Act ; -'
            WHEN law_id = 100320000 THEN '麻薬及び向精神薬取締法 ; - ; Narcotics and Psychotropics Control Act ; -'
            WHEN law_id = 100330000 THEN '覚せい剤取締法 ; - ; Stimulants Control Act ; -'
            WHEN law_id = 100340000 THEN '日本農林規格等に関する法律 ; JAS法 ; Japanese Agricultural Standard ; JAS'
            WHEN law_id = 100350000 THEN '計量法 ; - ; Measurement Act ; -'
            WHEN law_id = 100360000 THEN '作業環境測定法 ; - ; Working Environment Measurement Act ; -'
            WHEN law_id = 100370000 THEN '砕石法 ; - ; Crushed Stone Act ; -'
            WHEN law_id = 100380000 THEN '飼料の安全性の確保及び品質の改善に関する法律 ; 飼料安全法 ; Act on Safety Assurance and Quality Improvement of Feeds ; -'
            WHEN law_id = 100390000 THEN '肥料の品質の確保等に関する法律 ; - ; Fertilizer Control Act ; -'
            WHEN law_id = 100400000 THEN '船員法 ; - ; Mariners Law ; -'
            WHEN law_id = 100410000 THEN '医薬部外品原料規格 ; - ; Japanese Standards of Quasi-drug Ingredients ; JSQI'
            WHEN law_id = 100420000 THEN '化粧品原料基準 ; - ; The Japanese Standards of Cosmetic Ingredients ; JSCI'
            WHEN law_id = 100430000 THEN '薬事法 ; - ; The Pharmaceutical Affairs Law ; -'
            WHEN law_id = 100440000 THEN '建築基準法 ; - ; Building Standards Act ; -'
            WHEN law_id = 100450000 THEN '塩事業法 ; - ; - ; -'
            WHEN law_id = 100460000 THEN '道路運送車両法 ; - ; Road Trucking Vehicle Act ; -'
            WHEN law_id = 100470000 THEN '包装容器リサイクル法 ; - ; The Containers and Packaging Recycling Law ; -'
            WHEN law_id = 100480000 THEN '火薬取締法 ; - ; Explosives Control Law ; -'
            WHEN law_id = 100490000 THEN '国際海上危険物規定 ; - ; International Maritime Dangerous Goods Code ; IMDG'
            WHEN law_id = 100500000 THEN '国際民間航空機関 ; - ; International Civil Aviation Organization ; ICAO'
            WHEN law_id = 100510000 THEN '火災予防条例 ; - ; - ; -'
            WHEN law_id = 100520000 THEN 'マルポール条約 ; - ; International Convention for the Prevention of Pollution from Ships, 1973, as modified by the Protocol of 1978 relating thereto ; MARPOL'
            WHEN law_id = 100530000 THEN '特定製品に係るフロン類の回収及び破壊の実施の確保等に関する法律 ; フロン回収破壊法 ; Act Concerning the Recovery and Destruction of Fluorocarbons ; -'
            WHEN law_id = 100540000 THEN '国際化学兵器禁止条約 ; - ; Chemical Weapons Convention ; CWC'
            WHEN law_id = 100550000 THEN '農用地の土壌の汚染防止等に関する法律 ; 農用地汚染防止法 ; - ; -'
            WHEN law_id = 100560000 THEN '残留性有機汚染物質に関するストックホルム条約 ; POPs条約 ; Stockholm Convention on Persistent Organic Pollutants ; POPs'
            WHEN law_id = 100570000 THEN '輸出貿易管理令 ; - ; Export Trade Control Order ; -'
            WHEN law_id = 100580000 THEN '改正産業安全保健法 ; 改正OSHA ; - ; -'
            WHEN law_id = 100590000 THEN '液化石油ガスの保安の確保及び取引の適正化に関する法律 ; - ; Act Concerning the Securing of Safety and the Optimization of Transaction of Liquefied Petroleum Gas ; -'
            WHEN law_id = 100600000 THEN '関税定率法 ; - ; Customs Tariff Act ; -'
            WHEN law_id = 100610000 THEN '食品表示法 ; - ; - ; -'
            WHEN law_id = 100620000 THEN 'あへん法 ; - ; - ; -'
            WHEN law_id = 100630000 THEN '国際的な協力の下に規制薬物に係る不正行為を助長する行為等の防止を図るための麻薬及び向精神薬取締法等の特例等に関する法律 ; 麻薬特例法 ; - ; -'
            WHEN law_id = 100640000 THEN '大麻取締法 ; - ; - ; -'
            WHEN law_id = 100650000 THEN '家庭用品品質表示法 ; - ; - ; -'
            WHEN law_id = 100660000 THEN '特定家庭用機器再商品化法 ; 家電リサイクル法 ; - ; -'
            WHEN law_id = 100670000 THEN 'オゾン層を破壊する物質に関するモントリオール議定書 ; モントリオール議定書 ; Montreal Protocol on Substances that Deplete the Ozone Layer ; -'
            WHEN law_id = 100680000 THEN 'ロッテルダム条約 ; - ; Prior Informed Consent ; PIC'
            WHEN law_id = 100690000 THEN '粉塵障害防止規則 ; - ; Ordinance on Prevention of Hazards Due to Dust Ministry of Labour Ordinance ; -'
            WHEN law_id = 100700000 THEN '関税暫定措置法 ; - ; Act on Temporary Measures concerning Customs ; -'
        ELSE '' END,    
        regulation1 = CASE
            WHEN regulation1_id = 200000000 THEN '第一種特定化学物質 ; Class I Specified Chemical Substances'
            WHEN regulation1_id = 200000001 THEN '第二種特定化学物質 ; Class II Specified Chemical Substances'
            WHEN regulation1_id = 200000002 THEN '監視化学物質 ; Monitoring Chemical Substances'
            WHEN regulation1_id = 200000003 THEN '優先評価化学物質 ; Priority Assessment Chemical Substances'
            WHEN regulation1_id = 200000004 THEN '（取消）優先評価化学物質 ; Canceled Priority Assessment Chemical Substances'
            WHEN regulation1_id = 200000005 THEN '新規公示化学物質 ; Newly Announced Chemical Substances'
            WHEN regulation1_id = 200000006 THEN '新規公示化学物質（2011年4月1日以降届出） ; Newly Announced Chemical Substances (notified on and after April 1, 2011)'
            WHEN regulation1_id = 200000007 THEN '新規公示化学物質（2011年3月31日以前届出） ; Newly Announced Chemical Substances (notified by March 31, 2011)'
            WHEN regulation1_id = 200000008 THEN '既存化学物質 ; Existing Chemical Substances'
            WHEN regulation1_id = 200000009 THEN '旧第二種監視化学物質 ; Type II Monitoring Chemical Substances (before amendment)'
            WHEN regulation1_id = 200000010 THEN '旧第三種監視化学物質 ; Type III Monitoring Chemical Substances (before amendment)'
            WHEN regulation1_id = 200000011 THEN '製造輸入量の届出を要しない物質（届出不要物質） ; Chemical Substances exempted from notification of manufacturing or import amount'
            WHEN regulation1_id = 200010000 THEN '指定化学物質'
            WHEN regulation1_id = 200010001 THEN '第一種指定化学物質 ; Class I'
            WHEN regulation1_id = 200010002 THEN '第二種指定化学物質 ; Class II'
            WHEN regulation1_id = 200010003 THEN '特定第一種指定化学物質 ; Specified Class I'
            WHEN regulation1_id = 200010004 THEN '2023年3月31日まで　第一種指定化学物質 ; Class I (notified by March 31, 2023)'
            WHEN regulation1_id = 200010005 THEN '2023年3月31日まで　第二種指定化学物質 ; Class II (notified by March 31, 2023)'
            WHEN regulation1_id = 200010006 THEN '2023年3月31日まで　特定第一種指定化学物質 ; Specified Class I (notified by March 31, 2023)'
            WHEN regulation1_id = 200010007 THEN '2023年4月1日から　第一種指定化学物質 ; Class I (notified on and after April 1, 2023)'
            WHEN regulation1_id = 200010008 THEN '2023年4月1日から　第二種指定化学物質 ; Class II (notified on and after April 1, 2023)'
            WHEN regulation1_id = 200010009 THEN '2023年4月1日から　特定第一種指定化学物質 ; Specified Class I (notified on and after April 1, 2023)'
            WHEN regulation1_id = 200010010 THEN '2023年3月31日まで'
            WHEN regulation1_id = 200010011 THEN '2023年4月1日から'
            WHEN regulation1_id = 200020000 THEN '既存化学物質（名称公表化学物質、新規名称公表化学物質）;Existing Chemical Substances (including Newly Announced Chemical Substances)'
            WHEN regulation1_id = 200020001 THEN '新規名称公表化学物質 ; Newly Announced Chemical Substances'
            WHEN regulation1_id = 200020002 THEN '製造等が禁止される有害物等 ; Chemical Substances Prohibited to Manufacturing, etc'
            WHEN regulation1_id = 200020003 THEN '製造の許可を受けるべき有害物 ; Chemical Substances Requiring Permission for Manufacture, etc'
            WHEN regulation1_id = 200020004 THEN '表示又は通知対象物質（名称等を表示し、又は通知すべき危険物及び有害物）_第57条・施行令第18条 ; Chemical Substances Requiring Labeling and Delivery of Documents, etc.'
            WHEN regulation1_id = 200020005 THEN '第 28 条第３項 健康障害を防止するための指針（がん原性に係る指針対象物質） ; Guidelines for Carcinogenic Substances'
            WHEN regulation1_id = 200020006 THEN '危険物 ; Dangerous'
            WHEN regulation1_id = 200020007 THEN '特定化学物質障害予防規則（特定化学物質等・特化則） ; Specified Chemical Substances'
            WHEN regulation1_id = 200020008 THEN '有機溶剤中毒予防規則（有機溶剤等・有機則） ; Ordinance on Prevention of Organic Solvent Poisoning'
            WHEN regulation1_id = 200020009 THEN '強い変異原性が認められた化学物質（変異原性:57条の4） ; Strong Mutagenic Chemical Substances'
            WHEN regulation1_id = 200020010 THEN '変異原性が認められた化学物質（変異原性:57条の5） ; Mutagenic Chemical Substances'
            WHEN regulation1_id = 200020011 THEN '変異原性が認められた化学物質（変異原性:57条の5）既存化学物質 ; Mutagenic Chemical Substances'
            WHEN regulation1_id = 200020012 THEN '変異原性が認められた化学物質（変異原性:57条の5）新規届出化学物質 ; Mutagenic Chemical Substances'
            WHEN regulation1_id = 200020013 THEN '鉛等（鉛中毒予防規則） ; Ordinance on Prevention of Lead Poisoning'
            WHEN regulation1_id = 200020014 THEN '四アルキル鉛等（四アルキル鉛中毒予防規則） ; Ordinance on Prevention of Tetraalkyl Lead Poisoning, etc'
            WHEN regulation1_id = 200020015 THEN '作業環境評価基準で定める管理濃度 ; Administrative Control Levels of Working Environment Evaluation Standards'
            WHEN regulation1_id = 200020016 THEN '粉塵障害防止規則 ; Ordinance on Prevention of Hazards due to Dust'
            WHEN regulation1_id = 200020017 THEN '腐食性液体 ; Corrosive Liquids'
            WHEN regulation1_id = 200020018 THEN '健康診断対象物質 ; Substances Subject to Medical Examination'
            WHEN regulation1_id = 200020019 THEN '酸素欠乏症防止規則 ; Ordinance on Prevention of Anoxia'
            WHEN regulation1_id = 200020020 THEN '事務所衛生基準規則 ; Ordinance on Health Standards in the Office'
            WHEN regulation1_id = 200020021 THEN 'リスクアセスメント対象物質 ; Substances requiring Risk Assessment'
            WHEN regulation1_id = 200020022 THEN '危険有害化学物質等(規則第24条の14)'
            WHEN regulation1_id = 200020023 THEN '特定危険有害化学物質等(規則第24条の15)'
            WHEN regulation1_id = 200020024 THEN '皮膚吸収性有害物質 ; Skin Absorbable Hazardous Substances'
            WHEN regulation1_id = 200020025 THEN 'がん原性物質（作業記録等の30年保存対象物質） ; Carcinogenicity'
            WHEN regulation1_id = 200020026 THEN '名称公表化学物質 ; Existing Chemical Substances'
            WHEN regulation1_id = 200020027 THEN 'がん原性に係る指針対象物質（健康障害を防止するための指針） ; Guidelines for Carcinogenic Substances'
            WHEN regulation1_id = 200020028 THEN '特定化学物質等（特化則） ; Specified Chemical Substances'
            WHEN regulation1_id = 200020029 THEN '第一類特定化学物質 ; Class I'
            WHEN regulation1_id = 200020030 THEN '第二類特定化学物質 ; Class II'
            WHEN regulation1_id = 200020031 THEN '第三類特定化学物質 ; Class III'
            WHEN regulation1_id = 200020032 THEN '危険有害化学物質等(規則第24条の14)'
            WHEN regulation1_id = 200020033 THEN '特定危険有害化学物質等(規則第24条の15)'
            WHEN regulation1_id = 200030000 THEN '有機シアン化合物から除かれるもの ; Substances Excluded from Organic Cyanide Compounds'
            WHEN regulation1_id = 200030001 THEN '毒物（法令） ; Poisonous Substances'
            WHEN regulation1_id = 200030002 THEN '毒物（政令） ; Poisonous Substances'
            WHEN regulation1_id = 200030003 THEN '劇物（法令） ; Deleterious Substances'
            WHEN regulation1_id = 200030004 THEN '劇物（政令） ; Deleterious Substances'
            WHEN regulation1_id = 200030005 THEN '特定毒物（法令） ; Specified Poisonous Substances'
            WHEN regulation1_id = 200030006 THEN '特定毒物（政令） ; Specified Poisonous Substances'
            WHEN regulation1_id = 200030007 THEN '法律・毒物／政令・毒物 ; Poisonous Substances'
            WHEN regulation1_id = 200030008 THEN '法律・劇物／政令・劇物 ; Deleterious Substances'
            WHEN regulation1_id = 200030009 THEN '法律・特定毒物／政令・特定毒物 ; Specified Poisonous Substances'
            WHEN regulation1_id = 200030010 THEN '毒物 ; Poisonous Substances'
            WHEN regulation1_id = 200030011 THEN '劇物 ; Deleterious Substances'
            WHEN regulation1_id = 200030012 THEN '特定毒物 ; Specified Poisonous Substances'
            WHEN regulation1_id = 200040000 THEN '第1類 ; Category1'
            WHEN regulation1_id = 200040001 THEN '第2類 ; Category2'
            WHEN regulation1_id = 200040002 THEN '第3類 ; Category3'
            WHEN regulation1_id = 200040003 THEN '第4類 ; Category4'
            WHEN regulation1_id = 200040004 THEN '第5類 ; Category5'
            WHEN regulation1_id = 200040005 THEN '第6類 ; Category6'
            WHEN regulation1_id = 200040007 THEN '指定可燃物 ; Specified Combustibles'
            WHEN regulation1_id = 200040008 THEN '貯蔵等の届出を要する物質（法第9条の3） ; Article 9-3 Substances requiring notification of storage'
            WHEN regulation1_id = 200040009 THEN '火災予防条例 ; Fire Prevention Ordinance'
            WHEN regulation1_id = 200040010 THEN '危険等級 I ; Hazard Class 1'
            WHEN regulation1_id = 200040011 THEN '危険等級 II ; Hazard Class 2'
            WHEN regulation1_id = 200040012 THEN '危険等級 III ; Hazard Class 3'
            WHEN regulation1_id = 200040013 THEN '危険等級 - 非該当 ; Non Hazard Class'
            WHEN regulation1_id = 200040014 THEN '非危険物 ; Non-Hazardous Material'
            WHEN regulation1_id = 200050000 THEN '輸出貿易管理令別表第 1 の 16 の項 キャッチオール規制 ; Catch-All Controls (Export Trade Control Order Article 1 Appended table 1)'
            WHEN regulation1_id = 200050001 THEN '輸出貿易管理令別表第二 輸出の承認 ; Export Trade Control Appended Table 2 (Export Approval)'
            WHEN regulation1_id = 200060000 THEN '特定物質 ; Specified substance'
            WHEN regulation1_id = 200060001 THEN '特定物質代替物質 ; Alternatives'
            WHEN regulation1_id = 200070000 THEN 'ばい煙（有害物質） ; Soot and Smoke (Hazardous Substances)'
            WHEN regulation1_id = 200070001 THEN 'ばい煙 ; Soot and Smoke'
            WHEN regulation1_id = 200070002 THEN '揮発性有機化合物（VOC） ; Volatile Organic Compound (VOC)'
            WHEN regulation1_id = 200070003 THEN 'VOCの除外物質 ; VOC Excluded Substances'
            WHEN regulation1_id = 200070004 THEN '特定粉じん ; Specified Particulates'
            WHEN regulation1_id = 200070005 THEN '水銀等 ; Mercury and Its Compounds'
            WHEN regulation1_id = 200070006 THEN '有害大気汚染物質（優先取組） ; Hazardous Air Pollutant (Priority Chemicals)'
            WHEN regulation1_id = 200070007 THEN '有害大気汚染物質（指定物質） ; Hazardous Air Pollutant (Designated Substance)'
            WHEN regulation1_id = 200070008 THEN '有害大気汚染物質 ; Hazardous Air Pollutant'
            WHEN regulation1_id = 200070009 THEN '自動車排出ガス ; Automobile Exhaust'
            WHEN regulation1_id = 200070010 THEN '特定物質 ; Specified Substance'
            WHEN regulation1_id = 200080000 THEN '有害物質 ; Harmful Substances'
            WHEN regulation1_id = 200080001 THEN '指定物質 ; Designated Substances'
            WHEN regulation1_id = 200080002 THEN '排出規制 ; Effluent Regulation'
            WHEN regulation1_id = 200080003 THEN '油分排出規制 ; Oil Effluent Regulation'
            WHEN regulation1_id = 200080004 THEN '個別輸送（個品運送） ; Individual Transportation'
            WHEN regulation1_id = 200080005 THEN '個品運送P ; Individual Transportation P'
            WHEN regulation1_id = 200090000 THEN '特定有害物質 ; Designated Hazardous Substances'
            WHEN regulation1_id = 200090001 THEN '第一種特定有害物質 ; Class 1 Designated Hazardous Substances'
            WHEN regulation1_id = 200090002 THEN '第二種特定有害物質 ; Class 2 Designated Hazardous Substances'
            WHEN regulation1_id = 200090003 THEN '第三種特定有害物質 ; Class 3 Designated Hazardous Substances'
            WHEN regulation1_id = 200100000 THEN '基ポリマー（プラスチック） ; Base polymers (Plastics)'
            WHEN regulation1_id = 200100001 THEN '基ポリマー（コーティング等） ;  Base polymers (Coatings)'
            WHEN regulation1_id = 200100002 THEN '基ポリマー（微量モノマー） ; Base polymers (Trace amount monomer)'
            WHEN regulation1_id = 200100003 THEN '基ポリマー ; Base polymers'
            WHEN regulation1_id = 200100004 THEN '添加剤 ; Additives'
            WHEN regulation1_id = 200100005 THEN '指定添加物 ; Additives'
            WHEN regulation1_id = 200100006 THEN '人の健康を損なう恐れのない添加物 ; Additives'
            WHEN regulation1_id = 200100007 THEN '食品包装として使用する場合'
            WHEN regulation1_id = 200110000 THEN '有害液体物質（Z類物質） ; Harmful Liquid Substances (Z)'
            WHEN regulation1_id = 200110001 THEN '火薬類 ; Explosives'
            WHEN regulation1_id = 200110002 THEN '高圧ガス ; High-pressure gases'
            WHEN regulation1_id = 200110003 THEN '引火性液体類 ; Inflammable liquids'
            WHEN regulation1_id = 200110004 THEN '可燃性物質類 ; Flammable substances'
            WHEN regulation1_id = 200110005 THEN '酸化性物質類 ; Oxidizing Substances'
            WHEN regulation1_id = 200110006 THEN '毒物類 ; Poisons'
            WHEN regulation1_id = 200110007 THEN '放射性物質等 ; Radioactive substances'
            WHEN regulation1_id = 200110008 THEN '腐食性物質 ; Corrosive substances'
            WHEN regulation1_id = 200110009 THEN '有害性物質 ; Toxic substances'
            WHEN regulation1_id = 200110010 THEN '危険物船舶運送及び貯蔵規則（危規則）; Regulations for the Carriage and Storage of Dangerous Goods in Ship'
            WHEN regulation1_id = 200130000 THEN '第３号　引火性液体 ; Class. 3 Inflammable liquids'
            WHEN regulation1_id = 200130001 THEN '第１号　火薬類 ; Class. 1 Explosives'
            WHEN regulation1_id = 200130002 THEN '第２号　高圧ガス（引火性ガス、毒性ガス、その他のガス） ; Class. 2 High pressure gases (flammable gases, toxic gases, other gases)'
            WHEN regulation1_id = 200130003 THEN '第３号　引火性液体 ; Class. 3 Inflammable liquids'
            WHEN regulation1_id = 200130004 THEN '第４号　可燃性物質類（可燃性物質、自然発火性物質、水反応可燃性物質） ; Class. 4 Combustible substances (combustible substances, spontaneous combustible substances, water-reactive combustible substances)'
            WHEN regulation1_id = 200130005 THEN '第５号　酸化性物質類（酸化性物質、有機過酸化物） ; Class. 5 Oxidizing substances (oxidizing substances, organic peroxides)'
            WHEN regulation1_id = 200130006 THEN '第６号　毒物類（毒物、病毒を移しやすい物質） ; Class. 6 PoisoClassus substances (poisoClassus substances, substances that can easily transfer disease or poison)'
            WHEN regulation1_id = 200130007 THEN ''第６号　毒物類（毒物、病毒を移しやすい物質） ; Class. 6 PoisoClassus substances (poisoClassus substances, substances that can easily transfer disease or poison)'
            WHEN regulation1_id = 200130008 THEN '第７号　放射性物質等 ; Class. 7 Radioactive substances, etc.'
            WHEN regulation1_id = 200130009 THEN '第８号　腐食性物質 ; Class. 8 Corrosive substances'
            WHEN regulation1_id = 200130010 THEN '第９号　その他の有害物件 ; Class. 9 Other harmful substances'
            WHEN regulation1_id = 200130011 THEN '第１０号　凶器 ; Class. 10 Weapons'
            WHEN regulation1_id = 200140000 THEN 'その他の危険物・腐食性物質 ; Other Harmful or Corrosive Substances'
            WHEN regulation1_id = 200150000 THEN '特別管理産業廃棄物 ; Specially Controlled Industrial Waste'
            WHEN regulation1_id = 200150001 THEN '産業廃棄物 ; Industrial waste'
            WHEN regulation1_id = 200170000 THEN '有害物質 ; Hazardous Substances'
            WHEN regulation1_id = 200170001 THEN '特定芳香族アミン ; Specific Aromatic Amine'
            WHEN regulation1_id = 200230000 THEN '有害物質 ; Harmful Substances'
            WHEN regulation1_id = 200240000 THEN '鉱油類排出規制 ; Mineral oil emission regulations'
            WHEN regulation1_id = 200250000 THEN 'エポキシ樹脂の硬化剤による健康障害防止'
        ELSE '' END,        
        regulation2 = CASE
            WHEN regulation2_id = 300020000 THEN '発火性 ; Ignitable'
            WHEN regulation2_id = 300020001 THEN '酸化性 ; Oxidizing'
            WHEN regulation2_id = 300020002 THEN '可燃性ガス ; Flammable Gas'
            WHEN regulation2_id = 300020003 THEN '引火性 ; Dangerous Substances_Flammable'
            WHEN regulation2_id = 300020004 THEN '第一類特定化学物質 ; Class I'
            WHEN regulation2_id = 300020005 THEN '第二類特定化学物質 ; Class II'
            WHEN regulation2_id = 300020006 THEN '第三類特定化学物質 ; Class III'
            WHEN regulation2_id = 300020007 THEN '第一種有機溶剤 ; Class I'
            WHEN regulation2_id = 300020008 THEN '第二種有機溶剤 ; Class II'
            WHEN regulation2_id = 300020009 THEN '第三種有機溶剤 ; Class III'
            WHEN regulation2_id = 300020010 THEN '既存化学物質 ; Strong Mutagenic Chemical Substances_Existing Chemical Substances'
            WHEN regulation2_id = 300020011 THEN '新規届出化学物質 ; Newly Announced Chemical Substances'
            WHEN regulation2_id = 300020012 THEN '爆発性 ; Explosive'
            WHEN regulation2_id = 300040000 THEN '自然発火性及び禁水性物質 ; Pyrophoric And Water-Prohibiting Substances'
            WHEN regulation2_id = 300040001 THEN '自己反応性物質 ; Self-Reactive Substances'
            WHEN regulation2_id = 300040002 THEN '酸化性固体 ; Oxidizing Solids'
            WHEN regulation2_id = 300040003 THEN '酸化性液体 ; Oxidizing Liquids'
            WHEN regulation2_id = 300040004 THEN '可燃性固体 ; Flammable Solids'
            WHEN regulation2_id = 300040005 THEN '引火性液体 ; Flammable Liquids'
            WHEN regulation2_id = 300130000 THEN '施行規則第194条危険物告示別表第1'
        ELSE '' END,        
        regulation3 = CASE
            WHEN regulation3_id = 400040000 THEN '第1種 ; Class1'
            WHEN regulation3_id = 400040001 THEN '第2種 ; Class2'
            WHEN regulation3_id = 400040002 THEN '第3種 ; Class3'
            WHEN regulation3_id = 400040003 THEN '特殊引火物 ; Special Inflammable Materials'
            WHEN regulation3_id = 400040004 THEN 'アルコール類 ; Alcohols'
            WHEN regulation3_id = 400040005 THEN '第1石油類 ; Class I Petroleums'
            WHEN regulation3_id = 400040006 THEN '第2石油類 ; Class II Petroleums'
            WHEN regulation3_id = 400040007 THEN '第3石油類 ; Class III Petroleums'
            WHEN regulation3_id = 400040008 THEN '第4石油類 ; Class IV Petroleums'
            WHEN regulation3_id = 400040009 THEN '動植物油類 ; Oil Extracted From Plants And Animals'
        ELSE '' END,        
        regulation4 = CASE
            WHEN regulation4_id = 500040000 THEN '非水溶性'
            WHEN regulation4_id = 500040001 THEN '水溶性'
        ELSE '' END, 
        regulation5 = '';
    """)
    pass
