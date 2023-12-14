"""add_category_m_section2_ghs_category

Revision ID: f54584cbc65e
Revises: f06041292821
Create Date: 2023-12-14 09:34:32.666018

"""
from alembic import op


# revision identifiers, used by Alembic.
revision = 'f54584cbc65e'
down_revision = 'f06041292821'
branch_labels = None
depends_on = None


def upgrade():
    op.execute(
        """
        INSERT INTO m_sds_section2_ghs_category (id, name, created_at, updated_at)
        VALUES (2029020, '追加区分 ; Additional Category', '2022-09-01 00:00:00', '2022-09-01 00:00:00');
        """  # noqa: E501
    )
    op.execute(
        """
        UPDATE sds_section2 SET category_id = 2029020 WHERE item_id = 1029000 AND category_id = 0 AND sds_section2_ghs_text LIKE '%追加%';
        """  # noqa: E501
    )
    pass


def downgrade():
    op.execute(
        """
        UPDATE sds_section2 SET category_id 0 WHERE item_id = 1029000 AND category_id = 2029020;
        """  # noqa: E501
    )
    op.execute("DELETE FROM m_sds_section2_ghs_category WHERE id=2029020;")
    pass
