"""add_index_sds_created_at

Revision ID: d005de1c6a8c
Revises: d382b3363440
Create Date: 2023-02-09 14:47:54.831864

"""
from alembic import op


# revision identifiers, used by Alembic.
revision = "d005de1c6a8c"
down_revision = "d382b3363440"
branch_labels = None
depends_on = None


def upgrade():
    op.create_index(
        op.f("idx_sds_created_at"), "sds", ["created_at"], unique=False,
    )
    op.create_index(
        op.f("idx_sds_product_created_at"), "sds_product", ["created_at"], unique=False,
    )
    op.create_index(
        op.f("idx_sds_section1_importer_created_at"),
        "sds_section1_importer",
        ["created_at"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section1_manufacturer_created_at"),
        "sds_section1_manufacturer",
        ["created_at"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section2_ghs_created_at"),
        "sds_section2_ghs",
        ["created_at"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section2_label_created_at"),
        "sds_section2_label",
        ["created_at"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section2_ghs_toxicity_single_exposure_created_at"),
        "sds_section2_ghs_toxicity_single_exposure",
        ["created_at"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section2_ghs_toxicity_repeated_exposure_created_at"),
        "sds_section2_ghs_toxicity_repeated_exposure",
        ["created_at"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section2_ghs_reproductive_toxicity_created_at"),
        "sds_section2_ghs_reproductive_toxicity",
        ["created_at"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section3_created_at"),
        "sds_section3",
        ["created_at"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section3_cas_created_at"),
        "sds_section3_cas",
        ["created_at"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section9_created_at"),
        "sds_section9",
        ["created_at"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section14_created_at"),
        "sds_section14",
        ["created_at"],
        unique=False,
    )
    pass


def downgrade():
    op.drop_index(
        op.f("idx_sds_created_at"), table_name="sds",
    )
    op.drop_index(
        op.f("idx_sds_product_created_at"), table_name="sds_product",
    )
    op.drop_index(
        op.f("idx_sds_section1_importer_created_at"),
        table_name="sds_section1_importer",
    )
    op.drop_index(
        op.f("idx_sds_section1_manufacturer_created_at"),
        table_name="sds_section1_manufacturer",
    )
    op.drop_index(
        op.f("idx_sds_section2_ghs_created_at"), table_name="sds_section2_ghs",
    )
    op.drop_index(
        op.f("idx_sds_section2_label_created_at"), table_name="sds_section2_label",
    )
    op.drop_index(
        op.f("idx_sds_section2_ghs_toxicity_single_exposure_created_at"),
        table_name="sds_section2_ghs_toxicity_single_exposure",
    )
    op.drop_index(
        op.f("idx_sds_section2_ghs_toxicity_repeated_exposure_created_at"),
        table_name="sds_section2_ghs_toxicity_repeated_exposure",
    )
    op.drop_index(
        op.f("idx_sds_section2_ghs_reproductive_toxicity_created_at"),
        table_name="sds_section2_ghs_reproductive_toxicity",
    )
    op.drop_index(
        op.f("idx_sds_section3_created_at"), table_name="sds_section3",
    )
    op.drop_index(
        op.f("idx_sds_section3_cas_created_at"), table_name="sds_section3_cas",
    )
    op.drop_index(
        op.f("idx_sds_section9_created_at"), table_name="sds_section9",
    )
    op.drop_index(
        op.f("idx_sds_section14_created_at"), table_name="sds_section14",
    )
    pass
