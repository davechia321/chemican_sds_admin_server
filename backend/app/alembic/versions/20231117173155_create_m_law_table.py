"""create_m_law_table

Revision ID: 5e1a348f12ff
Revises: gp2b33b8978e
Create Date: 2023-11-17 17:31:55.547080

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.sql.functions import current_timestamp


# revision identifiers, used by Alembic.
revision = '5e1a348f12ff'
down_revision = 'gp2b33b8978e'
branch_labels = None
depends_on = None


def upgrade():
    m_law = op.create_table(
        "m_law",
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
    op.bulk_insert(
        m_law,
        [
            {
                "id": 0,
                "name": "",
            },
            {
                "id": 100000000,
                "name": "化学物質の審査及び製造等の規制に関する法律 ; 化審法 ; Chemical Substances Control Law ; CSCL | ENCS",
            },
            {
                "id": 100010000,
                "name": "化学物質排出把握管理促進法（PRTR） ; 化管法 ; Act on Confirmation, etc. of Release Amounts of Specific Chemical Substances in the Environment and Promotion of Improvements to the Management Thereof ; PRTR",
            },
            {
                "id": 100020000,
                "name": "労働安全衛生法 ; 安衛法 | 労安法 ; Industrial Safety and Health Act ; ISHA | ISHL",
            },
            {
                "id": 100030000,
                "name": "毒物及び劇物取締法 ; 毒劇法 ; Poisonous and Deleterious Substances Control Act ; -",
            },
            {
                "id": 100040000,
                "name": "消防法 ; - ; Fire Service Act ; -",
            },
            {
                "id": 100050000,
                "name": "外国為替及び外国貿易法 ; 外為法 ; Foreign Exchange and Foreign Trade Act ; -",
            },
            {
                "id": 100060000,
                "name": "特定物質等の規制等によるオゾン層の保護に関する法律 ; オゾン層保護法 ; Act on the Protection of the Ozone Layer through the Control and Other Measures on Specified Substances and Other Substances ; -",
            },
            {
                "id": 100070000,
                "name": "大気汚染防止法 ; - ; Air Pollution Control Act ; -",
            },
            {
                "id": 100080000,
                "name": "水質汚濁防止法 ; - ; Water Pollution Prevention Act ; -",
            },
            {
                "id": 100090000,
                "name": "土壌汚染対策法 ; - ; Soil Contamination Countermeasures Act ; -",
            },
            {
                "id": 100100000,
                "name": "食品衛生法 ; - ; Food Sanitation Act ; -",
            },
            {
                "id": 100110000,
                "name": "海洋汚染等及び海上災害の防止に関する法律 ; 海洋汚染防止法 ; Act on Prevention of Marine Pollution and Maritime Disaster ; -",
            },
            {
                "id": 100120000,
                "name": "船舶安全法 ; - ; Ship Safety Law ; -",
            },
            {
                "id": 100130000,
                "name": "航空法 ; - ; Civil Aeronautics Act ; -",
            },
            {
                "id": 100140000,
                "name": "港則法  ; - ; Port Regulations Act ; -",
            },
            {
                "id": 100150000,
                "name": "廃棄物の処理及び清掃に関する法律 ; 廃棄物処理法 | 廃掃法 ; Waste Management and Public Cleansing Act ; -",
            },
            {
                "id": 100160000,
                "name": "化学兵器の禁止及び特定物質の規制等に関する法律 ; 化学兵器禁止法 ; Act on Prohibition of Chemical Weapons and Control, etc. of Specific Chemicals ; -",
            },
            {
                "id": 100170000,
                "name": "有害物質を含有する家庭用品の規制に関する法律 ; 家庭用品規制法 ; Act on the Control of Household Products Containing Harmful Substances ; -",
            },
            {
                "id": 100180000,
                "name": "高圧ガス保安法 ; - ; High Pressure Gas Safety Act ; -",
            },
            {
                "id": 100190000,
                "name": "じん肺法 ; - ; The Pneumoconiosis Law ; -",
            },
            {
                "id": 100200000,
                "name": "アルコール事業法 ; - ; Ethanol Business Act ; -",
            },
            {
                "id": 100210000,
                "name": "酒税法 ; - ; Liquor Tax Law ; -",
            },
            {
                "id": 100220000,
                "name": "地球温暖化対策の推進に関わる法律 ; 地球温暖化対策推進法 ; Act on Promotion of Global Warming Countermeasures ; -",
            },
            {
                "id": 100230000,
                "name": "水道法 ; - ; Water Supply Act ; -",
            },
            {
                "id": 100240000,
                "name": "下水道法 ; - ; Sewerage Act ; -",
            },
            {
                "id": 100250000,
                "name": "労働基準法 ; - ; Labor Standards Act ; -",
            },
            {
                "id": 100260000,
                "name": "道路法 ; - ; Road Act ; -",
            },
            {
                "id": 100270000,
                "name": "特定有害廃棄物輸出入規制法（バーゼル法） ; - ; Act on Control of Export, Import and Others of Specified Hazardous Wastes and Other Wastes ; -",
            },
            {
                "id": 100280000,
                "name": "農薬取締法 ; - ; Order for Enforcement of the Agricultural Chemicals Regulation Act ; -",
            },
            {
                "id": 100290000,
                "name": "悪臭防止法 ; - ; Offensive Odor Control Act ; -",
            },
            {
                "id": 100300000,
                "name": "医薬品医療機器等法 ; 薬機法 ; Pharmaceutical and Medical Device Act ; PMD Act",
            },
            {
                "id": 100310000,
                "name": "火薬類取締法 ; - ; Explosives Control Act ; -",
            },
            {
                "id": 100320000,
                "name": "麻薬及び向精神薬取締法 ; - ; Narcotics and Psychotropics Control Act ; -",
            },
            {
                "id": 100330000,
                "name": "覚せい剤取締法 ; - ; Stimulants Control Act ; -",
            },
            {
                "id": 100340000,
                "name": "日本農林規格等に関する法律 ; JAS法 ; Japanese Agricultural Standard ; JAS",
            },
            {
                "id": 100350000,
                "name": "計量法 ; - ; Measurement Act ; -",
            },
            {
                "id": 100360000,
                "name": "作業環境測定法 ; - ; Working Environment Measurement Act ; -",
            },
            {
                "id": 100370000,
                "name": "砕石法 ; - ; Crushed Stone Act ; -",
            },
            {
                "id": 100380000,
                "name": "飼料の安全性の確保及び品質の改善に関する法律 ; 飼料安全法 ; Act on Safety Assurance and Quality Improvement of Feeds ; -",
            },
            {
                "id": 100390000,
                "name": "肥料の品質の確保等に関する法律 ; - ; Fertilizer Control Act ; -",
            },
            {
                "id": 100400000,
                "name": "船員法 ; - ; Mariners Law ; -",
            },
            {
                "id": 100410000,
                "name": "医薬部外品原料規格 ; - ; Japanese Standards of Quasi-drug Ingredients ; JSQI",
            },
            {
                "id": 100420000,
                "name": "化粧品原料基準 ; - ; The Japanese Standards of Cosmetic Ingredients ; JSCI",
            },
            {
                "id": 100430000,
                "name": "薬事法 ; - ; The Pharmaceutical Affairs Law ; -",
            },
            {
                "id": 100440000,
                "name": "建築基準法 ; - ; Building Standards Act ; -",
            },
            {
                "id": 100450000,
                "name": "塩事業法 ; - ; - ; -",
            },
            {
                "id": 100460000,
                "name": "道路運送車両法 ; - ; Road Trucking Vehicle Act ; -",
            },
            {
                "id": 100470000,
                "name": "包装容器リサイクル法 ; - ; The Containers and Packaging Recycling Law ; -",
            },
            {
                "id": 100480000,
                "name": "火薬取締法 ; - ; Explosives Control Law ; -",
            },
            {
                "id": 100490000,
                "name": "国際海上危険物規定 ; - ; International Maritime Dangerous Goods Code ; IMDG",
            },
            {
                "id": 100500000,
                "name": "国際民間航空機関 ; - ; International Civil Aviation Organization ; ICAO",
            },
            {
                "id": 100510000,
                "name": "火災予防条例 ; - ; - ; -",
            },
            {
                "id": 100520000,
                "name": "マルポール条約 ; - ; International Convention for the Prevention of Pollution from Ships, 1973, as modified by the Protocol of 1978 relating thereto ; MARPOL",
            },
            {
                "id": 100530000,
                "name": "特定製品に係るフロン類の回収及び破壊の実施の確保等に関する法律 ; フロン回収破壊法 ; Act Concerning the Recovery and Destruction of Fluorocarbons ; -",
            },
            {
                "id": 100540000,
                "name": "国際化学兵器禁止条約 ; - ; Chemical Weapons Convention ; CWC",
            },
            {
                "id": 100550000,
                "name": "農用地の土壌の汚染防止等に関する法律 ; 農用地汚染防止法 ; - ; -",
            },
            {
                "id": 100560000,
                "name": "残留性有機汚染物質に関するストックホルム条約 ; POPs条約 ; Stockholm Convention on Persistent Organic Pollutants ; POPs",
            },
            {
                "id": 100570000,
                "name": "輸出貿易管理令 ; - ; Export Trade Control Order ; -",
            },
            {
                "id": 100580000,
                "name": "改正産業安全保健法 ; 改正OSHA ; - ; -",
            },
            {
                "id": 100590000,
                "name": "液化石油ガスの保安の確保及び取引の適正化に関する法律 ; - ; Act Concerning the Securing of Safety and the Optimization of Transaction of Liquefied Petroleum Gas ; -",
            },
            {
                "id": 100600000,
                "name": "関税定率法 ; - ; Customs Tariff Act ; -",
            },
            {
                "id": 100610000,
                "name": "食品表示法 ; - ; - ; -",
            },
            {
                "id": 100620000,
                "name": "あへん法 ; - ; - ; -",
            },
            {
                "id": 100630000,
                "name": "国際的な協力の下に規制薬物に係る不正行為を助長する行為等の防止を図るための麻薬及び向精神薬取締法等の特例等に関する法律 ; 麻薬特例法 ; - ; -",
            },
            {
                "id": 100640000,
                "name": "大麻取締法 ; - ; - ; -",
            },
            {
                "id": 100650000,
                "name": "家庭用品品質表示法 ; - ; - ; -",
            },
            {
                "id": 100660000,
                "name": "特定家庭用機器再商品化法 ; 家電リサイクル法 ; - ; -",
            },
            {
                "id": 100670000,
                "name": "オゾン層を破壊する物質に関するモントリオール議定書 ; モントリオール議定書 ; Montreal Protocol on Substances that Deplete the Ozone Layer ; -",
            },
            {
                "id": 100680000,
                "name": "ロッテルダム条約 ; - ; Prior Informed Consent ; PIC",
            },
            {
                "id": 100690000,
                "name": "粉塵障害防止規則 ; - ; Ordinance on Prevention of Hazards Due to Dust Ministry of Labour Ordinance ; -",
            },
            {
                "id": 100700000,
                "name": "関税暫定措置法 ; - ; Act on Temporary Measures concerning Customs ; -",
            },
        ]
    )
    pass


def downgrade():
    op.drop_table("m_law")
    pass
