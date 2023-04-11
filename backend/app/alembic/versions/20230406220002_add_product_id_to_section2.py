"""add_product_id_to_section2

Revision ID: b240a29ac986
Revises: 1647cd4b337e
Create Date: 2023-04-03 22:00:02.714059

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "b240a29ac986"
down_revision = "1647cd4b337e"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds_section2_label",
        sa.Column("sds_product_id", sa.Integer(), sa.ForeignKey("sds_product.id"),),
    )
    op.create_unique_constraint(
        "unique_sds_section2_label_sds_id_sds_product_id",
        "sds_section2_label",
        ["sds_id", "sds_product_id"],
    )
    op.execute(
        "UPDATE sds_section2_label SET sds_product_id = sds_product.id FROM sds_product WHERE sds_section2_label.sds_id = sds_product.sds_id;"  # noqa
    )
    op.execute(
        """
        INSERT INTO sds_section2_label(sds_id, sds_product_id, bomb, fire, fire_circle, gas, toxic, corrosion, exclamation, health, environment, signal_words)
        SELECT sds_section2_label.sds_id, sds_product.id, bomb, fire, fire_circle, gas, toxic, corrosion, exclamation, health, environment, signal_words
        FROM sds_section2_label
        INNER JOIN sds_product ON sds_product.sds_id = sds_section2_label.sds_id
        WHERE sds_section2_label.sds_id in (SELECT sds_id FROM sds_product GROUP BY sds_id)
        ON CONFLICT (sds_id, sds_product_id)
        DO NOTHING;
        """  # noqa
    )
    op.execute(
        """
        DELETE FROM sds_section2_label WHERE sds_product_id IS NULL;
        """  # noqa
    )
    pass


def downgrade():
    op.execute(
        "SELECT * FROM sds_section2_label WHERE sds_id in (SELECT sds_id FROM sds_section2_label GROUP BY sds_id HAVING COUNT(sds_id)>1);"  # noqa
    )
    op.drop_constraint(
        "unique_sds_section2_label_sds_id_sds_product_id", "sds_section2_label"
    )
    op.drop_column("sds_section2_label", "sds_product_id")
    pass
