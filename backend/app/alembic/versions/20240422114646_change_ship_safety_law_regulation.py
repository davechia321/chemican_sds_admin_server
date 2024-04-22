"""change_ship_safety_law_regulation

Revision ID: b180b4bf04d6
Revises: 5b76785d186d
Create Date: 2024-04-22 11:46:46.332818

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'b180b4bf04d6'
down_revision = '5b76785d186d'
branch_labels = None
depends_on = None


def upgrade():
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200120000, '火薬類 ; Explosives');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200120001, '高圧ガス ; High-pressure gases');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200120002, '引火性液体類 ; Inflammable liquids');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200120003, '可燃性物質類 ; Flammable substances');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200120004, '酸化性物質類 ; Oxidizing Substances');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200120005, '毒物類 ; Poisons');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200120006, '放射性物質等 ; Radioactive substances');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200120007, '腐食性物質 ; Corrosive substances');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200120008, '有害性物質 ; Toxic substances');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200120009, '危険物船舶運送及び貯蔵規則（危規則）; Regulations for the Carriage and Storage of Dangerous Goods in Ship');")

    op.execute("UPDATE sds_section15 SET law_id = 100120000, regulation1_id = 200120000 WHERE law_id = 100110000 AND regulation1_id = 200110001;")
    op.execute("UPDATE sds_section15 SET law_id = 100120000, regulation1_id = 200120001 WHERE law_id = 100110000 AND regulation1_id = 200110002;")
    op.execute("UPDATE sds_section15 SET law_id = 100120000, regulation1_id = 200120002 WHERE law_id = 100110000 AND regulation1_id = 200110003;")
    op.execute("UPDATE sds_section15 SET law_id = 100120000, regulation1_id = 200120003 WHERE law_id = 100110000 AND regulation1_id = 200110004;")
    op.execute("UPDATE sds_section15 SET law_id = 100120000, regulation1_id = 200120004 WHERE law_id = 100110000 AND regulation1_id = 200110005;")
    op.execute("UPDATE sds_section15 SET law_id = 100120000, regulation1_id = 200120005 WHERE law_id = 100110000 AND regulation1_id = 200110006;")
    op.execute("UPDATE sds_section15 SET law_id = 100120000, regulation1_id = 200120006 WHERE law_id = 100110000 AND regulation1_id = 200110007;")
    op.execute("UPDATE sds_section15 SET law_id = 100120000, regulation1_id = 200120007 WHERE law_id = 100110000 AND regulation1_id = 200110008;")
    op.execute("UPDATE sds_section15 SET law_id = 100120000, regulation1_id = 200120008 WHERE law_id = 100110000 AND regulation1_id = 200110009;")
    op.execute("UPDATE sds_section15 SET law_id = 100120000, regulation1_id = 200120009 WHERE law_id = 100110000 AND regulation1_id = 200110010;")
    op.execute("UPDATE sds_section15 SET law_id = 100120000, regulation1_id = 200120009 WHERE law_id = 100120000 AND regulation1_id = 200110010;")

    op.execute("DELETE FROM m_regulation WHERE id = 200110001;")
    op.execute("DELETE FROM m_regulation WHERE id = 200110002;")
    op.execute("DELETE FROM m_regulation WHERE id = 200110003;")
    op.execute("DELETE FROM m_regulation WHERE id = 200110004;")
    op.execute("DELETE FROM m_regulation WHERE id = 200110005;")
    op.execute("DELETE FROM m_regulation WHERE id = 200110006;")
    op.execute("DELETE FROM m_regulation WHERE id = 200110007;")
    op.execute("DELETE FROM m_regulation WHERE id = 200110008;")
    op.execute("DELETE FROM m_regulation WHERE id = 200110009;")
    op.execute("DELETE FROM m_regulation WHERE id = 200110010;")
    pass


def downgrade():
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200110001, '火薬類 ; Explosives');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200110002, '高圧ガス ; High-pressure gases');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200110003, '引火性液体類 ; Inflammable liquids');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200110004, '可燃性物質類 ; Flammable substances');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200110005, '酸化性物質類 ; Oxidizing Substances');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200110006, '毒物類 ; Poisons');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200110007, '放射性物質等 ; Radioactive substances');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200110008, '腐食性物質 ; Corrosive substances');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200110009, '有害性物質 ; Toxic substances');")
    op.execute("INSERT INTO m_regulation (id, name) VALUES (200110010, '危険物船舶運送及び貯蔵規則（危規則）; Regulations for the Carriage and Storage of Dangerous Goods in Ship');")

    op.execute("UPDATE sds_section15 SET law_id = 100110000, regulation1_id = 200110001 WHERE law_id = 100120000 AND regulation1_id = 200120000;")
    op.execute("UPDATE sds_section15 SET law_id = 100110000, regulation1_id = 200110002 WHERE law_id = 100120000 AND regulation1_id = 200120001;")
    op.execute("UPDATE sds_section15 SET law_id = 100110000, regulation1_id = 200110003 WHERE law_id = 100120000 AND regulation1_id = 200120002;")
    op.execute("UPDATE sds_section15 SET law_id = 100110000, regulation1_id = 200110004 WHERE law_id = 100120000 AND regulation1_id = 200120003;")
    op.execute("UPDATE sds_section15 SET law_id = 100110000, regulation1_id = 200110005 WHERE law_id = 100120000 AND regulation1_id = 200120004;")
    op.execute("UPDATE sds_section15 SET law_id = 100110000, regulation1_id = 200110006 WHERE law_id = 100120000 AND regulation1_id = 200120005;")
    op.execute("UPDATE sds_section15 SET law_id = 100110000, regulation1_id = 200110007 WHERE law_id = 100120000 AND regulation1_id = 200120006;")
    op.execute("UPDATE sds_section15 SET law_id = 100110000, regulation1_id = 200110008 WHERE law_id = 100120000 AND regulation1_id = 200120007;")
    op.execute("UPDATE sds_section15 SET law_id = 100110000, regulation1_id = 200110009 WHERE law_id = 100120000 AND regulation1_id = 200120008;")
    op.execute("UPDATE sds_section15 SET law_id = 100110000, regulation1_id = 200110010 WHERE law_id = 100120000 AND regulation1_id = 200120009;")

    op.execute("DELETE FROM m_regulation WHERE id = 200120000;")
    op.execute("DELETE FROM m_regulation WHERE id = 200120001;")
    op.execute("DELETE FROM m_regulation WHERE id = 200120002;")
    op.execute("DELETE FROM m_regulation WHERE id = 200120003;")
    op.execute("DELETE FROM m_regulation WHERE id = 200120004;")
    op.execute("DELETE FROM m_regulation WHERE id = 200120005;")
    op.execute("DELETE FROM m_regulation WHERE id = 200120006;")
    op.execute("DELETE FROM m_regulation WHERE id = 200120007;")
    op.execute("DELETE FROM m_regulation WHERE id = 200120008;")
    op.execute("DELETE FROM m_regulation WHERE id = 200120009;")
    pass
