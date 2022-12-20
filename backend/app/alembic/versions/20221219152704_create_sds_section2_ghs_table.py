"""create_sds_section2_ghs_table

Revision ID: cc1610fa9695
Revises: 36351b51d827
Create Date: 2022-12-19 15:27:04.170606

"""
from sqlalchemy.sql.functions import current_timestamp

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "cc1610fa9695"
down_revision = "36351b51d827"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "sds_section2_ghs",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column("explosives", sa.String(), server_default="", nullable=False),
        sa.Column("flammable_gases", sa.String(), server_default="", nullable=False),
        sa.Column("aerosols", sa.String(), server_default="", nullable=False),
        sa.Column("oxidizing_gases", sa.String(), server_default="", nullable=False),
        sa.Column(
            "gases_under_pressure", sa.String(), server_default="", nullable=False
        ),
        sa.Column("flammable_liquids", sa.String(), server_default="", nullable=False),
        sa.Column("flammable_solids", sa.String(), server_default="", nullable=False),
        sa.Column("self_reactive", sa.String(), server_default="", nullable=False),
        sa.Column("pyrophoric_liquids", sa.String(), server_default="", nullable=False),
        sa.Column("pyrophoric_solids", sa.String(), server_default="", nullable=False),
        sa.Column("self_heating", sa.String(), server_default="", nullable=False),
        sa.Column(
            "substances_and_mixtures", sa.String(), server_default="", nullable=False
        ),
        sa.Column("oxidizing_liquids", sa.String(), server_default="", nullable=False),
        sa.Column("oxidizing_solids", sa.String(), server_default="", nullable=False),
        sa.Column("organic_peroxides", sa.String(), server_default="", nullable=False),
        sa.Column(
            "corrosive_to_metals", sa.String(), server_default="", nullable=False
        ),
        sa.Column(
            "desensitized_explosives", sa.String(), server_default="", nullable=False
        ),
        sa.Column(
            "acute_toxicity_oral", sa.String(), server_default="", nullable=False
        ),
        sa.Column(
            "acute_toxicity_dermal", sa.String(), server_default="", nullable=False
        ),
        sa.Column(
            "acute_toxicity_inhalation_gases",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column(
            "acute_toxicity_inhalation_vapours",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column(
            "acute_toxicity_inhalation_dusts",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column(
            "acute_toxicity_inhalation_mists",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column(
            "skin_corrosion_irritation", sa.String(), server_default="", nullable=False
        ),
        sa.Column(
            "serious_eye_damage_irritation",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column(
            "respiratory_sensitization", sa.String(), server_default="", nullable=False
        ),
        sa.Column("skin_sensitization", sa.String(), server_default="", nullable=False),
        sa.Column(
            "germ_cell_mutagenicity", sa.String(), server_default="", nullable=False
        ),
        sa.Column("carcinogenicity", sa.String(), server_default="", nullable=False),
        sa.Column(
            "specific_target_organ_toxicity_repeated_exposure",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column("aspiration_hazard", sa.String(), server_default="", nullable=False),
        sa.Column(
            "hazardous_to_the_aquatic_environment_acute",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column(
            "hazardous_to_the_aquatic_environment_long_term",
            sa.String(),
            server_default="",
            nullable=False,
        ),
        sa.Column(
            "hazardous_to_the_ozone_layer",
            sa.String(),
            server_default="",
            nullable=False,
        ),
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
    op.create_table(
        "sds_section2_ghs_reproductive_toxicity",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column(
            "text",
            sa.String(),
            server_default="",
            nullable=False,
        ),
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
    op.create_table(
        "sds_section2_ghs_toxicity_single_exposure",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column(
            "text",
            sa.String(),
            server_default="",
            nullable=False,
        ),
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
    op.create_table(
        "sds_section2_ghs_toxicity_repeated_exposure",
        sa.Column("id", sa.Integer(), nullable=False, autoincrement=True),
        sa.Column("sds_id", sa.String(45), nullable=False),
        sa.Column(
            "text",
            sa.String(),
            server_default="",
            nullable=False,
        ),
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
    op.drop_table("sds_section2_ghs_toxicity_single_exposure")
    op.drop_table("sds_section2_ghs_toxicity_repeated_exposure")
    op.drop_table("sds_section2_ghs_reproductive_toxicity")
    op.drop_table("sds_section2_ghs")
    pass
