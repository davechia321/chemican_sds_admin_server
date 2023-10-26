from sqlalchemy import Column, DateTime, ForeignKey, Integer, Sequence, String
from sqlalchemy.ext.declarative import declared_attr
from sqlalchemy.orm import relationship
from sqlalchemy.sql.functions import current_timestamp

from app.models.base_model import BaseModel


class SdsSection2Ghs(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section2_ghs"

    id = Column(
        Integer,
        Sequence("sds_section2_ghs_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"))
    explosives = Column("explosives", String(), server_default="", nullable=False)
    flammable_gases = Column(
        "flammable_gases", String(), server_default="", nullable=False
    )
    aerosols = Column("aerosols", String(), server_default="", nullable=False)
    oxidizing_gases = Column(
        "oxidizing_gases", String(), server_default="", nullable=False
    )
    gases_under_pressure = Column(
        "gases_under_pressure", String(), server_default="", nullable=False
    )
    flammable_liquids = Column(
        "flammable_liquids", String(), server_default="", nullable=False
    )
    flammable_solids = Column(
        "flammable_solids", String(), server_default="", nullable=False
    )
    self_reactive = Column("self_reactive", String(), server_default="", nullable=False)
    pyrophoric_liquids = Column(
        "pyrophoric_liquids", String(), server_default="", nullable=False
    )
    pyrophoric_solids = Column(
        "pyrophoric_solids", String(), server_default="", nullable=False
    )
    self_heating = Column("self_heating", String(), server_default="", nullable=False)
    substances_and_mixtures = Column(
        "substances_and_mixtures", String(), server_default="", nullable=False
    )
    oxidizing_liquids = Column(
        "oxidizing_liquids", String(), server_default="", nullable=False
    )
    oxidizing_solids = Column(
        "oxidizing_solids", String(), server_default="", nullable=False
    )
    organic_peroxides = Column(
        "organic_peroxides", String(), server_default="", nullable=False
    )
    corrosive_to_metals = Column(
        "corrosive_to_metals", String(), server_default="", nullable=False
    )
    desensitized_explosives = Column(
        "desensitized_explosives", String(), server_default="", nullable=False
    )
    acute_toxicity_oral = Column(
        "acute_toxicity_oral", String(), server_default="", nullable=False
    )
    acute_toxicity_dermal = Column(
        "acute_toxicity_dermal", String(), server_default="", nullable=False
    )
    acute_toxicity_inhalation_gases = Column(
        "acute_toxicity_inhalation_gases", String(), server_default="", nullable=False,
    )
    acute_toxicity_inhalation_vapours = Column(
        "acute_toxicity_inhalation_vapours",
        String(),
        server_default="",
        nullable=False,
    )
    acute_toxicity_inhalation_dusts = Column(
        "acute_toxicity_inhalation_dusts", String(), server_default="", nullable=False,
    )
    acute_toxicity_inhalation_mists = Column(
        "acute_toxicity_inhalation_mists", String(), server_default="", nullable=False,
    )
    skin_corrosion_irritation = Column(
        "skin_corrosion_irritation", String(), server_default="", nullable=False
    )
    serious_eye_damage_irritation = Column(
        "serious_eye_damage_irritation", String(), server_default="", nullable=False,
    )
    respiratory_sensitization = Column(
        "respiratory_sensitization", String(), server_default="", nullable=False
    )
    skin_sensitization = Column(
        "skin_sensitization", String(), server_default="", nullable=False
    )
    germ_cell_mutagenicity = Column(
        "germ_cell_mutagenicity", String(), server_default="", nullable=False
    )
    carcinogenicity = Column(
        "carcinogenicity", String(), server_default="", nullable=False
    )
    aspiration_hazard = Column(
        "aspiration_hazard", String(), server_default="", nullable=False
    )
    hazardous_to_the_aquatic_environment_acute = Column(
        "hazardous_to_the_aquatic_environment_acute",
        String(),
        server_default="",
        nullable=False,
    )
    hazardous_to_the_aquatic_environment_long_term = Column(
        "hazardous_to_the_aquatic_environment_long_term",
        String(),
        server_default="",
        nullable=False,
    )
    hazardous_to_the_ozone_layer = Column(
        "hazardous_to_the_ozone_layer", String(), server_default="", nullable=False,
    )
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds_product = relationship(
        "SdsProduct", back_populates="sds_section2_ghs", uselist=False,
    )


class SdsSection2GhsReproductiveToxicity(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section2_ghs_reproductive_toxicity"

    id = Column(
        Integer,
        Sequence("sds_section2_ghs_reproductive_toxicity_id_seq", start=1),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"))
    text = Column("text", String(), server_default="", nullable=False,)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds_product = relationship(
        "SdsProduct",
        back_populates="sds_section2_ghs_reproductive_toxicities",
        uselist=True,
    )


class SdsSection2GhsToxicitySingleExposure(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section2_ghs_toxicity_single_exposure"

    id = Column(
        Integer,
        Sequence("sds_section2_ghs_toxicity_single_exposure_id_seq", start=1,),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"))
    text = Column("text", String(), server_default="", nullable=False,)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds_product = relationship(
        "SdsProduct",
        back_populates="sds_section2_ghs_toxicity_single_exposures",
        uselist=True,
    )


class SdsSection2GhsToxicityRepeatedExposure(BaseModel):
    @declared_attr
    def __tablename__(cls):
        return "sds_section2_ghs_toxicity_repeated_exposure"

    id = Column(
        Integer,
        Sequence("sds_section2_ghs_toxicity_repeated_exposure_id_seq", start=1,),
        autoincrement=True,
        primary_key=True,
        nullable=False,
    )
    sds_id = Column(String, ForeignKey("sds.uuid"))
    sds_product_id = Column(Integer, ForeignKey("sds_product.id"))
    text = Column("text", String(), server_default="", nullable=False,)
    created_at = Column(DateTime, server_default=current_timestamp(), nullable=False)
    updated_at = Column(
        DateTime,
        server_default=current_timestamp(),
        onupdate=current_timestamp(),
        nullable=False,
    )
    deleted_at = Column(DateTime, server_default=None, nullable=True)

    sds_product = relationship(
        "SdsProduct",
        back_populates="sds_section2_ghs_toxicity_repeated_exposures",
        uselist=True,
    )
