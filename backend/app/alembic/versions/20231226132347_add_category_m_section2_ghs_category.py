"""add_category_m_section2_ghs_category

Revision ID: 65ddefb3f57b
Revises: f54584cbc65e
Create Date: 2023-12-26 13:23:47.151679

"""
from alembic import op


# revision identifiers, used by Alembic.
revision = '65ddefb3f57b'
down_revision = 'f54584cbc65e'
branch_labels = None
depends_on = None


def upgrade():
    op.execute(
        """
        UPDATE m_sds_section2_ghs_category SET name = '追加区分に該当 ; Additional Category' WHERE id = 2029020;
        """  # noqa: E501
    )
    op.execute(
        """
        INSERT INTO m_sds_section2_ghs_category (id, name, created_at, updated_at)
        VALUES (2029021, '追加区分に該当なし ; Not Additional Category', '2024-01-01 00:00:00', '2024-01-01 00:00:00');
        """  # noqa: E501
    )
    op.execute(
        """
        INSERT INTO m_sds_section2_ghs_category (id, name, created_at, updated_at)
        VALUES (2029022, '追加区分に分類できない・該当データなし ; Additional Category Classification not possible (No data)', '2024-01-01 00:00:00', '2024-01-01 00:00:00');
        """  # noqa: E501
    )
    pass


def downgrade():
    op.execute("DELETE FROM m_sds_section2_ghs_category WHERE id=2029022;")
    op.execute("DELETE FROM m_sds_section2_ghs_category WHERE id=2029021;")
    op.execute(
        """
        UPDATE m_sds_section2_ghs_category SET name = '追加区分 ; Additional Category' WHERE id = 2029020;
        """  # noqa: E501
    )
    pass
