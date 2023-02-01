"""add_index_sds_related_table

Revision ID: 892dc248f8e7
Revises: c869ed071b98
Create Date: 2023-02-01 11:04:17.492930

"""
from alembic import op


# revision identifiers, used by Alembic.
revision = "892dc248f8e7"
down_revision = "c869ed071b98"
branch_labels = None
depends_on = None


def upgrade():
    op.create_index(
        op.f("idx_sds_product_sds_id"), "sds_product", ["sds_id"], unique=False,
    )
    op.create_index(
        op.f("idx_sds_product_name"), "sds_product", ["name"], unique=False,
    )
    op.create_index(
        op.f("idx_sds_section1_importer_sds_id"),
        "sds_section1_importer",
        ["sds_id"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section1_manufacturer_sds_id"),
        "sds_section1_manufacturer",
        ["sds_id"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section2_ghs_sds_id"),
        "sds_section2_ghs",
        ["sds_id"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section2_label_sds_id"),
        "sds_section2_label",
        ["sds_id"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section2_ghs_reproductive_toxicity_sds_id"),
        "sds_section2_ghs_reproductive_toxicity",
        ["sds_id"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section2_ghs_toxicity_repeated_exposure_sds_id"),
        "sds_section2_ghs_toxicity_repeated_exposure",
        ["sds_id"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section2_ghs_toxicity_single_exposure_sds_id"),
        "sds_section2_ghs_toxicity_single_exposure",
        ["sds_id"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section3_sds_id"), "sds_section3", ["sds_id"], unique=False,
    )
    op.create_index(
        op.f("idx_sds_section3_sds_product_id"),
        "sds_section3",
        ["sds_product_id"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section3_material_name"),
        "sds_section3",
        ["material_name"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section3_cas_sds_id"),
        "sds_section3_cas",
        ["sds_id"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section3_cas_sds_section3_id"),
        "sds_section3_cas",
        ["sds_section3_id"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section3_cas_number"),
        "sds_section3_cas",
        ["cas_number"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section9_sds_id"), "sds_section9", ["sds_id"], unique=False,
    )
    op.create_index(
        op.f("idx_sds_section9_sds_product_id"),
        "sds_section9",
        ["sds_product_id"],
        unique=False,
    )
    op.create_index(
        op.f("idx_sds_section14_sds_id"), "sds_section14", ["sds_id"], unique=False,
    )
    op.create_index(
        op.f("idx_assistant_log_sds_id"), "assistant_log", ["sds_id"], unique=False,
    )
    pass


def downgrade():
    op.drop_index(
        op.f("idx_sds_product_sds_id"), table_name="sds_product",
    )
    op.drop_index(
        op.f("idx_sds_product_name"), table_name="sds_product",
    )
    op.drop_index(
        op.f("idx_sds_section1_importer_sds_id"), table_name="sds_section1_importer",
    )
    op.drop_index(
        op.f("idx_sds_section1_manufacturer_sds_id"),
        table_name="sds_section1_manufacturer",
    )
    op.drop_index(
        op.f("idx_sds_section2_ghs_sds_id"), table_name="sds_section2_ghs",
    )
    op.drop_index(
        op.f("idx_sds_section2_label_sds_id"), table_name="sds_section2_label",
    )
    op.drop_index(
        op.f("idx_sds_section2_ghs_reproductive_toxicity_sds_id"),
        table_name="sds_section2_ghs_reproductive_toxicity",
    )
    op.drop_index(
        op.f("idx_sds_section2_ghs_toxicity_repeated_exposure_sds_id"),
        table_name="sds_section2_ghs_toxicity_repeated_exposure",
    )
    op.drop_index(
        op.f("idx_sds_section2_ghs_toxicity_single_exposure_sds_id"),
        table_name="sds_section2_ghs_toxicity_single_exposure",
    )
    op.drop_index(
        op.f("idx_sds_section3_sds_id"), table_name="sds_section3",
    )
    op.drop_index(
        op.f("idx_sds_section3_sds_product_id"), table_name="sds_section3",
    )
    op.drop_index(
        op.f("idx_sds_section3_material_name"), table_name="sds_section3",
    )
    op.drop_index(
        op.f("idx_sds_section3_cas_sds_id"), table_name="sds_section3_cas",
    )
    op.drop_index(
        op.f("idx_sds_section3_cas_sds_section3_id"), table_name="sds_section3_cas",
    )
    op.drop_index(
        op.f("idx_sds_section3_cas_number"), table_name="sds_section3_cas",
    )
    op.drop_index(
        op.f("idx_sds_section9_sds_id"), table_name="sds_section9",
    )
    op.drop_index(
        op.f("idx_sds_section9_sds_product_id"), table_name="sds_section9",
    )
    op.drop_index(
        op.f("idx_sds_section14_sds_id"), table_name="sds_section14",
    )
    op.drop_index(
        op.f("idx_assistant_log_sds_id"), table_name="assistant_log",
    )
    pass
