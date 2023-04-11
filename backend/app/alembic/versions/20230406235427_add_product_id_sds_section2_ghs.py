"""add_product_id_sds_section2_ghs

Revision ID: f11a2fb81489
Revises: b240a29ac986
Create Date: 2023-04-04 23:54:27.258140

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "f11a2fb81489"
down_revision = "b240a29ac986"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column(
        "sds_section2_ghs",
        sa.Column("sds_product_id", sa.Integer(), sa.ForeignKey("sds_product.id"),),
    )
    op.execute(
        "UPDATE sds_section2_ghs SET sds_product_id = sds_product.id FROM sds_product WHERE sds_section2_ghs.sds_id = sds_product.sds_id;"  # noqa
    )
    op.create_unique_constraint(
        "unique_sds_section2_ghs_sds_id_sds_product_id",
        "sds_section2_ghs",
        ["sds_id", "sds_product_id"],
    )
    op.execute(
        """
        INSERT INTO sds_section2_ghs(sds_id, sds_product_id, explosives, flammable_gases, aerosols, oxidizing_gases, gases_under_pressure, flammable_liquids, flammable_solids, self_reactive, pyrophoric_liquids, pyrophoric_solids, self_heating, substances_and_mixtures, oxidizing_liquids, oxidizing_solids, organic_peroxides, corrosive_to_metals, desensitized_explosives, acute_toxicity_oral, acute_toxicity_dermal, acute_toxicity_inhalation_gases, acute_toxicity_inhalation_vapours, acute_toxicity_inhalation_dusts, acute_toxicity_inhalation_mists, skin_corrosion_irritation, serious_eye_damage_irritation, respiratory_sensitization, skin_sensitization, germ_cell_mutagenicity, carcinogenicity, aspiration_hazard, hazardous_to_the_aquatic_environment_acute, hazardous_to_the_aquatic_environment_long_term, hazardous_to_the_ozone_layer) 
        SELECT sds_section2_ghs.sds_id, sds_product.id, explosives, flammable_gases, aerosols, oxidizing_gases, gases_under_pressure, flammable_liquids, flammable_solids, self_reactive, pyrophoric_liquids, pyrophoric_solids, self_heating, substances_and_mixtures, oxidizing_liquids, oxidizing_solids, organic_peroxides, corrosive_to_metals, desensitized_explosives, acute_toxicity_oral, acute_toxicity_dermal, acute_toxicity_inhalation_gases, acute_toxicity_inhalation_vapours, acute_toxicity_inhalation_dusts, acute_toxicity_inhalation_mists, skin_corrosion_irritation, serious_eye_damage_irritation, respiratory_sensitization, skin_sensitization, germ_cell_mutagenicity, carcinogenicity, aspiration_hazard, hazardous_to_the_aquatic_environment_acute, hazardous_to_the_aquatic_environment_long_term, hazardous_to_the_ozone_layer
        FROM sds_section2_ghs 
        INNER JOIN sds_product ON sds_product.sds_id = sds_section2_ghs.sds_id 
        WHERE sds_section2_ghs.sds_id in (SELECT sds_id FROM sds_product GROUP BY sds_id)
        ON CONFLICT (sds_id, sds_product_id) 
        DO NOTHING;
        ;"""  # noqa
    )
    op.execute(
        """
        DELETE FROM sds_section2_ghs WHERE sds_product_id IS NULL;
        """  # noqa
    )
    pass


def downgrade():
    op.execute(
        "SELECT * FROM sds_section2_ghs WHERE sds_id in (SELECT sds_id FROM sds_section2_ghs GROUP BY sds_id HAVING COUNT(sds_id)>1);"  # noqa
    )
    op.drop_constraint(
        "unique_sds_section2_ghs_sds_id_sds_product_id", "sds_section2_ghs"
    )
    op.drop_column("sds_section2_ghs", "sds_product_id")
    pass
