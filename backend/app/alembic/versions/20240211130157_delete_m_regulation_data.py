"""delete_m_regulation_data

Revision ID: 84e5875fe37d
Revises: 998358b87941
Create Date: 2024-02-11 13:01:57.937540

"""
from alembic import op


# revision identifiers, used by Alembic.
revision = '84e5875fe37d'
down_revision = '998358b87941'
branch_labels = None
depends_on = None


def upgrade():
    op.execute("UPDATE m_regulation SET name = '第１号　火薬類 ; Class. 1 Explosives' WHERE id = 200130000")  # noqa E501
    op.execute("UPDATE m_regulation SET name = '第２号　高圧ガス（引火性ガス、毒性ガス、その他のガス） ; Class. 2 High pressure gases (flammable gases, toxic gases, other gases)' WHERE id = 200130001")  # noqa E501
    op.execute("UPDATE m_regulation SET name = '第３号　引火性液体 ; Class. 3 Inflammable liquids' WHERE id = 200130002")  # noqa E501
    op.execute("UPDATE m_regulation SET name = '第４号　可燃性物質類（可燃性物質、自然発火性物質、水反応可燃性物質） ; Class. 4 Combustible substances (combustible substances, spontaneous combustible substances, water-reactive combustible substances)' WHERE id = 200130003")  # noqa E501
    op.execute("UPDATE m_regulation SET name = '第５号　酸化性物質類（酸化性物質、有機過酸化物） ; Class. 5 Oxidizing substances (oxidizing substances, organic peroxides)' WHERE id = 200130004")  # noqa E501
    op.execute("UPDATE m_regulation SET name = '第６号　毒物類（毒物、病毒を移しやすい物質） ; Class. 6 PoisoClassus substances (poisoClassus substances, substances that can easily transfer disease or poison)' WHERE id = 200130005")  # noqa E501
    op.execute("UPDATE m_regulation SET name = '第７号　放射性物質等 ; Class. 7 Radioactive substances, etc.' WHERE id = 200130006")  # noqa E501
    op.execute("UPDATE m_regulation SET name = '第８号　腐食性物質 ; Class. 8 Corrosive substances' WHERE id = 200130007")  # noqa E501
    op.execute("UPDATE m_regulation SET name = '第９号　その他の有害物件 ; Class. 9 Other harmful substances' WHERE id = 200130008")  # noqa E501
    op.execute("UPDATE m_regulation SET name = '第１０号　凶器 ; Class. 10 Weapons' WHERE id = 200130009")  # noqa E501

    op.execute("UPDATE sds_section15 SET regulation1_id = 200130003 WHERE law_id = 100130000 AND regulation1_id = 200130000;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130000 WHERE law_id = 100130000 AND regulation1_id = 200130001;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130001 WHERE law_id = 100130000 AND regulation1_id = 200130002;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130002 WHERE law_id = 100130000 AND regulation1_id = 200130003;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130003 WHERE law_id = 100130000 AND regulation1_id = 200130004;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130004 WHERE law_id = 100130000 AND regulation1_id = 200130005;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130005 WHERE law_id = 100130000 AND regulation1_id = 200130006;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130005 WHERE law_id = 100130000 AND regulation1_id = 200130007;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130006 WHERE law_id = 100130000 AND regulation1_id = 200130008;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130007 WHERE law_id = 100130000 AND regulation1_id = 200130009;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130008 WHERE law_id = 100130000 AND regulation1_id = 200130010;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130009 WHERE law_id = 100130000 AND regulation1_id = 200130011;")  # noqa E501

    op.execute("DELETE FROM m_regulation WHERE id = 200130010")  # noqa E501
    op.execute("DELETE FROM m_regulation WHERE id = 200130011")  # noqa E501


def downgrade():
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200130011, '第１０号　凶器 ; Class. 10 Weapons')")  # noqa E501
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200130010, '第９号　その他の有害物件 ; Class. 9 Other harmful substances')")  # noqa E501


    op.execute("UPDATE sds_section15 SET regulation1_id = 200130011 WHERE law_id = 100130000 AND regulation1_id = 200130009;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130010 WHERE law_id = 100130000 AND regulation1_id = 200130008;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130009 WHERE law_id = 100130000 AND regulation1_id = 200130007;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130008 WHERE law_id = 100130000 AND regulation1_id = 200130006;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130007 WHERE law_id = 100130000 AND regulation1_id = 200130005;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130006 WHERE law_id = 100130000 AND regulation1_id = 200130005;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130005 WHERE law_id = 100130000 AND regulation1_id = 200130004;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130004 WHERE law_id = 100130000 AND regulation1_id = 200130003;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130003 WHERE law_id = 100130000 AND regulation1_id = 200130002;")  # noqa E501
    op.execute("UPDATE sds_section15 SET regulation1_id = 200130002 WHERE law_id = 100130000 AND regulation1_id = 200130001;")  # noqa E501

    op.execute("UPDATE m_regulation SET name = '第８号　腐食性物質 ; Class. 8 Corrosive substances' WHERE id = 200130009")  # noqa E501
    op.execute("UPDATE m_regulation SET name = '第７号　放射性物質等 ; Class. 7 Radioactive substances, etc.' WHERE id = 200130008")  # noqa E501
    op.execute("UPDATE m_regulation SET name = '第６号　毒物類（毒物、病毒を移しやすい物質） ; Class. 6 PoisoClassus substances (poisoClassus substances, substances that can easily transfer disease or poison)' WHERE id = 200130007")  # noqa E501
    op.execute("UPDATE m_regulation SET name = '第６号　毒物類（毒物、病毒を移しやすい物質） ; Class. 6 PoisoClassus substances (poisoClassus substances, substances that can easily transfer disease or poison)' WHERE id = 200130006")  # noqa E501
    op.execute("UPDATE m_regulation SET name = '第５号　酸化性物質類（酸化性物質、有機過酸化物） ; Class. 5 Oxidizing substances (oxidizing substances, organic peroxides)' WHERE id = 200130005")  # noqa E501
    op.execute("UPDATE m_regulation SET name = '第４号　可燃性物質類（可燃性物質、自然発火性物質、水反応可燃性物質） ; Class. 4 Combustible substances (combustible substances, spontaneous combustible substances, water-reactive combustible substances)' WHERE id = 200130004")  # noqa E501
    op.execute("UPDATE m_regulation SET name = '第３号　引火性液体 ; Class. 3 Inflammable liquids' WHERE id = 200130003")  # noqa E501
    op.execute("UPDATE m_regulation SET name = '第２号　高圧ガス（引火性ガス、毒性ガス、その他のガス） ; Class. 2 High pressure gases (flammable gases, toxic gases, other gases)' WHERE id = 200130002")  # noqa E501
    op.execute("UPDATE m_regulation SET name = '第１号　火薬類 ; Class. 1 Explosives' WHERE id = 200130001")  # noqa E501
    op.execute("UPDATE m_regulation SET name = '第３号　引火性液体 ; Class. 3 Inflammable liquids' WHERE id = 200130000")  # noqa E501