"""add_sds_product_id_to_ghs

Revision ID: 2802e1ab3b38
Revises: f11a2fb81489
Create Date: 2023-04-10 13:45:35.359978

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "2802e1ab3b38"
down_revision = "f11a2fb81489"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds_section2_ghs_reproductive_toxicity",
        sa.Column("sds_product_id", sa.Integer(), sa.ForeignKey("sds_product.id"),),
    )
    op.execute(
        "UPDATE sds_section2_ghs_reproductive_toxicity SET sds_product_id = sds_product.id FROM sds_product WHERE sds_section2_ghs_reproductive_toxicity.sds_id = sds_product.sds_id;"  # noqa
    )
    op.create_unique_constraint(
        "unique_sds_section2_ghs_sds_id_sds_product_id_text",
        "sds_section2_ghs_reproductive_toxicity",
        ["sds_id", "sds_product_id", "text"],
    )
    op.execute(
        """
        INSERT INTO sds_section2_ghs_reproductive_toxicity(sds_id, sds_product_id, text) 
        SELECT sds_section2_ghs_reproductive_toxicity.sds_id, sds_product.id, text
        FROM sds_section2_ghs_reproductive_toxicity 
        INNER JOIN sds_product ON sds_product.sds_id = sds_section2_ghs_reproductive_toxicity.sds_id 
        WHERE sds_section2_ghs_reproductive_toxicity.sds_id in (SELECT sds_id FROM sds_product GROUP BY sds_id)
        ON CONFLICT (sds_id, sds_product_id, text) 
        DO NOTHING;
        """  # noqa
    )
    op.drop_constraint(
        "unique_sds_section2_ghs_sds_id_sds_product_id_text",
        "sds_section2_ghs_reproductive_toxicity",
    )

    # sds_section2_ghs_toxicity_repeated_exposure
    op.add_column(
        "sds_section2_ghs_toxicity_repeated_exposure",
        sa.Column("sds_product_id", sa.Integer(), sa.ForeignKey("sds_product.id"),),
    )
    op.execute(
        "UPDATE sds_section2_ghs_toxicity_repeated_exposure SET sds_product_id = sds_product.id FROM sds_product WHERE sds_section2_ghs_toxicity_repeated_exposure.sds_id = sds_product.sds_id;"  # noqa
    )
    op.create_unique_constraint(
        "unique_sds_section2_ghs_sds_id_sds_product_id_text",
        "sds_section2_ghs_toxicity_repeated_exposure",
        ["sds_id", "sds_product_id", "text"],
    )
    op.execute(
        """
        INSERT INTO sds_section2_ghs_toxicity_repeated_exposure(sds_id, sds_product_id, text) 
        SELECT sds_section2_ghs_toxicity_repeated_exposure.sds_id, sds_product.id, text
        FROM sds_section2_ghs_toxicity_repeated_exposure 
        INNER JOIN sds_product ON sds_product.sds_id = sds_section2_ghs_toxicity_repeated_exposure.sds_id 
        WHERE sds_section2_ghs_toxicity_repeated_exposure.sds_id in (SELECT sds_id FROM sds_product GROUP BY sds_id)
        ON CONFLICT (sds_id, sds_product_id, text) 
        DO NOTHING;
        """  # noqa
    )
    op.drop_constraint(
        "unique_sds_section2_ghs_sds_id_sds_product_id_text",
        "sds_section2_ghs_toxicity_repeated_exposure",
    )

    # sds_section2_ghs_toxicity_single_exposure
    op.add_column(
        "sds_section2_ghs_toxicity_single_exposure",
        sa.Column("sds_product_id", sa.Integer(), sa.ForeignKey("sds_product.id"),),
    )
    op.execute(
        "UPDATE sds_section2_ghs_toxicity_single_exposure SET sds_product_id = sds_product.id FROM sds_product WHERE sds_section2_ghs_toxicity_single_exposure.sds_id = sds_product.sds_id;"  # noqa
    )
    op.create_unique_constraint(
        "unique_sds_section2_ghs_sds_id_sds_product_id_text",
        "sds_section2_ghs_toxicity_single_exposure",
        ["sds_id", "sds_product_id", "text"],
    )
    op.execute(
        """
        INSERT INTO sds_section2_ghs_toxicity_single_exposure(sds_id, sds_product_id, text) 
        SELECT sds_section2_ghs_toxicity_single_exposure.sds_id, sds_product.id, text
        FROM sds_section2_ghs_toxicity_single_exposure 
        INNER JOIN sds_product ON sds_product.sds_id = sds_section2_ghs_toxicity_single_exposure.sds_id 
        WHERE sds_section2_ghs_toxicity_single_exposure.sds_id in (SELECT sds_id FROM sds_product GROUP BY sds_id)
        ON CONFLICT (sds_id, sds_product_id, text) 
        DO NOTHING;
        """  # noqa
    )
    op.drop_constraint(
        "unique_sds_section2_ghs_sds_id_sds_product_id_text",
        "sds_section2_ghs_toxicity_single_exposure",
    )
    pass


def downgrade():
    op.drop_column("sds_section2_ghs_reproductive_toxicity", "sds_product_id")
    op.drop_column("sds_section2_ghs_toxicity_single_exposure", "sds_product_id")
    op.drop_column("sds_section2_ghs_toxicity_repeated_exposure", "sds_product_id")

    pass
