"""change_m_sds_section2_ghs_cateory

Revision ID: d509c9aa6471
Revises: 7d427647e573
Create Date: 2024-01-30 12:42:07.531151

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'd509c9aa6471'
down_revision = '7d427647e573'
branch_labels = None
depends_on = None


def upgrade():
    op.execute(
        """
        UPDATE sds_section2 SET category_id = 2029022 WHERE category_id = 2029021;
        """  # noqa: E501
    )
    op.execute(
        """
        UPDATE m_sds_section2_ghs_category SET name = '追加区分 ; Additional Category' WHERE id = 2029020;
        """  # noqa: E501
    )
    op.execute(
        """
        UPDATE m_sds_section2_ghs_category SET name = '追加区分に該当しない; Not classified as Additional Category' WHERE id = 2029021;
        """  # noqa: E501
    )
    op.execute("DELETE FROM m_sds_section2_ghs_category WHERE id=2029022;")
    pass


def downgrade():
    op.execute(
        """
        UPDATE m_sds_section2_ghs_category SET name = '追加区分に該当 ; Additional Category' WHERE id = 2029020;
        """  # noqa: E501
    )
    op.execute(
        """
        UPDATE m_sds_section2_ghs_category SET name = '追加区分に該当なし ; Not Additional Category' WHERE id = 2029021;
        """  # noqa: E501
    )
    op.execute(
        """
        INSERT INTO m_sds_section2_ghs_category (id, name, created_at, updated_at)
        VALUES (2029022, '追加区分に分類できない・該当データなし ; Additional Category Classification not possible (No data)', '2024-01-01 00:00:00', '2024-01-01 00:00:00');
        """  # noqa: E501
    )
    pass
