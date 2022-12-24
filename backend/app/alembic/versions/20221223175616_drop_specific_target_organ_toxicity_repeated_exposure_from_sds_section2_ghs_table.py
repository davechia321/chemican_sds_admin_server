"""drop_specific_target_organ_toxicity_repeated_exposure_from_sds_section2_ghs_table

Revision ID: 8b3ddbaa5aa4
Revises: e8e9cfe4db61
Create Date: 2022-12-23 17:56:16.131431

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "8b3ddbaa5aa4"
down_revision = "e8e9cfe4db61"
branch_labels = None
depends_on = None


def upgrade():
    op.drop_column(
        "sds_section2_ghs", "specific_target_organ_toxicity_repeated_exposure"
    )
    pass


def downgrade():
    op.add_column(
        "sds_section2_ghs",
        sa.Column(
            "specific_target_organ_toxicity_repeated_exposure",
            sa.String(),
            nullable=False,
            server_default="",
        ),
    )
    pass
