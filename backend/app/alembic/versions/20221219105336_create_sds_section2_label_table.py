"""create_sds_section2_label_table

Revision ID: 36351b51d827
Revises: 8997a8c2c5a0
Create Date: 2022-12-17 11:48:26.642827

"""
from sqlalchemy.sql.functions import current_timestamp

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "36351b51d827"
down_revision = "8997a8c2c5a0"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "sds_section2_label",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column("bomb", sa.Boolean, nullable=False, server_default="False"),
        sa.Column("fire", sa.Boolean, nullable=False, server_default="False"),
        sa.Column("fire_circle", sa.Boolean, nullable=False, server_default="False"),
        sa.Column("gas", sa.Boolean, nullable=False, server_default="False"),
        sa.Column("toxic", sa.Boolean, nullable=False, server_default="False"),
        sa.Column("corrosion", sa.Boolean, nullable=False, server_default="False"),
        sa.Column("exclamation", sa.Boolean, nullable=False, server_default="False"),
        sa.Column("health", sa.Boolean, nullable=False, server_default="False"),
        sa.Column("environment", sa.Boolean, nullable=False, server_default="False"),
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
            onupdate=current_timestamp(),
            server_default=current_timestamp(),
        ),
        sa.Column(
            "deleted_at",
            sa.DateTime(),
            nullable=True,
            server_default=None,
        ),
        sa.ForeignKeyConstraint(["sds_id"], ["sds.uuid"]),
        sa.PrimaryKeyConstraint("id"),
    )

    pass


def downgrade():
    op.drop_table("sds_section2_label")
    pass
