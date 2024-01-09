"""delete_toxicity_from_m_sds_section2_ghs_hazard

Revision ID: f48d3bbacc40
Revises: 65ddefb3f57b
Create Date: 2024-01-09 13:41:37.248200

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'f48d3bbacc40'
down_revision = '65ddefb3f57b'
branch_labels = None
depends_on = None


def upgrade():
    op.execute(
        """
        UPDATE sds_section2_hazard SET hazard_id = 3029000 WHERE hazard_id = 3029001;
        """  # noqa: E501
    )
    op.execute(
        """
        UPDATE m_sds_section2_ghs_category SET name = '授乳に対するまたは授乳を介した影響 / 授乳影響 ; Effects on or Through Lactation' WHERE hazard_id = 3029000;
        """  # noqa: E501
    )
    op.execute("DELETE FROM m_sds_section2_ghs_category WHERE id=3029001;")
    pass


def downgrade():
    op.execute(
        """
        INSERT INTO m_sds_section2_ghs_hazard (id, name, created_at, updated_at)
        VALUES (3029001, '授乳影響 ; Lactation Effects', '2024-01-01 00:00:00', '2024-01-01 00:00:00');
        """  # noqa: E501
    )
    op.execute(
        """
        UPDATE m_sds_section2_ghs_category SET name = '授乳に対するまたは授乳を介した影響 ; Effects on or Through Lactation' WHERE hazard_id = 3029000;
        """  # noqa: E501
    )
    pass
