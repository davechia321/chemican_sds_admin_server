"""add_index_sds_sds_product_id

Revision ID: 92b3b1a31d76
Revises: d005de1c6a8c
Create Date: 2023-02-09 15:05:13.485526

"""
from alembic import op


# revision identifiers, used by Alembic.
revision = "92b3b1a31d76"
down_revision = "d005de1c6a8c"
branch_labels = None
depends_on = None


def upgrade():
    op.create_index(
        op.f("idx_sds_section1_importer_sds_product_id"),
        "sds_section1_importer",
        ["sds_product_id"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section1_manufacturer_sds_product_id"),
        "sds_section1_manufacturer",
        ["sds_product_id"],
        unique=False,
    )
    pass


def downgrade():
    op.drop_index(
        op.f("idx_sds_section1_manufacturer_sds_product_id"),
        table_name="sds_section1_manufacturer",
    )
    op.drop_index(
        op.f("idx_sds_section1_importer_sds_product_id"),
        table_name="sds_section1_importer",
    )
    pass
