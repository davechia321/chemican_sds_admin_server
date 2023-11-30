"""create_sds_section15_law_table

Revision ID: c7c4405e2b05
Revises: e9a5ef11dc9b
Create Date: 2023-11-18 15:47:08.035986

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'c7c4405e2b05'
down_revision = 'e9a5ef11dc9b'
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds_section15",
        sa.Column(
            "law_id",
            sa.Integer(),
            sa.ForeignKey("m_law.id"),
            index=True,
            server_default="0",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section15",
        sa.Column(
            "regulation1_id",
            sa.Integer(),
            sa.ForeignKey("m_regulation.id"),
            index=True,
            server_default="0",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section15",
        sa.Column(
            "regulation2_id",
            sa.Integer(),
            sa.ForeignKey("m_regulation.id"),
            index=True,
            server_default="0",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section15",
        sa.Column(
            "regulation3_id",
            sa.Integer(),
            sa.ForeignKey("m_regulation.id"),
            index=True,
            server_default="0",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section15",
        sa.Column(
            "regulation4_id",
            sa.Integer(),
            sa.ForeignKey("m_regulation.id"),
            index=True,
            server_default="0",
            nullable=False,
        ),
    )
    op.add_column(
        "sds_section15",
        sa.Column(
            "regulation5_id",
            sa.Integer(),
            sa.ForeignKey("m_regulation.id"),
            index=True,
            server_default="0",
            nullable=False,
        ),
    )
    op.execute("""
UPDATE sds_section15
    SET law_id = CASE
        WHEN law LIKE '%化審法%' THEN 100000000
        WHEN law LIKE '%化管法%' THEN 100010000
        WHEN law LIKE '%安衛法%' THEN 100020000
        WHEN law LIKE '%毒劇法%' THEN 100030000
        WHEN law LIKE '%消防法%' THEN 100040000
        WHEN law LIKE '%外為法%' THEN 100050000
        WHEN law LIKE '%オゾン層保護法%' THEN 100060000
        WHEN law LIKE '%大気汚染防止法%' THEN 100070000
        WHEN law LIKE '%水質汚濁防止法%' THEN 100080000
        WHEN law LIKE '%土壌汚染対策法%' THEN 100090000
        WHEN law LIKE '%食品衛生法%' THEN 100100000
        WHEN law LIKE '%海洋汚染防止法%' THEN 100110000
        WHEN law LIKE '%船舶安全法%' THEN 100120000
        WHEN law LIKE '%航空法%' THEN 100130000
        WHEN law LIKE '%港則法%' THEN 100140000
        WHEN law LIKE '%廃棄物処理法%' THEN 100150000
        WHEN law LIKE '%化学兵器禁止法%' THEN 100160000
        WHEN law LIKE '%家庭用品規制法%' THEN 100170000
        WHEN law LIKE '%高圧ガス保安法%' THEN 100180000
        WHEN law LIKE '%じん肺法%' THEN 100190000
        WHEN law LIKE '%アルコール事業法%' THEN 100200000
        WHEN law LIKE '%酒税法%' THEN 100210000
        WHEN law LIKE '%地球温暖化対策の推進に関わる法律%' OR law LIKE '%地球温暖化対策推進法%' THEN 100220000
        WHEN law LIKE '%水道法%' THEN 100230000
        WHEN law LIKE '%下水道法%' THEN 100240000
        WHEN law LIKE '%労働基準法%' THEN 100250000
        WHEN law LIKE '%道路法%' THEN 100260000
        WHEN law LIKE '%特定有害廃棄物輸出入規制法%' OR law LIKE '%バーゼル法%' THEN 100270000
        WHEN law LIKE '%農薬取締法%' THEN 100280000
        WHEN law LIKE '%悪臭防止法%' THEN 100290000
        WHEN law LIKE '%医薬品医療機器等法%' THEN 100300000
        WHEN law LIKE '%火薬類取締法%' THEN 100310000
        WHEN law LIKE '%麻薬及び向精神薬取締法%' THEN 100320000
        WHEN law LIKE '%覚せい剤取締法%' THEN 100330000
        WHEN law LIKE '%日本農林規格等に関する法律%' THEN 100340000
        WHEN law LIKE '%計量法%' THEN 100350000
        WHEN law LIKE '%作業環境測定法%' THEN 100360000
        WHEN law LIKE '%砕石法%' THEN 100370000
        WHEN law LIKE '%飼料の安全性の確保及び品質の改善に関する法律%' THEN 100380000
        WHEN law LIKE '%肥料の品質の確保等に関する法律%' THEN 100390000
        WHEN law LIKE '%船員法%' THEN 100400000
        WHEN law LIKE '%医薬部外品原料規格%' THEN 100410000
        WHEN law LIKE '%化粧品原料基準%' THEN 100420000
        WHEN law LIKE '%薬事法%' THEN 100430000
        WHEN law LIKE '%建築基準法%' THEN 100440000
        WHEN law LIKE '%塩事業法%' THEN 100450000
        WHEN law LIKE '%道路運送車両法%' THEN 100460000
        WHEN law LIKE '%包装容器リサイクル法%' THEN 100470000
        WHEN law LIKE '%火薬取締法%' THEN 100480000
        WHEN law LIKE '%国際海上危険物規定%' OR law LIKE '%IMDG%' THEN 100490000
        WHEN law LIKE '%国際民間航空機関%' OR law LIKE '%ICAO%' THEN 100500000
        WHEN law LIKE '%火災予防条例%' THEN 100510000
        WHEN law LIKE '%マルポール条約%' OR law LIKE '%MARPOL%' THEN 100520000
        WHEN law LIKE '%特定製品に係るフロン類の回収及び破壊の実施の確保等に関する法律%' THEN 100530000
        WHEN law LIKE '%国際化学兵器禁止条約%' THEN 100540000
        WHEN law LIKE '%農用地の土壌の汚染防止等に関する法律%' OR law LIKE '%農用地汚染防止法%' THEN 100550000
        WHEN law LIKE '%ストックホルム条約%' THEN 100560000
        WHEN law LIKE '%輸出貿易管理令%' THEN 100570000
        WHEN law LIKE '%改正産業安全保健法%' THEN 100580000
        WHEN law LIKE '%液化石油ガスの保安の確保及び取引の適正化に関する法律%' THEN 100590000
        WHEN law LIKE '%関税定率法%' THEN 100600000
        WHEN law LIKE '%食品表示法%' THEN 100610000
        WHEN law LIKE '%あへん法%' THEN 100620000
        WHEN law LIKE '%国際的な協力の下に規制薬物に係る不正行為を助長する行為等の防止を図るための麻薬及び向精神薬取締法等の特例等に関する法律%' THEN 100630000
        WHEN law LIKE '%大麻取締法%' THEN 100640000
        WHEN law LIKE '%家庭用品品質表示法%' THEN 100650000
        WHEN law LIKE '%特定家庭用機器再商品化法%' THEN 100660000
        WHEN law LIKE '%モントリオール議定書%' THEN 100670000
        WHEN law LIKE '%ロッテルダム条約%' OR law LIKE '%PIC%' THEN 100680000
        WHEN law LIKE '%粉塵障害防止規則%' OR  law LIKE '%粉じん障害防止規則%' THEN 100690000
        WHEN law LIKE '%関税暫定措置法%' THEN 100700000
    ELSE 0 END,    
    regulation1_id = CASE
        WHEN law LIKE '%化審法%' AND regulation1 LIKE '%第一種特定化学物質%' THEN 200000000
        WHEN law LIKE '%化審法%' AND regulation1 LIKE '%第二種特定化学物質%' THEN 200000001
        WHEN law LIKE '%化審法%' AND regulation1 LIKE '%監視化学物質%' THEN 200000002
        WHEN law LIKE '%化審法%' AND regulation1 LIKE '%優先評価化学物質%' THEN 200000003
        WHEN law LIKE '%化審法%' AND regulation1 LIKE '%（取消）優先評価化学物質%' THEN 200000004
        WHEN law LIKE '%化審法%' AND regulation1 LIKE '%新規公示化学物質%' THEN 200000005
        WHEN law LIKE '%化審法%' AND regulation1 LIKE '%新規公示化学物質（2011年4月1日以降届出）%' THEN 200000006
        WHEN law LIKE '%化審法%' AND regulation1 LIKE '%新規公示化学物質（2011年3月31日以前届出）%' THEN 200000007
        WHEN law LIKE '%化審法%' AND regulation1 LIKE '%既存化学物質%' THEN 200000008
        WHEN law LIKE '%化審法%' AND regulation1 LIKE '%旧第二種監視化学物質%' THEN 200000009
        WHEN law LIKE '%化審法%' AND regulation1 LIKE '%旧第三種監視化学物質%' THEN 200000010
        WHEN law LIKE '%化審法%' AND regulation1 LIKE '%製造輸入量の届出を要しない物質（届出不要物質）%' THEN 200000011
        WHEN law LIKE '%化管法%' AND regulation1 LIKE '%指定化学物質' THEN 200010000
        WHEN law LIKE '%化管法%' AND regulation1 LIKE '%第一種指定化学物質%' THEN 200010001
        WHEN law LIKE '%化管法%' AND regulation1 LIKE '%第二種指定化学物質%' THEN 200010002
        WHEN law LIKE '%化管法%' AND regulation1 LIKE '%特定第一種指定化学物質%' THEN 200010003
        WHEN law LIKE '%化管法%' AND regulation1 LIKE '%2023年3月31日まで　第一種指定化学物質%' THEN 200010004
        WHEN law LIKE '%化管法%' AND regulation1 LIKE '%2023年3月31日まで　第二種指定化学物質%' THEN 200010005
        WHEN law LIKE '%化管法%' AND regulation1 LIKE '%2023年3月31日まで　特定第一種指定化学物質%' THEN 200010006
        WHEN law LIKE '%化管法%' AND regulation1 LIKE '%2023年4月1日から　第一種指定化学物質%' THEN 200010007
        WHEN law LIKE '%化管法%' AND regulation1 LIKE '%2023年4月1日から　第二種指定化学物質%' THEN 200010008
        WHEN law LIKE '%化管法%' AND regulation1 LIKE '%2023年4月1日から　特定第一種指定化学物質%' THEN 200010009
        WHEN law LIKE '%化管法%' AND regulation1 LIKE '%2023年3月31日まで' THEN 200010010
        WHEN law LIKE '%化管法%' AND regulation1 LIKE '%2023年4月1日から' THEN 200010011
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%既存化学物質（名称公表化学物質、新規名称公表化学物質）;Existing Chemical Substances (including Newly Announced Chemical Substances)' THEN 200020000
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%新規名称公表化学物質%' THEN 200020001
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%製造等が禁止される有害物等%' THEN 200020002
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%製造の許可を受けるべき有害物%' THEN 200020003
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%表示又は通知対象物質（名称等を表示し、又は通知すべき危険物及び有害物）_第57条・施行令第18条%' THEN 200020004
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%第 28 条第３項 健康障害を防止するための指針（がん原性に係る指針対象物質）%' THEN 200020005
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%危険物%' THEN 200020006
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%特定化学物質障害予防規則（特定化学物質等・特化則）%' THEN 200020007
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%有機溶剤中毒予防規則（有機溶剤等・有機則）%' THEN 200020008
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%強い変異原性が認められた化学物質（変異原性:57条の4）%' THEN 200020009
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%変異原性が認められた化学物質（変異原性:57条の5）%' THEN 200020010
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%変異原性が認められた化学物質（変異原性:57条の5）既存化学物質%' THEN 200020011
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%変異原性が認められた化学物質（変異原性:57条の5）新規届出化学物質%' THEN 200020012
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%鉛等（鉛中毒予防規則）%' THEN 200020013
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%四アルキル鉛等（四アルキル鉛中毒予防規則）%' THEN 200020014
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%作業環境評価基準で定める管理濃度%' THEN 200020015
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%粉塵障害防止規則%' THEN 200020016
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%腐食性液体%' THEN 200020017
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%健康診断対象物質%' THEN 200020018
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%酸素欠乏症防止規則%' THEN 200020019
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%事務所衛生基準規則%' THEN 200020020
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%リスクアセスメント対象物質%' THEN 200020021
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%危険有害化学物質等(規則第24条の14)' THEN 200020022
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%特定危険有害化学物質等(規則第24条の15)' THEN 200020023
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%皮膚吸収性有害物質%' THEN 200020024
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%がん原性物質（作業記録等の30年保存対象物質）%' THEN 200020025
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%名称公表化学物質%' THEN 200020026
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%がん原性に係る指針対象物質（健康障害を防止するための指針）%' THEN 200020027
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%特定化学物質等（特化則）%' THEN 200020028
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%第一類特定化学物質%' THEN 200020029
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%第二類特定化学物質%' THEN 200020030
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%第三類特定化学物質%' THEN 200020031
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%危険有害化学物質等(規則第24条の14)%' THEN 200020032
        WHEN law LIKE '%安衛法%' AND regulation1 LIKE '%特定危険有害化学物質等(規則第24条の15)%' THEN 200020033
        WHEN law LIKE '%毒劇法%' AND regulation1 LIKE '%有機シアン化合物から除かれるもの%' THEN 200030000
        WHEN law LIKE '%毒劇法%' AND regulation1 LIKE '%毒物（法令）%' THEN 200030001
        WHEN law LIKE '%毒劇法%' AND regulation1 LIKE '%毒物（政令）%' THEN 200030002
        WHEN law LIKE '%毒劇法%' AND regulation1 LIKE '%劇物（法令）%' THEN 200030003
        WHEN law LIKE '%毒劇法%' AND regulation1 LIKE '%劇物（政令）%' THEN 200030004
        WHEN law LIKE '%毒劇法%' AND regulation1 LIKE '%特定毒物（法令）%' THEN 200030005
        WHEN law LIKE '%毒劇法%' AND regulation1 LIKE '%特定毒物（政令）%' THEN 200030006
        WHEN law LIKE '%毒劇法%' AND regulation1 LIKE '%法律・毒物／政令・毒物%' THEN 200030007
        WHEN law LIKE '%毒劇法%' AND regulation1 LIKE '%法律・劇物／政令・劇物%' THEN 200030008
        WHEN law LIKE '%毒劇法%' AND regulation1 LIKE '%法律・特定毒物／政令・特定毒物%' THEN 200030009
        WHEN law LIKE '%毒劇法%' AND regulation1 LIKE '%毒物%' THEN 200030010
        WHEN law LIKE '%毒劇法%' AND regulation1 LIKE '%劇物%' THEN 200030011
        WHEN law LIKE '%毒劇法%' AND regulation1 LIKE '%特定毒物%' THEN 200030012
        WHEN law LIKE '%毒劇法%' AND regulation1 LIKE '%有機シアン化合物から除かれるもの%' THEN 200030003
        WHEN law LIKE '%消防法%' AND regulation1 LIKE '%第1類%' THEN 200040000
        WHEN law LIKE '%消防法%' AND regulation1 LIKE '%第2類%' THEN 200040001
        WHEN law LIKE '%消防法%' AND regulation1 LIKE '%第3類%' THEN 200040002
        WHEN law LIKE '%消防法%' AND regulation1 LIKE '%第4類%' THEN 200040003
        WHEN law LIKE '%消防法%' AND regulation1 LIKE '%第5類%' THEN 200040004
        WHEN law LIKE '%消防法%' AND regulation1 LIKE '%第6類%' THEN 200040005
        WHEN law LIKE '%消防法%' AND regulation1 LIKE '%指定可燃物%' THEN 200040007
        WHEN law LIKE '%消防法%' AND regulation1 LIKE '%貯蔵等の届出を要する物質（法第9条の3）%' THEN 200040008
        WHEN law LIKE '%消防法%' AND regulation1 LIKE '%火災予防条例%' THEN 200040009
        WHEN law LIKE '%消防法%' AND regulation1 LIKE '%危険等級 I%' THEN 200040010
        WHEN law LIKE '%消防法%' AND regulation1 LIKE '%危険等級 II%' THEN 200040011
        WHEN law LIKE '%消防法%' AND regulation1 LIKE '%危険等級 III%' THEN 200040012
        WHEN law LIKE '%消防法%' AND regulation1 LIKE '%危険等級 - 非該当%' THEN 200040013
        WHEN law LIKE '%消防法%' AND regulation1 LIKE '%非危険物%' THEN 200040014
        WHEN law LIKE '%外為法%' AND regulation1 LIKE '%輸出貿易管理令別表第 1 の 16 の項 キャッチオール規制%' THEN 200050000
        WHEN law LIKE '%外為法%' AND regulation1 LIKE '%輸出貿易管理令別表第二 輸出の承認%' THEN 200050001
        WHEN law LIKE '%オゾン層保護法%' AND regulation1 LIKE '%特定物質%' THEN 200060000
        WHEN law LIKE '%オゾン層保護法%' AND regulation1 LIKE '%特定物質代替物質%' THEN 200060001
        WHEN law LIKE '%大気汚染防止法%' AND regulation1 LIKE '%ばい煙（有害物質）%' THEN 200070000
        WHEN law LIKE '%大気汚染防止法%' AND regulation1 LIKE '%ばい煙%' THEN 200070001
        WHEN law LIKE '%大気汚染防止法%' AND regulation1 LIKE '%揮発性有機化合物（VOC）%' THEN 200070002
        WHEN law LIKE '%大気汚染防止法%' AND regulation1 LIKE '%VOCの除外物質%' THEN 200070003
        WHEN law LIKE '%大気汚染防止法%' AND regulation1 LIKE '%特定粉じん%' THEN 200070004
        WHEN law LIKE '%大気汚染防止法%' AND regulation1 LIKE '%水銀等%' THEN 200070005
        WHEN law LIKE '%大気汚染防止法%' AND regulation1 LIKE '%有害大気汚染物質（優先取組）%' THEN 200070006
        WHEN law LIKE '%大気汚染防止法%' AND regulation1 LIKE '%有害大気汚染物質（指定物質）%' THEN 200070007
        WHEN law LIKE '%大気汚染防止法%' AND regulation1 LIKE '%有害大気汚染物質%' THEN 200070008
        WHEN law LIKE '%大気汚染防止法%' AND regulation1 LIKE '%自動車排出ガス%' THEN 200070009
        WHEN law LIKE '%大気汚染防止法%' AND regulation1 LIKE '%特定物質 ; Specified Substance%' THEN 200070010
        WHEN law LIKE '%水質汚濁防止法%' AND regulation1 LIKE '%有害物質%' THEN 200080000
        WHEN law LIKE '%水質汚濁防止法%' AND regulation1 LIKE '%指定物質%' THEN 200080001
        WHEN law LIKE '%水質汚濁防止法%' AND regulation1 LIKE '%排出規制%' THEN 200080002
        WHEN law LIKE '%水質汚濁防止法%' AND regulation1 LIKE '%油分排出規制%' THEN 200080003
        WHEN law LIKE '%水質汚濁防止法%' AND regulation1 LIKE '%個別輸送（個品運送）%' THEN 200080004
        WHEN law LIKE '%水質汚濁防止法%' AND regulation1 LIKE '%個品運送P%' THEN 200080005
        WHEN law LIKE '%土壌汚染対策法%' AND regulation1 LIKE '%特定有害物質%' THEN 200090000
        WHEN law LIKE '%土壌汚染対策法%' AND regulation1 LIKE '%第一種特定有害物質%' THEN 200090001
        WHEN law LIKE '%土壌汚染対策法%' AND regulation1 LIKE '%第二種特定有害物質%' THEN 200090002
        WHEN law LIKE '%土壌汚染対策法%' AND regulation1 LIKE '%第三種特定有害物質%' THEN 200090003
        WHEN law LIKE '%食品衛生法%' AND regulation1 LIKE '%基ポリマー（プラスチック）%' THEN 200100000
        WHEN law LIKE '%食品衛生法%' AND regulation1 LIKE '%基ポリマー（コーティング等）%' THEN 200100001
        WHEN law LIKE '%食品衛生法%' AND regulation1 LIKE '%基ポリマー（微量モノマー）%' THEN 200100002
        WHEN law LIKE '%食品衛生法%' AND regulation1 LIKE '%基ポリマー%' THEN 200100003
        WHEN law LIKE '%食品衛生法%' AND regulation1 LIKE '%添加剤%' THEN 200100004
        WHEN law LIKE '%食品衛生法%' AND regulation1 LIKE '%指定添加物%' THEN 200100005
        WHEN law LIKE '%食品衛生法%' AND regulation1 LIKE '%人の健康を損なう恐れのない添加物%' THEN 200100006
        WHEN law LIKE '%食品衛生法%' AND regulation1 LIKE '%食品包装として使用する場合%' THEN 200100007
        WHEN law LIKE '%海洋汚染防止法%' AND regulation1 LIKE '%有害液体物質（Z類物質）%' THEN 200110000
        WHEN law LIKE '%海洋汚染防止法%' AND regulation1 LIKE '%火薬類%' THEN 200110001
        WHEN law LIKE '%海洋汚染防止法%' AND regulation1 LIKE '%高圧ガス%' THEN 200110002
        WHEN law LIKE '%海洋汚染防止法%' AND regulation1 LIKE '%引火性液体類%' THEN 200110003
        WHEN law LIKE '%海洋汚染防止法%' AND regulation1 LIKE '%可燃性物質類%' THEN 200110004
        WHEN law LIKE '%海洋汚染防止法%' AND regulation1 LIKE '%酸化性物質類%' THEN 200110005
        WHEN law LIKE '%海洋汚染防止法%' AND regulation1 LIKE '%毒物類%' THEN 200110006
        WHEN law LIKE '%海洋汚染防止法%' AND regulation1 LIKE '%放射性物質等%' THEN 200110007
        WHEN law LIKE '%海洋汚染防止法%' AND regulation1 LIKE '%腐食性物質%' THEN 200110008
        WHEN law LIKE '%海洋汚染防止法%' AND regulation1 LIKE '%有害性物質%' THEN 200110009
        WHEN law LIKE '%海洋汚染防止法%' AND regulation1 LIKE '%危険物船舶運送及び貯蔵規則（危規則）%' THEN 200110010
        WHEN law LIKE '%航空法%' AND regulation1 LIKE '%第３号　引火性液体%' THEN 200130000
        WHEN law LIKE '%航空法%' AND regulation1 LIKE '%第１号　火薬類 ; Class. 1 Explosives%' THEN 200130001
        WHEN law LIKE '%航空法%' AND regulation1 LIKE '%第２号　高圧ガス（引火性ガス、毒性ガス、その他のガス） ; Class. 2 High pressure gases (flammable gases, toxic gases, other gases)%' THEN 200130002
        WHEN law LIKE '%航空法%' AND regulation1 LIKE '%第３号　引火性液体 ; Class. 3 Inflammable liquids%' THEN 200130003
        WHEN law LIKE '%航空法%' AND regulation1 LIKE '%第４号　可燃性物質類（可燃性物質、自然発火性物質、水反応可燃性物質） ; Class. 4 Combustible substances (combustible substances, spontaneous combustible substances, water-reactive combustible substances)%' THEN 200130004
        WHEN law LIKE '%航空法%' AND regulation1 LIKE '%第５号　酸化性物質類（酸化性物質、有機過酸化物） ; Class. 5 Oxidizing substances (oxidizing substances, organic peroxides)%' THEN 200130005
        WHEN law LIKE '%航空法%' AND regulation1 LIKE '%第６号　毒物類（毒物、病毒を移しやすい物質） ; Class. 6 PoisoClassus substances (poisoClassus substances, substances that can easily transfer disease or poison)%' THEN 200130006
        WHEN law LIKE '%航空法%' AND regulation1 LIKE '%第６号　毒物類（毒物、病毒を移しやすい物質） ; Class. 6 PoisoClassus substances (poisoClassus substances, substances that can easily transfer disease or poison)%' THEN 200130007
        WHEN law LIKE '%航空法%' AND regulation1 LIKE '%第７号　放射性物質等 ; Class. 7 Radioactive substances, etc.%' THEN 200130008
        WHEN law LIKE '%航空法%' AND regulation1 LIKE '%第８号　腐食性物質 ; Class. 8 Corrosive substances%' THEN 200130009
        WHEN law LIKE '%航空法%' AND regulation1 LIKE '%第９号　その他の有害物件 ; Class. 9 Other harmful substances%' THEN 200130010
        WHEN law LIKE '%航空法%' AND regulation1 LIKE '%第１０号　凶器 ; Class. 10 Weapons%' THEN 200130011
        WHEN law LIKE '%港則法%' AND regulation1 LIKE '%その他の危険物・腐食性物質 ; Other Harmful or Corrosive Substances%' THEN 200140000
        WHEN law LIKE '%廃棄物処理法%' AND regulation1 LIKE '%特別管理産業廃棄物%' THEN 200150000
        WHEN law LIKE '%廃棄物処理法%' AND regulation1 LIKE '%産業廃棄物%' THEN 200150001
        WHEN law LIKE '%家庭用品規制法%' AND regulation1 LIKE '%有害物質%' THEN 200170000
        WHEN law LIKE '%家庭用品規制法%' AND regulation1 LIKE '%特定芳香族アミン%' THEN 200170001
        WHEN law LIKE '%水道法%' AND regulation1 LIKE '%有害物質%' THEN 200230000
        WHEN law LIKE '%下水道法%' AND regulation1 LIKE '%鉱油類排出規制%' THEN 200240000
        WHEN law LIKE '%労働基準法%' AND regulation1 LIKE '%エポキシ樹脂の硬化剤による健康障害防止%' THEN 200250000
    ELSE 0 END,        
    regulation2_id = CASE
        WHEN law LIKE '%安衛法%' AND regulation2 LIKE '%発火性%' THEN 300020000
        WHEN law LIKE '%安衛法%' AND regulation2 LIKE '%酸化性%' THEN 300020001
        WHEN law LIKE '%安衛法%' AND regulation2 LIKE '%可燃性ガス%' THEN 300020002
        WHEN law LIKE '%安衛法%' AND regulation2 LIKE '%引火性%' THEN 300020003
        WHEN law LIKE '%安衛法%' AND regulation2 LIKE '%第一類特定化学物質%' THEN 300020004
        WHEN law LIKE '%安衛法%' AND regulation2 LIKE '%第二類特定化学物質%' THEN 300020005
        WHEN law LIKE '%安衛法%' AND regulation2 LIKE '%第三類特定化学物質%' THEN 300020006
        WHEN law LIKE '%安衛法%' AND regulation2 LIKE '%第一種有機溶剤%' THEN 300020007
        WHEN law LIKE '%安衛法%' AND regulation2 LIKE '%第二種有機溶剤%' THEN 300020008
        WHEN law LIKE '%安衛法%' AND regulation2 LIKE '%第三種有機溶剤%' THEN 300020009
        WHEN law LIKE '%安衛法%' AND regulation2 LIKE '%既存化学物質%' THEN 300020010
        WHEN law LIKE '%安衛法%' AND regulation2 LIKE '%新規届出化学物質%' THEN 300020011
        WHEN law LIKE '%安衛法%' AND regulation2 LIKE '%爆発性%' THEN 300020012
        WHEN law LIKE '%消防法%' AND regulation2 LIKE '%自然発火性及び禁水性物質%' THEN 300040000
        WHEN law LIKE '%消防法%' AND regulation2 LIKE '%自己反応性物質%' THEN 300040001
        WHEN law LIKE '%消防法%' AND regulation2 LIKE '%酸化性固体%' THEN 300040002
        WHEN law LIKE '%消防法%' AND regulation2 LIKE '%酸化性液体%' THEN 300040003
        WHEN law LIKE '%消防法%' AND regulation2 LIKE '%可燃性固体%' THEN 300040004
        WHEN law LIKE '%消防法%' AND regulation2 LIKE '%引火性液体%' THEN 300040005
        WHEN law LIKE '%航空法%' AND regulation2 LIKE '%施行規則第194条危険物告示別表第1%' THEN 300130000
    ELSE 0 END,        
    regulation3_id = CASE
        WHEN law LIKE '%消防法%' AND regulation2 LIKE '%第1種%' THEN 400040000
        WHEN law LIKE '%消防法%' AND regulation2 LIKE '%第2種%' THEN 400040001
        WHEN law LIKE '%消防法%' AND regulation2 LIKE '%第3種%' THEN 400040002
        WHEN law LIKE '%消防法%' AND regulation2 LIKE '%特殊引火物%' THEN 400040003
        WHEN law LIKE '%消防法%' AND regulation2 LIKE '%アルコール類%' THEN 400040004
        WHEN law LIKE '%消防法%' AND regulation2 LIKE '%第1石油類%' THEN 400040005
        WHEN law LIKE '%消防法%' AND regulation2 LIKE '%第2石油類%' THEN 400040006
        WHEN law LIKE '%消防法%' AND regulation2 LIKE '%第3石油類%' THEN 400040007
        WHEN law LIKE '%消防法%' AND regulation2 LIKE '%第4石油類%' THEN 400040008
        WHEN law LIKE '%消防法%' AND regulation2 LIKE '%動植物油類%' THEN 400040009
    ELSE 0 END,        
    regulation4_id = CASE
        WHEN law LIKE '%消防法%' AND regulation2 LIKE '%非水溶性%' THEN 500040000
        WHEN law LIKE '%消防法%' AND regulation2 LIKE '%水溶性%' THEN 500040001
    ELSE 0 END, 
    regulation5_id = 0;
               """)
    pass


def downgrade():
    op.drop_column("sds_section15", "law_id")
    op.drop_column("sds_section15", "regulation1_id")
    op.drop_column("sds_section15", "regulation2_id")
    op.drop_column("sds_section15", "regulation3_id")
    op.drop_column("sds_section15", "regulation4_id")
    op.drop_column("sds_section15", "regulation5_id")
    pass
