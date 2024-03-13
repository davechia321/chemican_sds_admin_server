"""

Revision ID: 9d649d6d9022
Revises: 4326b883bc71
Create Date: 2024-03-13 09:04:09.767275

"""
from alembic import op


# revision identifiers, used by Alembic.
revision = '9d649d6d9022'
down_revision = '4326b883bc71'
branch_labels = None
depends_on = None


def upgrade():
    op.execute("""
    DELETE FROM sds_section15 WHERE law_id = 100040000 AND regulation1_id = 200040013;
    """)
    
    op.execute("""
    DELETE FROM m_regulation WHERE id = 200040013;
    """)
    pass


def downgrade():
    op.execute("""
    INSERT INTO m_regulation (id, name, created_at, updated_at, law_id)
    VALUES (200040013, '非危険物 ; Non-Hazardous Material', '2023-11-30 15:26:38.265044', '2023-11-30 15:26:38.265044', 100040000);
    """)
    pass
