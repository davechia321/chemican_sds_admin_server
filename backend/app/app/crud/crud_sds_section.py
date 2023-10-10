from datetime import datetime
from typing import List, Optional

from app.crud.base import CRUDBase
from app.models import (Sds, SdsProduct, SdsSection1Importer,
                        SdsSection1Manufacturer, SdsSection2Ghs,
                        SdsSection2GhsReproductiveToxicity,
                        SdsSection2GhsToxicityRepeatedExposure,
                        SdsSection2GhsToxicitySingleExposure, SdsSection2Label,
                        SdsSection3, SdsSection3Cas, SdsSection3Material,
                        SdsSection8, SdsSection8ACGIH, SdsSection8ACGIHCas,
                        SdsSection8ACGIHMaterial, SdsSection8DNELDMEL,
                        SdsSection8DNELDMELCas, SdsSection8DNELDMELMaterial,
                        SdsSection8JSOH, SdsSection8JSOHCas,
                        SdsSection8JSOHMaterial, SdsSection9,
                        SdsSection9BoilingPoint, SdsSection9FlashPoint,
                        SdsSection14, SdsSection15, SdsSection15Cas,
                        SdsSection15Material)
from app.schemas.sds import SdsCreate, SdsUpdate
from app.schemas.sds_product import SdsProductCreate, SdsProductUpdate
from app.schemas.sds_section1 import (SdsSection1ImporterUpdate,
                                      SdsSection1ManufacturerUpdate)
from app.schemas.sds_section2_ghs import (
    SdsSection2GhsReproductiveToxicityUpdate,
    SdsSection2GhsToxicityRepeatedExposureUpdate,
    SdsSection2GhsToxicitySingleExposureUpdate, SdsSection2GhsUpdate)
from app.schemas.sds_section2_label import SdsSection2LabelUpdate
from app.schemas.sds_section3 import SdsSection3Update
from app.schemas.sds_section8 import (SdsSection8ACGIHUpdate,
                                      SdsSection8DNELDMELUpdate,
                                      SdsSection8JSOHUpdate, SdsSection8Update)
from app.schemas.sds_section9 import SdsSection9Update
from app.schemas.sds_section14 import SdsSection14Update
from app.schemas.sds_section15 import SdsSection15Update
from sqlalchemy import Sequence
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.orm import Session, subqueryload


class CRUDSds(CRUDBase[Sds, SdsCreate, SdsUpdate]):
    def get_sds_section0(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> Optional[Sds]:
        query = db.query(Sds)

        if is_archived is False:
            query = query.filter(Sds.deleted_at.is_(None))

        sds = query.filter(Sds.uuid == uuid).one()
        return sds

    def get_sds_section1_importer(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection1Importer]:
        query = db.query(SdsSection1Importer)

        if is_archived is False:
            query = query.filter(SdsSection1Importer.deleted_at.is_(None))

        section1_importer = query.filter(SdsSection1Importer.sds_id == uuid).all()
        return section1_importer

    def get_sds_section1_manufacturer(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection1Manufacturer]:
        query = db.query(SdsSection1Manufacturer)

        if is_archived is False:
            query = query.filter(SdsSection1Manufacturer.deleted_at.is_(None))

        section1_manufacturer = query.filter(
            SdsSection1Manufacturer.sds_id == uuid
        ).all()
        return section1_manufacturer

    def get_sds_product(
        self,
        db: Session,
        *,
        id: int,
        is_archived: bool = False,
        has_section1: bool = False,
        has_section2: bool = False,
        has_section3: bool = False,
        has_section8_acgih: bool = False,
        has_section8_jsoh: bool = False,
        has_section8_dnel_dmel: bool = False,
        has_section9: bool = False,
        has_section15: bool = False,
    ) -> SdsProduct:
        query = db.query(SdsProduct)
        if has_section1 is True:
            query = query.options(
                subqueryload(SdsProduct.sds_section1_importers,)
            ).options(subqueryload(SdsProduct.sds_section1_manufacturers,))
        if has_section2 is True:
            query = (
                query.options(subqueryload(SdsProduct.sds_section2_ghs))
                .options(subqueryload(SdsProduct.sds_section2_label))
                .options(
                    subqueryload(SdsProduct.sds_section2_ghs_reproductive_toxicities)
                )
                .options(
                    subqueryload(
                        SdsProduct.sds_section2_ghs_toxicity_repeated_exposures
                    )
                )
                .options(
                    subqueryload(SdsProduct.sds_section2_ghs_toxicity_single_exposures)
                )
            )
        if has_section3 is True:
            query = query.options(
                subqueryload(SdsProduct.sds_section3).options(
                    subqueryload(SdsSection3.material_list).options(
                    subqueryload(SdsSection3Material.cas_list)
                )
                )
            )
        if has_section8_acgih is True:
            query = query.options(
                subqueryload(SdsProduct.sds_section8_acgih_list).options(
                    subqueryload(SdsSection8ACGIH.material_list).options(
                        subqueryload(SdsSection8ACGIHMaterial.cas_list)
                    )
                )
            )
        if has_section8_jsoh is True:
            query = query.options(
                subqueryload(SdsProduct.sds_section8_jsoh_list).options(
                    subqueryload(SdsSection8JSOH.material_list).options(
                        subqueryload(SdsSection8JSOHMaterial.cas_list)
                    )
                )
            )
        if has_section8_dnel_dmel is True:
            query = query.options(
                subqueryload(SdsProduct.sds_section8_dnel_dmel_list).options(
                    subqueryload(SdsSection8DNELDMEL.material_list).options(
                        subqueryload(SdsSection8DNELDMELMaterial.cas_list)
                    )
                )
            )
        if has_section9 is True:
            query = query.options(subqueryload(SdsProduct.sds_section9_list))
        if has_section15 is True:
            query = query.options(
                subqueryload(SdsProduct.sds_section15_list).options(
                    subqueryload(SdsSection15.material_list).options(
                        subqueryload(SdsSection15Material.cas_list)
                    )
                )
            )
        if is_archived is False:
            query = query.filter(SdsProduct.deleted_at.is_(None))

        sds_products = query.filter(SdsProduct.id == id).first()
        return sds_products

    def get_sds_products(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsProduct]:
        query = db.query(SdsProduct)

        if is_archived is False:
            query = query.filter(SdsProduct.deleted_at.is_(None))

        sds_products = query.filter(SdsProduct.sds_id == uuid).all()
        return sds_products

    def get_sds_section2_ghs(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection2Ghs]:
        query = db.query(SdsSection2Ghs)

        if is_archived is False:
            query = query.filter(SdsSection2Ghs.deleted_at.is_(None))

        sds_section2_ghs = query.filter(SdsSection2Ghs.sds_id == uuid).all()
        return sds_section2_ghs

    def get_sds_section2_label(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection2Label]:
        query = db.query(SdsSection2Label)

        if is_archived is False:
            query = query.filter(SdsSection2Label.deleted_at.is_(None))

        sds_section2_ghs = query.filter(SdsSection2Label.sds_id == uuid).all()
        return sds_section2_ghs

    def get_sds_section2_reproductive_toxicities(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection2GhsReproductiveToxicity]:
        query = db.query(SdsSection2GhsReproductiveToxicity)

        if is_archived is False:
            query = query.filter(
                SdsSection2GhsReproductiveToxicity.deleted_at.is_(None)
            )

        toxicities = query.filter(
            SdsSection2GhsReproductiveToxicity.sds_id == uuid
        ).all()
        return toxicities

    def get_sds_section2_single_exposures(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection2GhsToxicitySingleExposure]:
        query = db.query(SdsSection2GhsToxicitySingleExposure)

        if is_archived is False:
            query = query.filter(
                SdsSection2GhsToxicitySingleExposure.deleted_at.is_(None)
            )

        toxicities = query.filter(
            SdsSection2GhsToxicitySingleExposure.sds_id == uuid
        ).all()
        return toxicities

    def get_sds_section2_repeated_exposures(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection2GhsToxicityRepeatedExposure]:
        query = db.query(SdsSection2GhsToxicityRepeatedExposure)

        if is_archived is False:
            query = query.filter(
                SdsSection2GhsToxicityRepeatedExposure.deleted_at.is_(None)
            )

        toxicities = query.filter(
            SdsSection2GhsToxicityRepeatedExposure.sds_id == uuid
        ).all()
        return toxicities

    def get_sds_section3(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection3]:
        query = db.query(SdsSection3)

        if is_archived is False:
            query = query.filter(SdsSection3.deleted_at.is_(None))

        sds_section3 = (
            query.options(
                subqueryload(SdsSection3.material_list).options(
                    subqueryload(SdsSection3Material.cas_list)
                )
            )
            .filter(SdsSection3.sds_id == uuid)
            .all()
        )
        return sds_section3

    def get_sds_section3_cas(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection3Cas]:
        query = db.query(SdsSection3Cas)

        if is_archived is False:
            query = query.filter(SdsSection3Cas.deleted_at.is_(None))

        sds_section3_cas = query.filter(SdsSection3Cas.sds_id == uuid).all()
        return sds_section3_cas

    def get_sds_section8(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection8]:
        query = db.query(SdsSection8)

        if is_archived is False:
            query = query.filter(SdsSection8.deleted_at.is_(None))

        sds_section3 = query.filter(SdsSection8.sds_id == uuid).all()
        return sds_section3

    def get_sds_section8_acgih(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection8ACGIH]:
        query = db.query(SdsSection8ACGIH)

        if is_archived is False:
            query = query.filter(SdsSection8ACGIH.deleted_at.is_(None))

        sds_section8_acgih = (
            query.options(
                subqueryload(SdsSection8ACGIH.material_list).options(
                    subqueryload(SdsSection8ACGIHMaterial.cas_list)
                )
            )
            .filter(SdsSection8ACGIH.sds_id == uuid)
            .all()
        )
        return sds_section8_acgih

    def get_sds_section8_acgih_material(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection8ACGIHMaterial]:
        query = db.query(SdsSection8ACGIHMaterial)

        if is_archived is False:
            query = query.filter(SdsSection8ACGIHMaterial.deleted_at.is_(None))

        sds_section8_acgih_material_list = query.filter(
            SdsSection8ACGIHMaterial.sds_id == uuid
        ).all()
        return sds_section8_acgih_material_list

    def get_sds_section8_acgih_cas(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection8ACGIHCas]:
        query = db.query(SdsSection8ACGIHCas)

        if is_archived is False:
            query = query.filter(SdsSection8ACGIHCas.deleted_at.is_(None))

        sds_section8_acgih_cas_list = query.filter(
            SdsSection8ACGIHCas.sds_id == uuid
        ).all()
        return sds_section8_acgih_cas_list

    def get_sds_section8_jsoh(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection8JSOH]:
        query = db.query(SdsSection8JSOH)

        if is_archived is False:
            query = query.filter(SdsSection8JSOH.deleted_at.is_(None))

        sds_section8_jsoh = (
            query.options(
                subqueryload(SdsSection8JSOH.material_list).options(
                    subqueryload(SdsSection8JSOHMaterial.cas_list)
                )
            )
            .filter(SdsSection8JSOH.sds_id == uuid)
            .all()
        )
        return sds_section8_jsoh

    def get_sds_section8_jsoh_material(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection8JSOHMaterial]:
        query = db.query(SdsSection8JSOHMaterial)

        if is_archived is False:
            query = query.filter(SdsSection8JSOHMaterial.deleted_at.is_(None))

        sds_section8_jsoh_material_list = query.filter(
            SdsSection8JSOHMaterial.sds_id == uuid
        ).all()
        return sds_section8_jsoh_material_list

    def get_sds_section8_jsoh_cas(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection8JSOHCas]:
        query = db.query(SdsSection8JSOHCas)

        if is_archived is False:
            query = query.filter(SdsSection8JSOHCas.deleted_at.is_(None))

        sds_section8_jsoh_cas_list = query.filter(
            SdsSection8JSOHCas.sds_id == uuid
        ).all()
        return sds_section8_jsoh_cas_list

    def get_sds_section8_dnel_dmel(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection8DNELDMEL]:
        query = db.query(SdsSection8DNELDMEL)

        if is_archived is False:
            query = query.filter(SdsSection8DNELDMEL.deleted_at.is_(None))

        sds_section8_dnel_dmel = (
            query.options(
                subqueryload(SdsSection8DNELDMEL.material_list).options(
                    subqueryload(SdsSection8DNELDMELMaterial.cas_list)
                )
            )
            .filter(SdsSection8DNELDMEL.sds_id == uuid)
            .all()
        )
        return sds_section8_dnel_dmel

    def get_sds_section8_dnel_dmel_material(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection8DNELDMELMaterial]:
        query = db.query(SdsSection8DNELDMELMaterial)

        if is_archived is False:
            query = query.filter(SdsSection8DNELDMELMaterial.deleted_at.is_(None))

        sds_section8_dnel_dmel_material_list = query.filter(
            SdsSection8DNELDMELMaterial.sds_id == uuid
        ).all()
        return sds_section8_dnel_dmel_material_list

    def get_sds_section8_dnel_dmel_cas(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection8DNELDMELCas]:
        query = db.query(SdsSection8DNELDMELCas)

        if is_archived is False:
            query = query.filter(SdsSection8DNELDMELCas.deleted_at.is_(None))

        sds_section8_dnel_dmel_cas_list = query.filter(
            SdsSection8DNELDMELCas.sds_id == uuid
        ).all()
        return sds_section8_dnel_dmel_cas_list

    def get_sds_section9(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection9]:
        query = db.query(SdsSection9)

        if is_archived is False:
            query = query.filter(SdsSection9.deleted_at.is_(None))

        sds_section9 = query.filter(SdsSection9.sds_id == uuid).options(
            subqueryload(SdsSection9.flash_point_list)
        ).options(
            subqueryload(SdsSection9.flash_point_list)
        ).all()
        return sds_section9

    def get_sds_section14(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> Optional[SdsSection14]:
        query = db.query(SdsSection14)

        if is_archived is False:
            query = query.filter(SdsSection14.deleted_at.is_(None))

        sds_section14 = query.filter(SdsSection14.sds_id == uuid).one()
        return sds_section14

    def get_sds_section15(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection15]:
        query = db.query(SdsSection15)

        if is_archived is False:
            query = query.filter(SdsSection15.deleted_at.is_(None))

        sds_section15 = (
            query.options(
                subqueryload(SdsSection15.material_list).options(
                    subqueryload(SdsSection15Material.cas_list)
                )
            )
            .filter(SdsSection15.sds_id == uuid)
            .all()
        )
        return sds_section15

    def get_sds_section15_material(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection15Material]:
        query = db.query(SdsSection15Material)

        if is_archived is False:
            query = query.filter(SdsSection15Material.deleted_at.is_(None))

        sds_section15_material_list = query.filter(
            SdsSection15Material.sds_id == uuid
        ).all()
        return sds_section15_material_list

    def get_sds_section15_cas(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection15Cas]:
        query = db.query(SdsSection15Cas)

        if is_archived is False:
            query = query.filter(SdsSection15Cas.deleted_at.is_(None))

        sds_section15_cas_list = query.filter(SdsSection15Cas.sds_id == uuid).all()
        return sds_section15_cas_list

    def update_section0(self, db: Session, *, sds_id: str, obj_in: SdsUpdate) -> Sds:
        query = db.query(Sds).filter(Sds.uuid == sds_id)
        sds = query.first()
        if sds is None:
            raise Exception

        sds.name = obj_in.name
        # replaced_nameはupdateしない
        sds.company_id = obj_in.company_id
        sds.updated_by = obj_in.updated_by
        sds.timestamp = obj_in.timestamp
        sds.published_at = obj_in.published_at
        sds.revised_at = obj_in.revised_at
        sds.status_id = obj_in.status_id
        sds.deleted_at = obj_in.deleted_at
        sds.note = obj_in.note

        db.flush()

        return sds

    def create_product(
        self, db: Session, *, sds_id: str, obj_in: SdsProductCreate
    ) -> SdsProduct:
        sds_product = SdsProduct(
            name=obj_in.name,
            sds_id=obj_in.sds_id,
            sds_section2_label=SdsSection2Label(
                sds_id=sds_id,
                sds_product_id=None,
                bomb=obj_in.sds_section2_label.bomb,
                fire=obj_in.sds_section2_label.fire,
                fire_circle=obj_in.sds_section2_label.fire_circle,
                gas=obj_in.sds_section2_label.gas,
                toxic=obj_in.sds_section2_label.toxic,
                corrosion=obj_in.sds_section2_label.corrosion,
                exclamation=obj_in.sds_section2_label.exclamation,
                health=obj_in.sds_section2_label.health,
                environment=obj_in.sds_section2_label.environment,
                signal_words=obj_in.sds_section2_label.signal_words,
            ),
            sds_section2_ghs=SdsSection2Ghs(
                sds_id=obj_in.sds_section2_ghs.sds_id,
                sds_product_id=None,
                explosives=obj_in.sds_section2_ghs.explosives,
                flammable_gases=obj_in.sds_section2_ghs.flammable_gases,
                aerosols=obj_in.sds_section2_ghs.aerosols,
                oxidizing_gases=obj_in.sds_section2_ghs.oxidizing_gases,
                gases_under_pressure=obj_in.sds_section2_ghs.gases_under_pressure,
                flammable_liquids=obj_in.sds_section2_ghs.flammable_liquids,
                flammable_solids=obj_in.sds_section2_ghs.flammable_solids,
                self_reactive=obj_in.sds_section2_ghs.self_reactive,
                pyrophoric_liquids=obj_in.sds_section2_ghs.pyrophoric_liquids,
                pyrophoric_solids=obj_in.sds_section2_ghs.pyrophoric_solids,
                self_heating=obj_in.sds_section2_ghs.self_heating,
                substances_and_mixtures=obj_in.sds_section2_ghs.substances_and_mixtures,
                oxidizing_liquids=obj_in.sds_section2_ghs.oxidizing_liquids,
                oxidizing_solids=obj_in.sds_section2_ghs.oxidizing_solids,
                organic_peroxides=obj_in.sds_section2_ghs.organic_peroxides,
                corrosive_to_metals=obj_in.sds_section2_ghs.corrosive_to_metals,
                desensitized_explosives=obj_in.sds_section2_ghs.desensitized_explosives,
                acute_toxicity_oral=obj_in.sds_section2_ghs.acute_toxicity_oral,
                acute_toxicity_dermal=obj_in.sds_section2_ghs.acute_toxicity_dermal,
                acute_toxicity_inhalation_gases=obj_in.sds_section2_ghs.acute_toxicity_inhalation_gases,
                acute_toxicity_inhalation_vapours=obj_in.sds_section2_ghs.acute_toxicity_inhalation_vapours,
                acute_toxicity_inhalation_dusts=obj_in.sds_section2_ghs.acute_toxicity_inhalation_dusts,
                acute_toxicity_inhalation_mists=obj_in.sds_section2_ghs.acute_toxicity_inhalation_mists,
                skin_corrosion_irritation=obj_in.sds_section2_ghs.skin_corrosion_irritation,
                serious_eye_damage_irritation=obj_in.sds_section2_ghs.serious_eye_damage_irritation,
                respiratory_sensitization=obj_in.sds_section2_ghs.respiratory_sensitization,
                skin_sensitization=obj_in.sds_section2_ghs.skin_sensitization,
                germ_cell_mutagenicity=obj_in.sds_section2_ghs.germ_cell_mutagenicity,
                carcinogenicity=obj_in.sds_section2_ghs.carcinogenicity,
                aspiration_hazard=obj_in.sds_section2_ghs.aspiration_hazard,
                hazardous_to_the_aquatic_environment_acute=obj_in.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute,
                hazardous_to_the_aquatic_environment_long_term=obj_in.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term,
                hazardous_to_the_ozone_layer=obj_in.sds_section2_ghs.hazardous_to_the_ozone_layer,
                deleted_at=None,
            ),
            sds_section2_ghs_reproductive_toxicities=[
                SdsSection2GhsReproductiveToxicity(
                    text=t.text, sds_id=obj_in.sds_id, sds_product_id=None
                )
                for t in obj_in.sds_section2_ghs_reproductive_toxicities
            ],
            sds_section2_ghs_toxicity_single_exposures=[
                SdsSection2GhsToxicitySingleExposure(
                    text=t.text, sds_id=obj_in.sds_id, sds_product_id=None
                )
                for t in obj_in.sds_section2_ghs_toxicity_single_exposures
            ],
            sds_section2_ghs_toxicity_repeated_exposures=[
                SdsSection2GhsToxicityRepeatedExposure(
                    text=t.text, sds_id=obj_in.sds_id, sds_product_id=None
                )
                for t in obj_in.sds_section2_ghs_toxicity_repeated_exposures
            ],
            sds_section3=SdsSection3(
                id=obj_in.sds_section3.id,
                sds_id=obj_in.sds_section3.sds_id,
                sds_product_id=obj_in.sds_section3.sds_product_id,
                composition=obj_in.sds_section3.composition,
                material_list=[
                    SdsSection3Material(
                        sds_id=sds_id,
                        sds_section3_id=ss3.sds_section3_id,
                        material_name=ss3.material_name,
                        concentration=ss3.concentration,
                        encs_number=ss3.encs_number,
                        ishl_number=ss3.ishl_number,
                        concentration_inequarity_sign_min=ss3.concentration_inequarity_sign_min,
                        concentration_inequarity_sign_max=ss3.concentration_inequarity_sign_max,
                        concentration_unit=ss3.concentration_unit,
                        concentration_min=ss3.concentration_min,
                        concentration_max=ss3.concentration_max,
                        cas_list=[
                            SdsSection3Cas(
                                sds_id=sds_id,
                                sds_section3_material_id=0,
                                cas_number=c.cas_number,
                                deleted_at=None,
                            )
                            for c in ss3.cas_list
                        ],
                    )
                    for ss3 in obj_in.sds_section3.material_list
                ],
            ),
            sds_section1_importers=[
                SdsSection1Importer(
                    sds_id=sds_id,
                    sds_product_id=0,
                    name=ssi.name,
                    address=ssi.address,
                    phone=ssi.phone,
                    email=ssi.email,
                    deleted_at=None,
                )
                for ssi in obj_in.sds_section1_importers
            ],
            sds_section1_manufacturers=[
                SdsSection1Manufacturer(
                    sds_id=sds_id,
                    sds_product_id=0,
                    name=ssm.name,
                    address=ssm.address,
                    phone=ssm.phone,
                    email=ssm.email,
                    deleted_at=None,
                )
                for ssm in obj_in.sds_section1_manufacturers
            ],
            sds_section8_jsoh_list=[
                SdsSection8JSOH(
                    sds_id=sds_id,
                    sds_product_id=None,
                    category_concentration=section8.category_concentration,
                    category_dust=section8.category_dust,
                    category_dust_respirable=section8.category_dust_respirable,
                    concentration=section8.concentration,
                    concentration_note=section8.concentration_note,
                    concentration_unit=section8.concentration_unit,
                    amount=section8.amount,
                    amount_note=section8.amount_note,
                    amount_unit=section8.amount_unit,
                    other=section8.other,
                    material_list=[
                        SdsSection8JSOHMaterial(
                            sds_id=sds_id,
                            sds_section8_jsoh_id=None,
                            material_name=material.material_name,
                            cas_list=[
                                SdsSection8JSOHCas(
                                    sds_id=sds_id,
                                    sds_section8_jsoh_material_id=None,
                                    cas_number=cas.cas_number,
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in section8.material_list
                    ],
                )
                for section8 in obj_in.sds_section8_jsoh_list
            ],
            sds_section8_dnel_dmel_list=[
                SdsSection8DNELDMEL(
                    sds_id=sds_id,
                    sds_product_id=None,
                    category_user=section8.category_user,
                    category_term=section8.category_term,
                    category_dust_route=section8.category_dust_route,
                    category_measurement=section8.category_measurement,
                    concentration=section8.concentration,
                    concentration_note=section8.concentration_note,
                    concentration_unit=section8.concentration_unit,
                    amount=section8.amount,
                    amount_note=section8.amount_note,
                    amount_unit=section8.amount_unit,
                    other=section8.other,
                    material_list=[
                        SdsSection8DNELDMELMaterial(
                            sds_id=sds_id,
                            sds_section8_dnel_dmel_id=None,
                            material_name=material.material_name,
                            cas_list=[
                                SdsSection8DNELDMELCas(
                                    sds_id=sds_id,
                                    sds_section8_dnel_dmel_material_id=None,
                                    cas_number=cas.cas_number,
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in section8.material_list
                    ],
                )
                for section8 in obj_in.sds_section8_dnel_dmel_list
            ],
            sds_section8_acgih_list=[
                SdsSection8ACGIH(
                    sds_id=sds_id,
                    sds_product_id=None,
                    category=section8.category,
                    concentration=section8.concentration,
                    concentration_note=section8.concentration_note,
                    concentration_unit=section8.concentration_unit,
                    amount=section8.amount,
                    amount_note=section8.amount_note,
                    amount_unit=section8.amount_unit,
                    other=section8.other,
                    material_list=[
                        SdsSection8ACGIHMaterial(
                            sds_id=sds_id,
                            sds_section8_acgih_id=None,
                            material_name=material.material_name,
                            cas_list=[
                                SdsSection8ACGIHCas(
                                    sds_id=sds_id,
                                    sds_section8_acgih_material_id=None,
                                    cas_number=cas.cas_number,
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in section8.material_list
                    ],
                )
                for section8 in obj_in.sds_section8_acgih_list
            ],
            sds_section9_list=[
                SdsSection9(
                    sds_id=sds_id,
                    sds_product_id=0,
                    condition=section9.condition,
                    flash_point=section9.flash_point,
                    physical_condition=section9.physical_condition,
                    form=section9.form,
                    measurement_method=section9.measurement_method,
                    flash_point_list=[
                        SdsSection9FlashPoint(
                            sds_section9_id=0,
                            sds_id=sds_id,
                            flash_point=flash_point.flash_point,
                            flash_point_unit=flash_point.flash_point_unit,
                            flash_point_min=flash_point.flash_point_min,
                            flash_point_max=flash_point.flash_point_max,
                            flash_point_inequarity_sign_min=flash_point.flash_point_inequarity_sign_min,
                            flash_point_inequarity_sign_max=flash_point.flash_point_inequarity_sign_max,
                            measurement_method=flash_point.measurement_method,
                            deleted_at=None,
                        )
                        for flash_point in section9.flash_point_list
                    ],
                    boiling_point_list=[
                        SdsSection9BoilingPoint(
                            sds_section9_id=0,
                            sds_id=sds_id,
                            boiling_point=boiling_point.boiling_point,
                            boiling_point_unit=boiling_point.boiling_point_unit,
                            boiling_point_min=boiling_point.boiling_point_min,
                            boiling_point_max=boiling_point.boiling_point_max,
                            boiling_point_inequarity_sign_min=boiling_point.boiling_point_inequarity_sign_min,
                            boiling_point_inequarity_sign_max=boiling_point.boiling_point_inequarity_sign_max,
                            measurement_method=boiling_point.measurement_method,
                            deleted_at=None,
                        )
                        for boiling_point in section9.boiling_point_list
                    ],
                    deleted_at=None,
                )
                for section9 in obj_in.sds_section9_list
            ],
            sds_section15_list=[
                SdsSection15(
                    sds_id=sds_id,
                    sds_product_id=0,
                    law=section15.law,
                    regulation1=section15.regulation1,
                    regulation2=section15.regulation2,
                    regulation3=section15.regulation3,
                    regulation4=section15.regulation4,
                    regulation5=section15.regulation5,
                    applicable=section15.applicable,
                    material_list=[
                        SdsSection15Material(
                            sds_id=sds_id,
                            sds_section15_id=None,
                            material_name=material.material_name,
                            cas_list=[
                                SdsSection15Cas(
                                    sds_id=sds_id,
                                    sds_section15_material_id=None,
                                    cas_number=cas.cas_number,
                                )
                                for cas in material.cas_list
                            ],
                        )
                        for material in section15.material_list
                    ],
                )
                for section15 in obj_in.sds_section15_list
            ],
        )

        db.add(sds_product)
        db.flush()

        return sds_product

    def create_section1_manufacturers(
        self, db: Session, sds_id: str, sds_product_id: int,
    ) -> SdsSection1Manufacturer:
        sds_section1_manufacturer = SdsSection1Manufacturer(
            sds_id=sds_id,
            sds_product_id=sds_product_id,
            name="-",
            address="-",
            phone="-",
            email="-",
            deleted_at=None,
        )

        db.add(sds_section1_manufacturer)
        db.flush()

        return sds_section1_manufacturer

    def create_section1_importers(
        self, db: Session, sds_id: str, sds_product_id: int,
    ) -> SdsSection1Importer:
        sds_section1_importer = SdsSection1Importer(
            sds_id=sds_id,
            sds_product_id=sds_product_id,
            name="-",
            address="-",
            phone="-",
            email="-",
            deleted_at=None,
        )

        db.add(sds_section1_importer)
        db.flush()

        return sds_section1_importer

    def create_section2_reproductive_toxicity(
        self, db: Session, sds_id: str, sds_prouct_id: int,
    ) -> SdsSection2GhsReproductiveToxicity:
        toxicity = SdsSection2GhsReproductiveToxicity(
            sds_id=sds_id, sds_product_id=sds_prouct_id, text="-",
        )
        db.add(toxicity)

        db.flush()

        return toxicity

    def create_section2_single_exposures(
        self, db: Session, sds_id: str, sds_product_id: int,
    ) -> SdsSection2GhsToxicitySingleExposure:
        toxicity = SdsSection2GhsToxicitySingleExposure(
            sds_id=sds_id, sds_product_id=sds_product_id, text="-",
        )
        db.add(toxicity)

        db.flush()

        return toxicity

    def create_section2_repeated_exposures(
        self, db: Session, sds_id: str, sds_product_id: int,
    ) -> SdsSection2GhsToxicityRepeatedExposure:
        toxicity = SdsSection2GhsToxicityRepeatedExposure(
            sds_id=sds_id, sds_product_id=sds_product_id, text="-",
        )
        db.add(toxicity)

        db.flush()

        return toxicity


    def create_section3_cas(
        self, db: Session, sds_id: str, sds_section3_material_id: int,
    ) -> SdsSection3Cas:
        sds_section3_cas = SdsSection3Cas(
            sds_id=sds_id, sds_section3_material_id=sds_section3_material_id, cas_number="-",
        )
        db.add(sds_section3_cas)

        db.flush()

        return sds_section3_cas

    def create_section8(self, db: Session, sds_id: str) -> SdsSection8:
        sds_section8 = SdsSection8(sds_id=sds_id, skin_protection="-",)
        db.add(sds_section8)

        db.flush()

        return sds_section8

    def create_section8_acgih(
        self, db: Session, sds_id: str, sds_product_id: int,
    ) -> SdsSection8ACGIH:
        sds_section8_acgih = SdsSection8ACGIH(
            sds_id=sds_id,
            sds_product_id=sds_product_id,
            category="-",
            concentration=0,
            concentration_note="-",
            concentration_unit="-",
            amount=0,
            amount_note="-",
            amount_unit="-",
            other="-",
            material_list=[],
        )
        db.add(sds_section8_acgih)

        db.flush()

        return sds_section8_acgih

    def create_section8_acgih_material(
        self, db: Session, sds_id: str, sds_section8_acgih_id: int,
    ) -> SdsSection8ACGIHMaterial:
        sds_section8_acgih_material = SdsSection8ACGIHMaterial(
            sds_id=sds_id,
            sds_section8_acgih_id=sds_section8_acgih_id,
            material_name="-",
            cas_list=[],
        )
        db.add(sds_section8_acgih_material)

        db.flush()

        return sds_section8_acgih_material

    def create_section8_acgih_cas(
        self, db: Session, sds_id: str, sds_section8_acgih_material_id: int,
    ) -> SdsSection8ACGIHCas:
        sds_section8_acgih_cas = SdsSection8ACGIHCas(
            sds_id=sds_id,
            sds_section8_acgih_material_id=sds_section8_acgih_material_id,
            cas_number="-",
        )
        db.add(sds_section8_acgih_cas)

        db.flush()

        return sds_section8_acgih_cas

    def create_section8_jsoh(
        self, db: Session, sds_id: str, sds_product_id: int,
    ) -> SdsSection8JSOH:
        sds_section8_jsoh = SdsSection8JSOH(
            sds_id=sds_id,
            sds_product_id=sds_product_id,
            category_concentration="-",
            category_dust="-",
            category_dust_respirable="-",
            concentration=0,
            concentration_note="-",
            concentration_unit="-",
            amount=0,
            amount_note="-",
            amount_unit="-",
            other="-",
            material_list=[],
        )
        db.add(sds_section8_jsoh)

        db.flush()

        return sds_section8_jsoh

    def create_section8_jsoh_material(
        self, db: Session, sds_id: str, sds_section8_jsoh_id: int,
    ) -> SdsSection8JSOHMaterial:
        sds_section8_jsoh_material = SdsSection8JSOHMaterial(
            sds_id=sds_id,
            sds_section8_jsoh_id=sds_section8_jsoh_id,
            material_name="-",
            cas_list=[],
        )
        db.add(sds_section8_jsoh_material)

        db.flush()

        return sds_section8_jsoh_material

    def create_section8_jsoh_cas(
        self, db: Session, sds_id: str, sds_section8_jsoh_material_id: int,
    ) -> SdsSection8JSOHCas:
        sds_section8_jsoh_cas = SdsSection8JSOHCas(
            sds_id=sds_id,
            sds_section8_jsoh_material_id=sds_section8_jsoh_material_id,
            cas_number="-",
        )
        db.add(sds_section8_jsoh_cas)

        db.flush()

        return sds_section8_jsoh_cas

    def create_section8_dnel_dmel(
        self, db: Session, sds_id: str, sds_product_id: int,
    ) -> SdsSection8DNELDMEL:
        sds_section8_dnel_dmel = SdsSection8DNELDMEL(
            sds_id=sds_id,
            sds_product_id=sds_product_id,
            category_user="-",
            category_term="-",
            category_dust_route="-",
            category_measurement="-",
            concentration=0,
            concentration_note="-",
            concentration_unit="-",
            amount=0,
            amount_note="-",
            amount_unit="-",
            other="-",
            material_list=[],
        )
        db.add(sds_section8_dnel_dmel)

        db.flush()

        return sds_section8_dnel_dmel

    def create_section8_dnel_dmel_material(
        self, db: Session, sds_id: str, sds_section8_dnel_dmel_id: int,
    ) -> SdsSection8DNELDMELMaterial:
        sds_section8_dnel_dmel_material = SdsSection8DNELDMELMaterial(
            sds_id=sds_id,
            sds_section8_dnel_dmel_id=sds_section8_dnel_dmel_id,
            material_name="-",
            cas_list=[],
        )
        db.add(sds_section8_dnel_dmel_material)

        db.flush()

        return sds_section8_dnel_dmel_material

    def create_section8_dnel_dmel_cas(
        self, db: Session, sds_id: str, sds_section8_dnel_dmel_material_id: int,
    ) -> SdsSection8DNELDMELCas:
        sds_section8_dnel_dmel_cas = SdsSection8DNELDMELCas(
            sds_id=sds_id,
            sds_section8_dnel_dmel_material_id=sds_section8_dnel_dmel_material_id,
            cas_number="-",
        )
        db.add(sds_section8_dnel_dmel_cas)

        db.flush()

        return sds_section8_dnel_dmel_cas

    def create_section9(
        self, db: Session, sds_id: str, sds_product_id: int,
    ) -> SdsSection9:
        sds_section9 = SdsSection9(
            sds_id=sds_id,
            sds_product_id=sds_product_id,
            condition="-",
            flash_point="-",
            physical_condition="-",
            form="-",
            measurement_method="-",
            flash_point_list=[],
            boiling_point_list=[],
        )
        db.add(sds_section9)

        db.flush()

        return sds_section9

    def create_section15(
        self, db: Session, sds_id: str, sds_product_id: int, applicable: bool = False,
    ) -> SdsSection15:
        sds_section15 = SdsSection15(
            sds_id=sds_id,
            sds_product_id=sds_product_id,
            law="-",
            regulation1="-",
            regulation2="-",
            regulation3="-",
            regulation4="-",
            regulation5="-",
            applicable=applicable,
            material_list=[],
        )
        db.add(sds_section15)

        db.flush()

        return sds_section15

    def create_section15_material(
        self, db: Session, sds_id: str, sds_section15_id: int,
    ) -> SdsSection15Material:
        sds_section15_material = SdsSection15Material(
            sds_id=sds_id,
            sds_section15_id=sds_section15_id,
            material_name="-",
            cas_list=[],
        )
        db.add(sds_section15_material)

        db.flush()

        return sds_section15_material

    def create_section15_cas(
        self, db: Session, sds_id: str, sds_section15_material_id: int,
    ) -> SdsSection15Cas:
        sds_section15_material = SdsSection15Cas(
            sds_id=sds_id,
            sds_section15_material_id=sds_section15_material_id,
            cas_number="-",
        )
        db.add(sds_section15_material)

        db.flush()

        return sds_section15_material

    def update_products(
        self, db: Session, *, sds_id: str, obj_in: List[SdsProductUpdate]
    ) -> List[SdsProduct]:
        if len(obj_in) == 0:
            return []

        stmt = insert(SdsProduct)
        update_stmt = stmt.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt.excluded.sds_id,
                name=stmt.excluded.name,
                deleted_at=stmt.excluded.deleted_at,
            ),
        )
        products = []
        for product in obj_in:
            id = product.id
            if id == 0:
                seq = Sequence("sds_product_id_seq", start=1)
                id = db.execute(seq)
            products.append(
                dict(
                    id=id,
                    sds_id=product.sds_id,
                    name=product.name,
                    deleted_at=product.deleted_at,
                )
            )

        db.execute(update_stmt, products)
        db.flush()

        sds_products = [
            SdsProduct(
                id=product["id"],
                sds_id=sds_id,
                name=product["name"],
                sds_section2_label=None,
                sds_section2_ghs=None,
                sds_section2_ghs_reproductive_toxicities=[],
                sds_section2_ghs_toxicity_single_exposures=[],
                sds_section2_ghs_toxicity_repeated_exposures=[],
                sds_section1_manufacturers=[],
                sds_section1_importers=[],
                sds_section3=None,
                sds_section8_jsoh_list=[],
                sds_section8_dnel_dmel_list=[],
                sds_section8_acgih_list=[],
                sds_section9_list=[],
                sds_section15_list=[],
            )
            for product in products
        ]

        return sds_products

    def update_section1_manufacturers(
        self,
        db: Session,
        sds_id: str,
        obj_in_manufacturer: List[SdsSection1ManufacturerUpdate],
    ) -> List[SdsSection1Manufacturer]:
        if len(obj_in_manufacturer) == 0:
            return []

        stmt = insert(SdsSection1Manufacturer)
        update_stmt = stmt.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt.excluded.sds_id,
                sds_product_id=stmt.excluded.sds_product_id,
                name=stmt.excluded.name,
                address=stmt.excluded.address,
                phone=stmt.excluded.phone,
                email=stmt.excluded.email,
                deleted_at=stmt.excluded.deleted_at,
            ),
        )
        sds_section1_manufacturers = []
        for manufacturer in obj_in_manufacturer:
            id = manufacturer.id
            if id == 0:
                seq = Sequence("sds_section1_manufacturer_id_seq", start=1)
                id = db.execute(seq)
            sds_section1_manufacturers.append(
                dict(
                    id=id,
                    sds_id=manufacturer.sds_id,
                    sds_product_id=manufacturer.sds_product_id,
                    name=manufacturer.name,
                    address=manufacturer.address,
                    phone=manufacturer.phone,
                    email=manufacturer.email,
                    deleted_at=manufacturer.deleted_at,
                )
            )

        db.execute(update_stmt, sds_section1_manufacturers)
        db.flush()

        sds_section1_manufacturers = [
            SdsSection1Manufacturer(
                id=manufacturer.id,
                sds_id=sds_id,
                sds_product_id=manufacturer.sds_product_id,
                name=manufacturer.name,
                address=manufacturer.address,
                phone=manufacturer.phone,
                email=manufacturer.email,
                deleted_at=manufacturer.deleted_at,
            )
            for manufacturer in obj_in_manufacturer
        ]

        return sds_section1_manufacturers

    def update_section1_importers(
        self,
        db: Session,
        sds_id: str,
        obj_in_importers: List[SdsSection1ImporterUpdate],
    ) -> List[SdsSection1Importer]:
        if len(obj_in_importers) == 0:
            return []

        stmt = insert(SdsSection1Importer)
        update_stmt = stmt.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt.excluded.sds_id,
                sds_product_id=stmt.excluded.sds_product_id,
                name=stmt.excluded.name,
                address=stmt.excluded.address,
                phone=stmt.excluded.phone,
                email=stmt.excluded.email,
                deleted_at=stmt.excluded.deleted_at,
            ),
        )

        sds_section1_importers = []
        for importer in obj_in_importers:
            id = importer.id
            if id == 0:
                seq = Sequence("sds_section1_importer_id_seq", start=1)
                id = db.execute(seq)

            sds_section1_importers.append(
                dict(
                    id=id,
                    sds_id=importer.sds_id,
                    sds_product_id=importer.sds_product_id,
                    name=importer.name,
                    address=importer.address,
                    phone=importer.phone,
                    email=importer.email,
                    deleted_at=importer.deleted_at,
                )
            )

        db.execute(update_stmt, sds_section1_importers)
        db.flush()

        sds_section1_importers = [
            SdsSection1Importer(
                id=importer.id,
                sds_id=sds_id,
                sds_product_id=importer.sds_product_id,
                name=importer.name,
                address=importer.address,
                phone=importer.phone,
                email=importer.email,
                deleted_at=importer.deleted_at,
            )
            for importer in obj_in_importers
        ]
        return sds_section1_importers

    def update_section2_ghs(
        self, db: Session, sds_id: str, obj_in: List[SdsSection2GhsUpdate],
    ) -> List[SdsSection2Ghs]:
        if len(obj_in) == 0:
            return []

        stmt = insert(SdsSection2Ghs)
        update_stmt = stmt.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt.excluded.sds_id,
                sds_product_id=stmt.excluded.sds_product_id,
                explosives=stmt.excluded.explosives,
                flammable_gases=stmt.excluded.flammable_gases,
                aerosols=stmt.excluded.aerosols,
                oxidizing_gases=stmt.excluded.oxidizing_gases,
                gases_under_pressure=stmt.excluded.gases_under_pressure,
                flammable_liquids=stmt.excluded.flammable_liquids,
                flammable_solids=stmt.excluded.flammable_solids,
                self_reactive=stmt.excluded.self_reactive,
                pyrophoric_liquids=stmt.excluded.pyrophoric_liquids,
                pyrophoric_solids=stmt.excluded.pyrophoric_solids,
                self_heating=stmt.excluded.self_heating,
                substances_and_mixtures=stmt.excluded.substances_and_mixtures,
                oxidizing_liquids=stmt.excluded.oxidizing_liquids,
                oxidizing_solids=stmt.excluded.oxidizing_solids,
                organic_peroxides=stmt.excluded.organic_peroxides,
                corrosive_to_metals=stmt.excluded.corrosive_to_metals,
                desensitized_explosives=stmt.excluded.desensitized_explosives,
                acute_toxicity_oral=stmt.excluded.acute_toxicity_oral,
                acute_toxicity_dermal=stmt.excluded.acute_toxicity_dermal,
                acute_toxicity_inhalation_gases=stmt.excluded.acute_toxicity_inhalation_gases,
                acute_toxicity_inhalation_vapours=stmt.excluded.acute_toxicity_inhalation_vapours,
                acute_toxicity_inhalation_dusts=stmt.excluded.acute_toxicity_inhalation_dusts,
                acute_toxicity_inhalation_mists=stmt.excluded.acute_toxicity_inhalation_mists,
                skin_corrosion_irritation=stmt.excluded.skin_corrosion_irritation,
                serious_eye_damage_irritation=stmt.excluded.serious_eye_damage_irritation,
                respiratory_sensitization=stmt.excluded.respiratory_sensitization,
                skin_sensitization=stmt.excluded.skin_sensitization,
                germ_cell_mutagenicity=stmt.excluded.germ_cell_mutagenicity,
                carcinogenicity=stmt.excluded.carcinogenicity,
                aspiration_hazard=stmt.excluded.aspiration_hazard,
                hazardous_to_the_aquatic_environment_acute=stmt.excluded.hazardous_to_the_aquatic_environment_acute,
                hazardous_to_the_aquatic_environment_long_term=stmt.excluded.hazardous_to_the_aquatic_environment_long_term,
                hazardous_to_the_ozone_layer=stmt.excluded.hazardous_to_the_ozone_layer,
                deleted_at=stmt.excluded.deleted_at,
            ),
        )
        ghs_list = []
        for ghs in obj_in:
            id = ghs.id
            if id == 0:
                seq = Sequence("sds_section2_ghs_id_seq", start=1)
                id = db.execute(seq)
            ghs_list.append(
                dict(
                    id=id,
                    sds_id=ghs.sds_id,
                    sds_product_id=ghs.sds_product_id,
                    explosives=ghs.explosives,
                    flammable_gases=ghs.flammable_gases,
                    aerosols=ghs.aerosols,
                    oxidizing_gases=ghs.oxidizing_gases,
                    gases_under_pressure=ghs.gases_under_pressure,
                    flammable_liquids=ghs.flammable_liquids,
                    flammable_solids=ghs.flammable_solids,
                    self_reactive=ghs.self_reactive,
                    pyrophoric_liquids=ghs.pyrophoric_liquids,
                    pyrophoric_solids=ghs.pyrophoric_solids,
                    self_heating=ghs.self_heating,
                    substances_and_mixtures=ghs.substances_and_mixtures,
                    oxidizing_liquids=ghs.oxidizing_liquids,
                    oxidizing_solids=ghs.oxidizing_solids,
                    organic_peroxides=ghs.organic_peroxides,
                    corrosive_to_metals=ghs.corrosive_to_metals,
                    desensitized_explosives=ghs.desensitized_explosives,
                    acute_toxicity_oral=ghs.acute_toxicity_oral,
                    acute_toxicity_dermal=ghs.acute_toxicity_dermal,
                    acute_toxicity_inhalation_gases=ghs.acute_toxicity_inhalation_gases,
                    acute_toxicity_inhalation_vapours=ghs.acute_toxicity_inhalation_vapours,
                    acute_toxicity_inhalation_dusts=ghs.acute_toxicity_inhalation_dusts,
                    acute_toxicity_inhalation_mists=ghs.acute_toxicity_inhalation_mists,
                    skin_corrosion_irritation=ghs.skin_corrosion_irritation,
                    serious_eye_damage_irritation=ghs.serious_eye_damage_irritation,
                    respiratory_sensitization=ghs.respiratory_sensitization,
                    skin_sensitization=ghs.skin_sensitization,
                    germ_cell_mutagenicity=ghs.germ_cell_mutagenicity,
                    carcinogenicity=ghs.carcinogenicity,
                    aspiration_hazard=ghs.aspiration_hazard,
                    hazardous_to_the_aquatic_environment_acute=(
                        ghs.hazardous_to_the_aquatic_environment_acute
                    ),
                    hazardous_to_the_aquatic_environment_long_term=(
                        ghs.hazardous_to_the_aquatic_environment_long_term
                    ),
                    hazardous_to_the_ozone_layer=ghs.hazardous_to_the_ozone_layer,
                    deleted_at=ghs.deleted_at,
                )
            )

        db.execute(update_stmt, ghs_list)
        db.flush()

        ghs_list = [
            SdsSection2Ghs(
                id=ghs.id,
                sds_id=sds_id,
                sds_product_id=ghs.sds_product_id,
                explosives=ghs.explosives,
                flammable_gases=ghs.flammable_gases,
                aerosols=ghs.aerosols,
                oxidizing_gases=ghs.oxidizing_gases,
                gases_under_pressure=ghs.gases_under_pressure,
                flammable_liquids=ghs.flammable_liquids,
                flammable_solids=ghs.flammable_solids,
                self_reactive=ghs.self_reactive,
                pyrophoric_liquids=ghs.pyrophoric_liquids,
                pyrophoric_solids=ghs.pyrophoric_solids,
                self_heating=ghs.self_heating,
                substances_and_mixtures=ghs.substances_and_mixtures,
                oxidizing_liquids=ghs.oxidizing_liquids,
                oxidizing_solids=ghs.oxidizing_solids,
                organic_peroxides=ghs.organic_peroxides,
                corrosive_to_metals=ghs.corrosive_to_metals,
                desensitized_explosives=ghs.desensitized_explosives,
                acute_toxicity_oral=ghs.acute_toxicity_oral,
                acute_toxicity_dermal=ghs.acute_toxicity_dermal,
                acute_toxicity_inhalation_gases=ghs.acute_toxicity_inhalation_gases,
                acute_toxicity_inhalation_vapours=ghs.acute_toxicity_inhalation_vapours,
                acute_toxicity_inhalation_dusts=ghs.acute_toxicity_inhalation_dusts,
                acute_toxicity_inhalation_mists=ghs.acute_toxicity_inhalation_mists,
                skin_corrosion_irritation=ghs.skin_corrosion_irritation,
                serious_eye_damage_irritation=ghs.serious_eye_damage_irritation,
                respiratory_sensitization=ghs.respiratory_sensitization,
                skin_sensitization=ghs.skin_sensitization,
                germ_cell_mutagenicity=ghs.germ_cell_mutagenicity,
                carcinogenicity=ghs.carcinogenicity,
                aspiration_hazard=ghs.aspiration_hazard,
                hazardous_to_the_aquatic_environment_acute=(
                    ghs.hazardous_to_the_aquatic_environment_acute
                ),
                hazardous_to_the_aquatic_environment_long_term=(
                    ghs.hazardous_to_the_aquatic_environment_long_term
                ),
                hazardous_to_the_ozone_layer=ghs.hazardous_to_the_ozone_layer,
                deleted_at=ghs.deleted_at,
            )
            for ghs in obj_in
        ]

        return ghs_list

    def update_section2_label(
        self, db: Session, sds_id: str, obj_in: List[SdsSection2LabelUpdate],
    ) -> List[SdsSection2Label]:
        if len(obj_in) == 0:
            return []

        stmt = insert(SdsSection2Label)
        update_stmt = stmt.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt.excluded.sds_id,
                sds_product_id=stmt.excluded.sds_product_id,
                bomb=stmt.excluded.bomb,
                fire=stmt.excluded.fire,
                fire_circle=stmt.excluded.fire_circle,
                gas=stmt.excluded.gas,
                toxic=stmt.excluded.toxic,
                corrosion=stmt.excluded.corrosion,
                exclamation=stmt.excluded.exclamation,
                health=stmt.excluded.health,
                environment=stmt.excluded.environment,
                signal_words=stmt.excluded.signal_words,
                deleted_at=stmt.excluded.deleted_at,
            ),
        )
        label_list = []
        for label in obj_in:
            id = label.id
            if id == 0:
                seq = Sequence("sds_section2_label_id_seq", start=1)
                id = db.execute(seq)
            label_list.append(
                dict(
                    id=id,
                    sds_id=label.sds_id,
                    sds_product_id=label.sds_product_id,
                    bomb=label.bomb,
                    fire=label.fire,
                    fire_circle=label.fire_circle,
                    gas=label.gas,
                    toxic=label.toxic,
                    corrosion=label.corrosion,
                    exclamation=label.exclamation,
                    health=label.health,
                    environment=label.environment,
                    signal_words=label.signal_words,
                    deleted_at=label.deleted_at,
                )
            )

        db.execute(update_stmt, label_list)
        db.flush()

        label_list = [
            SdsSection2Label(
                id=label.id,
                sds_id=sds_id,
                sds_product_id=label.sds_product_id,
                bomb=label.bomb,
                fire=label.fire,
                fire_circle=label.fire_circle,
                gas=label.gas,
                toxic=label.toxic,
                corrosion=label.corrosion,
                exclamation=label.exclamation,
                health=label.health,
                environment=label.environment,
                signal_words=label.signal_words,
                deleted_at=label.deleted_at,
            )
            for label in obj_in
        ]

        return label_list

    def update_section2_reproductive_toxicity(
        self,
        db: Session,
        sds_id: str,
        obj_in: List[SdsSection2GhsReproductiveToxicityUpdate],
    ) -> List[SdsSection2GhsReproductiveToxicity]:
        if len(obj_in) == 0:
            return []

        stmt = insert(SdsSection2GhsReproductiveToxicity)
        update_stmt = stmt.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt.excluded.sds_id,
                sds_product_id=stmt.excluded.sds_product_id,
                text=stmt.excluded.text,
                deleted_at=stmt.excluded.deleted_at,
            ),
        )
        toxicity_list = []
        for toxicity in obj_in:
            id = toxicity.id
            if id == 0:
                seq = Sequence("sds_section2_ghs_reproductive_toxicity_id_seq", start=1)
                id = db.execute(seq)
            toxicity_list.append(
                dict(
                    id=id,
                    sds_id=toxicity.sds_id,
                    sds_product_id=toxicity.sds_product_id,
                    text=toxicity.text,
                    deleted_at=toxicity.deleted_at,
                )
            )

        db.execute(update_stmt, toxicity_list)
        db.flush()

        toxicity_list = [
            SdsSection2GhsReproductiveToxicity(
                id=toxicity.id,
                sds_id=toxicity.sds_id,
                sds_product_id=toxicity.sds_product_id,
                text=toxicity.text,
                deleted_at=toxicity.deleted_at,
            )
            for toxicity in obj_in
        ]

        return toxicity_list

    def update_section2_single_exposures(
        self,
        db: Session,
        sds_id: str,
        obj_in: List[SdsSection2GhsToxicitySingleExposureUpdate],
    ) -> List[SdsSection2GhsToxicitySingleExposure]:
        if len(obj_in) == 0:
            return []

        stmt = insert(SdsSection2GhsToxicitySingleExposure)
        update_stmt = stmt.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt.excluded.sds_id,
                sds_product_id=stmt.excluded.sds_product_id,
                text=stmt.excluded.text,
                deleted_at=stmt.excluded.deleted_at,
            ),
        )
        toxicity_list = []
        for toxicity in obj_in:
            id = toxicity.id
            if id == 0:
                seq = Sequence(
                    "sds_section2_ghs_toxicity_single_exposure_id_seq", start=1
                )
                id = db.execute(seq)
            toxicity_list.append(
                dict(
                    id=id,
                    sds_id=toxicity.sds_id,
                    sds_product_id=toxicity.sds_product_id,
                    text=toxicity.text,
                    deleted_at=toxicity.deleted_at,
                )
            )

        db.execute(update_stmt, toxicity_list)
        db.flush()

        toxicity_list = [
            SdsSection2GhsToxicitySingleExposure(
                id=toxicity.id,
                sds_id=toxicity.sds_id,
                sds_product_id=toxicity.sds_product_id,
                text=toxicity.text,
                deleted_at=toxicity.deleted_at,
            )
            for toxicity in obj_in
        ]

        return toxicity_list

    def update_section2_repeated_exposures(
        self,
        db: Session,
        sds_id: str,
        obj_in: List[SdsSection2GhsToxicityRepeatedExposureUpdate],
    ) -> List[SdsSection2GhsToxicityRepeatedExposure]:
        if len(obj_in) == 0:
            return []

        stmt = insert(SdsSection2GhsToxicityRepeatedExposure)
        update_stmt = stmt.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt.excluded.sds_id,
                sds_product_id=stmt.excluded.sds_product_id,
                text=stmt.excluded.text,
                deleted_at=stmt.excluded.deleted_at,
            ),
        )

        toxicity_list = []
        for toxicity in obj_in:
            id = toxicity.id
            if id == 0:
                seq = Sequence(
                    "sds_section2_ghs_toxicity_repeated_exposure_id_seq", start=1
                )
                id = db.execute(seq)
            toxicity_list.append(
                dict(
                    id=id,
                    sds_id=toxicity.sds_id,
                    sds_product_id=toxicity.sds_product_id,
                    text=toxicity.text,
                    deleted_at=toxicity.deleted_at,
                )
            )

        db.execute(update_stmt, toxicity_list)
        db.flush()

        toxicity_list = [
            SdsSection2GhsToxicityRepeatedExposure(
                id=toxicity.id,
                sds_id=sds_id,
                sds_product_id=toxicity.sds_product_id,
                text=toxicity.text,
                deleted_at=toxicity.deleted_at,
            )
            for toxicity in obj_in
        ]
        return toxicity_list

    def update_section3(
        self, db: Session, sds_id: str, obj_in: List[SdsSection3Update],
    ) -> List[SdsSection3]:
        if len(obj_in) == 0:
            return []

        db.query(SdsSection3Cas).filter(SdsSection3Cas.sds_id == sds_id).delete()
        db.flush()

        stmt = insert(SdsSection3)
        update_stmt = stmt.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt.excluded.sds_id,
                sds_product_id=stmt.excluded.sds_product_id,
                composition=stmt.excluded.composition,
                deleted_at=stmt.excluded.deleted_at,
            ),
        )

        stmt = insert(SdsSection3Material)
        update_stmt_material = stmt.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt.excluded.sds_id,
                sds_section3_id=stmt.excluded.sds_section3_id,
                material_name=stmt.excluded.material_name,
                concentration=stmt.excluded.concentration,
                encs_number=stmt.excluded.encs_number,
                ishl_number=stmt.excluded.ishl_number,
                concentration_inequarity_sign_min=stmt.excluded.concentration_inequarity_sign_min,
                concentration_inequarity_sign_max=stmt.excluded.concentration_inequarity_sign_max,
                concentration_unit=stmt.excluded.concentration_unit,
                concentration_min=stmt.excluded.concentration_min,
                concentration_max=stmt.excluded.concentration_max,
                deleted_at=stmt.excluded.deleted_at,
            ),
        )

        stmt_cas = insert(SdsSection3Cas)
        update_stmt_cas = stmt_cas.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_cas.excluded.sds_id,
                sds_section3_material_id=stmt_cas.excluded.sds_section3_material_id,
                cas_number=stmt_cas.excluded.cas_number,
                deleted_at=stmt_cas.excluded.deleted_at,
            ),
        )

        sds_section3_list = []
        sds_section3_material_list = []
        cas_list = []

        for section3 in obj_in:
            section3_id = section3.id
            if section3_id == 0:
                seq_section3 = Sequence("sds_section3_id_seq", start=1)
                section3_id = db.execute(seq_section3)
            sds_section3_list.append(
                dict(
                    id=section3_id,
                    sds_id=sds_id,
                    sds_product_id=section3.sds_product_id,
                    composition=section3.composition,
                    deleted_at=section3.deleted_at,
                )
            )

            for material in section3.material_list:
                material_id = material.id
                if material_id == 0:
                    seq_section3_material = Sequence("sds_section3_material_id_seq", start=1)
                    material_id = db.execute(seq_section3_material)
                sds_section3_material_list.append(
                    dict(
                        id=material_id,
                        sds_id=sds_id,
                        sds_section3_id=section3_id,
                        material_name=material.material_name,
                        concentration=material.concentration,
                        encs_number=material.encs_number,
                        ishl_number=material.ishl_number,
                        concentration_inequarity_sign_min=material.concentration_inequarity_sign_min,
                        concentration_inequarity_sign_max=material.concentration_inequarity_sign_max,
                        concentration_unit=material.concentration_unit,
                        concentration_min=material.concentration_min,
                        concentration_max=material.concentration_max,
                        deleted_at=material.deleted_at,
                    )
                )
                for cas in material.cas_list:
                    seq_cas = Sequence("sds_section3_cas_id_seq", start=1)
                    cas_id = db.execute(seq_cas)

                    cas_list.append(
                        dict(
                            id=cas_id,
                            sds_id=sds_id,
                            sds_section3_material_id=material_id,
                            cas_number=cas.cas_number,
                            deleted_at=cas.deleted_at,
                        )
                    )

        if len(sds_section3_list) > 0:
            db.execute(update_stmt, sds_section3_list)
            db.flush()

        if len(sds_section3_material_list) > 0:
            db.execute(update_stmt_material, sds_section3_material_list)
            db.flush()

        if len(cas_list) > 0:
            db.execute(update_stmt_cas, cas_list)
            db.flush()

        section3_list = [
            SdsSection3(
                id=section3.id,
                sds_id=section3.sds_id,
                sds_product_id=section3.sds_product_id,
                composition=section3.composition,
                deleted_at=section3.deleted_at,
                material_list=[
                    SdsSection3Material(
                        id=material.id,
                        sds_id=sds_id,
                        sds_section3_id=material.sds_section3_id,
                        material_name=material.material_name,
                        concentration=material.concentration,
                        encs_number=material.encs_number,
                        ishl_number=material.ishl_number,
                        concentration_inequarity_sign_min=material.concentration_inequarity_sign_min,
                        concentration_inequarity_sign_max=material.concentration_inequarity_sign_max,
                        concentration_unit=material.concentration_unit,
                        concentration_min=material.concentration_min,
                        concentration_max=material.concentration_max,
                        deleted_at=material.deleted_at,
                        cas_list=[
                            SdsSection3Cas(
                                id=c.id,
                                sds_id=sds_id,
                                sds_section3_material_id=c.sds_section3_material_id,
                                cas_number=c.cas_number,
                                deleted_at=c.deleted_at,
                            )
                            for c in material.cas_list
                        ],
                    )
                    for material in section3.material_list
                ]
            )
            for section3 in obj_in
        ]
        return section3_list

    def update_section8(
        self, db: Session, sds_id: str, obj_in: List[SdsSection8Update],
    ) -> List[SdsSection8]:
        if len(obj_in) == 0:
            return []

        stmt = insert(SdsSection8)
        update_stmt = stmt.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt.excluded.sds_id,
                skin_protection=stmt.excluded.skin_protection,
                deleted_at=stmt.excluded.deleted_at,
            ),
        )

        sds_section8_list = []
        for section8 in obj_in:
            id = section8.id
            if id == 0:
                seq = Sequence("sds_section8_id_seq", start=1)
                id = db.execute(seq)
            sds_section8_list.append(
                dict(
                    id=id,
                    sds_id=section8.sds_id,
                    skin_protection=section8.skin_protection,
                    deleted_at=section8.deleted_at,
                )
            )

        db.execute(update_stmt, sds_section8_list)
        db.flush()

        sds_section8_list = [
            SdsSection8(
                id=section8.id,
                sds_id=sds_id,
                skin_protection=section8.skin_protection,
                deleted_at=section8.deleted_at,
            )
            for section8 in obj_in
        ]

        return sds_section8_list

    def update_section8_acgih(
        self, db: Session, sds_id: str, obj_in: List[SdsSection8ACGIHUpdate],
    ) -> List[SdsSection8ACGIH]:
        if len(obj_in) == 0:
            return []

        db.query(SdsSection8ACGIHCas).filter(
            SdsSection8ACGIHCas.sds_id == sds_id
        ).delete()
        db.flush()

        stmt_section8 = insert(SdsSection8ACGIH)
        update_stmt_section8 = stmt_section8.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_section8.excluded.sds_id,
                sds_product_id=stmt_section8.excluded.sds_product_id,
                category=stmt_section8.excluded.category,
                concentration=stmt_section8.excluded.concentration,
                concentration_note=stmt_section8.excluded.concentration_note,
                concentration_unit=stmt_section8.excluded.concentration_unit,
                amount=stmt_section8.excluded.amount,
                amount_note=stmt_section8.excluded.amount_note,
                amount_unit=stmt_section8.excluded.amount_unit,
                other=stmt_section8.excluded.other,
                deleted_at=stmt_section8.excluded.deleted_at,
            ),
        )

        stmt_material = insert(SdsSection8ACGIHMaterial)
        update_stmt_material = stmt_material.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_material.excluded.sds_id,
                sds_section8_acgih_id=stmt_material.excluded.sds_section8_acgih_id,
                material_name=stmt_material.excluded.material_name,
                deleted_at=stmt_material.excluded.deleted_at,
            ),
        )

        stmt_cas = insert(SdsSection8ACGIHCas)
        update_stmt_cas = stmt_cas.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_cas.excluded.sds_id,
                sds_section8_acgih_material_id=stmt_cas.excluded.sds_section8_acgih_material_id,
                cas_number=stmt_cas.excluded.cas_number,
                deleted_at=stmt_cas.excluded.deleted_at,
            ),
        )

        sds_section8_acgih_list = []
        material_list = []
        cas_list = []
        for section8 in obj_in:
            section8_id = section8.id
            if section8_id == 0:
                seq_section8 = Sequence("sds_section8_acgih_id_seq", start=1)
                section8_id = db.execute(seq_section8)
            sds_section8_acgih_list.append(
                dict(
                    id=section8_id,
                    sds_id=sds_id,
                    sds_product_id=section8.sds_product_id,
                    category=section8.category,
                    concentration=section8.concentration,
                    concentration_note=section8.concentration_note,
                    concentration_unit=section8.concentration_unit,
                    amount=section8.amount,
                    amount_note=section8.amount_note,
                    amount_unit=section8.amount_unit,
                    other=section8.other,
                    deleted_at=section8.deleted_at,
                )
            )
            for material in section8.material_list:
                material_id = material.id
                if material_id == 0:
                    seq_material = Sequence(
                        "sds_section8_acgih_material_id_seq", start=1
                    )
                    material_id = db.execute(seq_material)
                material_list.append(
                    dict(
                        id=material_id,
                        sds_id=sds_id,
                        sds_section8_acgih_id=section8_id,
                        material_name=material.material_name,
                        deleted_at=material.deleted_at,
                    )
                )
                for cas in material.cas_list:
                    seq_cas = Sequence("sds_section8_acgih_cas_id_seq", start=1)
                    cas_id = db.execute(seq_cas)
                    cas_list.append(
                        dict(
                            id=cas_id,
                            sds_id=sds_id,
                            sds_section8_acgih_material_id=material_id,
                            cas_number=cas.cas_number,
                            deleted_at=cas.deleted_at,
                        )
                    )

        db.execute(update_stmt_section8, sds_section8_acgih_list)
        db.flush()

        if len(material_list) > 0:
            db.execute(update_stmt_material, material_list)
            db.flush()

        if len(cas_list) > 0:
            db.execute(update_stmt_cas, cas_list)
            db.flush()

        sds_section8_acgih_list = [
            SdsSection8ACGIH(
                id=section8.id,
                sds_id=sds_id,
                sds_product_id=section8.sds_product_id,
                category=section8.category,
                concentration=section8.concentration,
                concentration_note=section8.concentration_note,
                concentration_unit=section8.concentration_unit,
                amount=section8.amount,
                amount_note=section8.amount_note,
                amount_unit=section8.amount_unit,
                other=section8.other,
                deleted_at=section8.deleted_at,
                material_list=[
                    SdsSection8ACGIHMaterial(
                        id=material.id,
                        sds_id=sds_id,
                        sds_section8_acgih_id=material.sds_section8_acgih_id,
                        material_name=material.material_name,
                        deleted_at=material.deleted_at,
                        cas_list=[
                            SdsSection8ACGIHCas(
                                id=cas.id,
                                sds_id=sds_id,
                                sds_section8_acgih_material_id=cas.sds_section8_acgih_material_id,
                                cas_number=cas.cas_number,
                                deleted_at=cas.deleted_at,
                            )
                            for cas in material.cas_list
                        ],
                    )
                    for material in section8.material_list
                ],
            )
            for section8 in obj_in
        ]
        return sds_section8_acgih_list

    def update_section8_jsoh(
        self, db: Session, sds_id: str, obj_in: List[SdsSection8JSOHUpdate],
    ) -> List[SdsSection8JSOH]:
        if len(obj_in) == 0:
            return []

        db.query(SdsSection8JSOHCas).filter(
            SdsSection8JSOHCas.sds_id == sds_id
        ).delete()
        db.flush()

        stmt_section8 = insert(SdsSection8JSOH)
        update_stmt = stmt_section8.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_section8.excluded.sds_id,
                sds_product_id=stmt_section8.excluded.sds_product_id,
                category_concentration=stmt_section8.excluded.category_concentration,
                category_dust=stmt_section8.excluded.category_dust,
                category_dust_respirable=stmt_section8.excluded.category_dust_respirable,
                concentration=stmt_section8.excluded.concentration,
                concentration_note=stmt_section8.excluded.concentration_note,
                concentration_unit=stmt_section8.excluded.concentration_unit,
                amount=stmt_section8.excluded.amount,
                amount_note=stmt_section8.excluded.amount_note,
                amount_unit=stmt_section8.excluded.amount_unit,
                other=stmt_section8.excluded.other,
                deleted_at=stmt_section8.excluded.deleted_at,
            ),
        )

        stmt_material = insert(SdsSection8JSOHMaterial)
        update_stmt_material = stmt_material.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_material.excluded.sds_id,
                sds_section8_jsoh_id=stmt_material.excluded.sds_section8_jsoh_id,
                material_name=stmt_material.excluded.material_name,
                deleted_at=stmt_material.excluded.deleted_at,
            ),
        )

        stmt_cas = insert(SdsSection8JSOHCas)
        update_stmt_cas = stmt_cas.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_cas.excluded.sds_id,
                sds_section8_jsoh_material_id=stmt_cas.excluded.sds_section8_jsoh_material_id,
                cas_number=stmt_cas.excluded.cas_number,
                deleted_at=stmt_cas.excluded.deleted_at,
            ),
        )

        sds_section8_jsoh_list = []
        material_list = []
        cas_list = []
        for section8 in obj_in:
            section8_id = section8.id
            if section8_id == 0:
                section8_seq = Sequence("sds_section8_jsoh_id_seq", start=1)
                section8_id = db.execute(section8_seq)
            sds_section8_jsoh_list.append(
                dict(
                    id=section8_id,
                    sds_id=sds_id,
                    sds_product_id=section8.sds_product_id,
                    category_concentration=section8.category_concentration,
                    category_dust=section8.category_dust,
                    category_dust_respirable=section8.category_dust_respirable,
                    concentration=section8.concentration,
                    concentration_note=section8.concentration_note,
                    concentration_unit=section8.concentration_unit,
                    amount=section8.amount,
                    amount_note=section8.amount_note,
                    amount_unit=section8.amount_unit,
                    other=section8.other,
                    deleted_at=section8.deleted_at,
                )
            )
            for material in section8.material_list:
                material_id = material.id
                if material_id == 0:
                    material_seq = Sequence(
                        "sds_section8_jsoh_material_id_seq", start=1
                    )
                    material_id = db.execute(material_seq)
                material_list.append(
                    dict(
                        id=material_id,
                        sds_id=sds_id,
                        sds_section8_jsoh_id=section8_id,
                        material_name=material.material_name,
                        deleted_at=material.deleted_at,
                    )
                )

                for cas in material.cas_list:
                    cas_seq = Sequence("sds_section8_jsoh_cas_id_seq", start=1)
                    cas_id = db.execute(cas_seq)
                    cas_list.append(
                        dict(
                            id=cas_id,
                            sds_id=sds_id,
                            sds_section8_jsoh_material_id=material_id,
                            cas_number=cas.cas_number,
                            deleted_at=cas.deleted_at,
                        )
                    )
        db.execute(update_stmt, sds_section8_jsoh_list)
        db.flush()

        if len(material_list) > 0:
            db.execute(update_stmt_material, material_list)
            db.flush()
        if len(cas_list) > 0:
            db.execute(update_stmt_cas, cas_list)
            db.flush()

        sds_section8_jsoh_list = [
            SdsSection8JSOH(
                id=section8.id,
                sds_id=sds_id,
                sds_product_id=section8.sds_product_id,
                category_concentration=section8.category_concentration,
                category_dust=section8.category_dust,
                category_dust_respirable=section8.category_dust_respirable,
                concentration=section8.concentration,
                concentration_note=section8.concentration_note,
                concentration_unit=section8.concentration_unit,
                amount=section8.amount,
                amount_note=section8.amount_note,
                amount_unit=section8.amount_unit,
                other=section8.other,
                deleted_at=section8.deleted_at,
                material_list=[
                    SdsSection8JSOHMaterial(
                        id=material.id,
                        sds_id=sds_id,
                        sds_section8_jsoh_id=material.sds_section8_jsoh_id,
                        material_name=material.material_name,
                        deleted_at=material.deleted_at,
                        cas_list=[
                            SdsSection8JSOHCas(
                                id=cas.id,
                                sds_id=sds_id,
                                sds_section8_jsoh_material_id=cas.sds_section8_jsoh_material_id,
                                cas_number=cas.cas_number,
                                deleted_at=cas.deleted_at,
                            )
                            for cas in material.cas_list
                        ],
                    )
                    for material in section8.material_list
                ],
            )
            for section8 in obj_in
        ]

        return sds_section8_jsoh_list

    def update_section8_dnel_dmel(
        self, db: Session, sds_id: str, obj_in: List[SdsSection8DNELDMELUpdate],
    ) -> List[SdsSection8DNELDMEL]:
        if len(obj_in) == 0:
            return []

        db.query(SdsSection8DNELDMELCas).filter(
            SdsSection8DNELDMELCas.sds_id == sds_id
        ).delete()
        db.flush()

        stmt_section8 = insert(SdsSection8DNELDMEL)
        update_stmt = stmt_section8.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_section8.excluded.sds_id,
                sds_product_id=stmt_section8.excluded.sds_product_id,
                category_user=stmt_section8.excluded.category_user,
                category_term=stmt_section8.excluded.category_term,
                category_dust_route=stmt_section8.excluded.category_dust_route,
                category_measurement=stmt_section8.excluded.category_measurement,
                concentration=stmt_section8.excluded.concentration,
                concentration_note=stmt_section8.excluded.concentration_note,
                concentration_unit=stmt_section8.excluded.concentration_unit,
                amount=stmt_section8.excluded.amount,
                amount_note=stmt_section8.excluded.amount_note,
                amount_unit=stmt_section8.excluded.amount_unit,
                other=stmt_section8.excluded.other,
                deleted_at=stmt_section8.excluded.deleted_at,
            ),
        )

        stmt_material = insert(SdsSection8DNELDMELMaterial)
        update_stmt_material = stmt_material.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_material.excluded.sds_id,
                sds_section8_dnel_dmel_id=stmt_material.excluded.sds_section8_dnel_dmel_id,
                material_name=stmt_material.excluded.material_name,
                deleted_at=stmt_material.excluded.deleted_at,
            ),
        )

        stmt_cas = insert(SdsSection8DNELDMELCas)
        update_stmt_cas = stmt_cas.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_cas.excluded.sds_id,
                sds_section8_dnel_dmel_material_id=stmt_cas.excluded.sds_section8_dnel_dmel_material_id,
                cas_number=stmt_cas.excluded.cas_number,
                deleted_at=stmt_cas.excluded.deleted_at,
            ),
        )

        sds_section8_dnel_dmel_list = []
        material_list = []
        cas_list = []

        for section8 in obj_in:
            section8_id = section8.id
            if section8_id == 0:
                seq_section8 = Sequence("sds_section8_dnel_dmel_id_seq", start=1)
                section8_id = db.execute(seq_section8)
            sds_section8_dnel_dmel_list.append(
                dict(
                    id=section8_id,
                    sds_id=sds_id,
                    sds_product_id=section8.sds_product_id,
                    category_user=section8.category_user,
                    category_term=section8.category_term,
                    category_dust_route=section8.category_dust_route,
                    category_measurement=section8.category_measurement,
                    concentration=section8.concentration,
                    concentration_note=section8.concentration_note,
                    concentration_unit=section8.concentration_unit,
                    amount=section8.amount,
                    amount_note=section8.amount_note,
                    amount_unit=section8.amount_unit,
                    other=section8.other,
                    deleted_at=section8.deleted_at,
                )
            )
            for material in section8.material_list:
                material_id = material.id
                if material_id == 0:
                    seq_material = Sequence(
                        "sds_section8_dnel_dmel_material_id_seq", start=1
                    )
                    material_id = db.execute(seq_material)
                material_list.append(
                    dict(
                        id=material_id,
                        sds_id=sds_id,
                        sds_section8_dnel_dmel_id=section8_id,
                        material_name=material.material_name,
                        deleted_at=material.deleted_at,
                    )
                )
                for cas in material.cas_list:
                    seq_cas = Sequence("sds_section8_dnel_dmel_cas_id_seq", start=1)
                    cas_id = db.execute(seq_cas)
                    cas_list.append(
                        dict(
                            id=cas_id,
                            sds_id=sds_id,
                            sds_section8_dnel_dmel_material_id=material_id,
                            cas_number=cas.cas_number,
                            deleted_at=cas.deleted_at,
                        )
                    )

        db.execute(update_stmt, sds_section8_dnel_dmel_list)
        db.flush()

        if len(material_list) > 0:
            db.execute(update_stmt_material, material_list)
            db.flush()

        if len(cas_list) > 0:
            db.execute(update_stmt_cas, cas_list)
            db.flush()

        sds_section8_dnel_dmel_list = [
            SdsSection8DNELDMEL(
                id=section8.id,
                sds_id=sds_id,
                sds_product_id=section8.sds_product_id,
                category_user=section8.category_user,
                category_term=section8.category_term,
                category_dust_route=section8.category_dust_route,
                category_measurement=section8.category_measurement,
                concentration=section8.concentration,
                concentration_note=section8.concentration_note,
                concentration_unit=section8.concentration_unit,
                amount=section8.amount,
                amount_note=section8.amount_note,
                amount_unit=section8.amount_unit,
                other=section8.other,
                deleted_at=section8.deleted_at,
                material_list=[
                    SdsSection8DNELDMELMaterial(
                        id=material.id,
                        sds_id=sds_id,
                        sds_section8_dnel_dmel_id=material.sds_section8_dnel_dmel_id,
                        material_name=material.material_name,
                        deleted_at=material.deleted_at,
                        cas_list=[
                            SdsSection8DNELDMELCas(
                                id=cas.id,
                                sds_id=sds_id,
                                sds_section8_dnel_dmel_material_id=cas.sds_section8_dnel_dmel_material_id,
                                cas_number=cas.cas_number,
                                deleted_at=cas.deleted_at,
                            )
                            for cas in material.cas_list
                        ],
                    )
                    for material in section8.material_list
                ],
            )
            for section8 in obj_in
        ]

        return sds_section8_dnel_dmel_list

    def update_section9(
        self, db: Session, sds_id: str, obj_in: List[SdsSection9Update],
    ) -> List[SdsSection9]:
        if len(obj_in) == 0:
            return []

        stmt_flash_point = insert(SdsSection9FlashPoint)
        update_stmt_flash_point = stmt_flash_point.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_flash_point.excluded.sds_id,
                sds_section9_id=stmt_flash_point.excluded.sds_section9_id,
                flash_point=stmt_flash_point.excluded.flash_point,
                flash_point_unit=stmt_flash_point.excluded.flash_point_unit,
                flash_point_min=stmt_flash_point.excluded.flash_point_min,
                flash_point_max=stmt_flash_point.excluded.flash_point_max,
                flash_point_inequarity_sign_min=stmt_flash_point.excluded.flash_point_inequarity_sign_min,
                flash_point_inequarity_sign_max=stmt_flash_point.excluded.flash_point_inequarity_sign_max,
                measurement_method=stmt_flash_point.excluded.measurement_method,
                deleted_at=stmt_flash_point.excluded.deleted_at,
            ),
        )

        stmt_boiling_point = insert(SdsSection9BoilingPoint)
        update_stmt_boiling_point = stmt_boiling_point.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_boiling_point.excluded.sds_id,
                sds_section9_id=stmt_boiling_point.excluded.sds_section9_id,
                boiling_point=stmt_boiling_point.excluded.boiling_point,
                boiling_point_unit=stmt_boiling_point.excluded.boiling_point_unit,
                boiling_point_min=stmt_boiling_point.excluded.boiling_point_min,
                boiling_point_max=stmt_boiling_point.excluded.boiling_point_max,
                boiling_point_inequarity_sign_min=stmt_boiling_point.excluded.boiling_point_inequarity_sign_min,
                boiling_point_inequarity_sign_max=stmt_boiling_point.excluded.boiling_point_inequarity_sign_max,
                measurement_method=stmt_boiling_point.excluded.measurement_method,
                deleted_at=stmt_boiling_point.excluded.deleted_at,
            ),
        )

        stmt = insert(SdsSection9)
        update_stmt = stmt.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt.excluded.sds_id,
                sds_product_id=stmt.excluded.sds_product_id,
                condition=stmt.excluded.condition,
                flash_point=stmt.excluded.flash_point,
                physical_condition=stmt.excluded.physical_condition,
                form=stmt.excluded.form,
                measurement_method=stmt.excluded.measurement_method,
                deleted_at=stmt.excluded.deleted_at,
            ),
        )

        sds_section9_boiling_point_list = []
        sds_section9_flash_point_list = []
        sds_section9_list = []
        for section9 in obj_in:
            id = section9.id
            if id == 0:
                seq = Sequence("sds_section9_id_seq", start=1)
                id = db.execute(seq)
            sds_section9_list.append(
                dict(
                    id=id,
                    sds_id=sds_id,
                    sds_product_id=section9.sds_product_id,
                    condition=section9.condition,
                    flash_point=section9.flash_point,
                    physical_condition=section9.physical_condition,
                    form=section9.form,
                    measurement_method=section9.measurement_method,
                    deleted_at=section9.deleted_at,
                )
            )
            for flash_point in section9.flash_point_list:
                flash_point_id = flash_point.id
                if flash_point_id == 0:
                    seq_flash_point = Sequence("sds_section9_flash_point_id_seq", start=1)
                    flash_point_id = db.execute(seq_flash_point)
                sds_section9_flash_point_list.append(
                    dict(
                        id=flash_point_id,
                        sds_id=sds_id,
                        sds_section9_id=id,
                        flash_point=flash_point.flash_point,
                        flash_point_unit=flash_point.flash_point_unit,
                        flash_point_min=flash_point.flash_point_min,
                        flash_point_max=flash_point.flash_point_max,
                        flash_point_inequarity_sign_min=flash_point.flash_point_inequarity_sign_min,
                        flash_point_inequarity_sign_max=flash_point.flash_point_inequarity_sign_max,
                        measurement_method=flash_point.measurement_method,
                        deleted_at=flash_point.deleted_at,
                    )
                )
            for boiling_point in section9.boiling_point_list:
                boiling_point_id = boiling_point.id
                if boiling_point_id == 0:
                    seq_boiling_point = Sequence("sds_section9_boiling_point_id_seq", start=1)
                    boiling_point_id = db.execute(seq_boiling_point)
                sds_section9_boiling_point_list.append(
                    dict(
                        id=boiling_point_id,
                        sds_id=sds_id,
                        sds_section9_id=id,
                        boiling_point=boiling_point.boiling_point,
                        boiling_point_unit=boiling_point.boiling_point_unit,
                        boiling_point_min=boiling_point.boiling_point_min,
                        boiling_point_max=boiling_point.boiling_point_max,
                        boiling_point_inequarity_sign_min=boiling_point.boiling_point_inequarity_sign_min,
                        boiling_point_inequarity_sign_max=boiling_point.boiling_point_inequarity_sign_max,
                        measurement_method=boiling_point.measurement_method,
                        deleted_at=boiling_point.deleted_at,
                    )
                )

        db.execute(update_stmt, sds_section9_list)
        db.flush()
        if len(sds_section9_flash_point_list) > 0:
            db.execute(update_stmt_flash_point, sds_section9_flash_point_list)
            db.flush()

        if len(sds_section9_boiling_point_list) > 0:
            db.execute(update_stmt_boiling_point, sds_section9_boiling_point_list)
            db.flush()
        sds_section9_list = [
            SdsSection9(
                id=section9.id,
                sds_id=sds_id,
                sds_product_id=section9.sds_product_id,
                condition=section9.condition,
                flash_point=section9.flash_point,
                physical_condition=section9.physical_condition,
                form=section9.form,
                measurement_method=section9.measurement_method,
                deleted_at=section9.deleted_at,
                flash_point_list=[
                    SdsSection9FlashPoint(
                        id=flash_point.id,
                        sds_id=sds_id,
                        sds_section9_id=flash_point.sds_section9_id,
                        flash_point=flash_point.flash_point,
                        flash_point_unit=flash_point.flash_point_unit,
                        flash_point_min=flash_point.flash_point_min,
                        flash_point_max=flash_point.flash_point_max,
                        flash_point_inequarity_sign_min=flash_point.flash_point_inequarity_sign_min,
                        flash_point_inequarity_sign_max=flash_point.flash_point_inequarity_sign_max,
                        measurement_method=flash_point.measurement_method,
                        deleted_at=flash_point.deleted_at,
                    )
                    for flash_point in section9.flash_point_list
                ],
                boiling_point_list=[
                    SdsSection9BoilingPoint(
                        id=boiling_point.id,
                        sds_id=sds_id,
                        sds_section9_id=boiling_point.sds_section9_id,
                        boiling_point=boiling_point.boiling_point,
                        boiling_point_unit=boiling_point.boiling_point_unit,
                        boiling_point_min=boiling_point.boiling_point_min,
                        boiling_point_max=boiling_point.boiling_point_max,
                        boiling_point_inequarity_sign_min=boiling_point.boiling_point_inequarity_sign_min,
                        boiling_point_inequarity_sign_max=boiling_point.boiling_point_inequarity_sign_max,
                        measurement_method=boiling_point.measurement_method,
                        deleted_at=boiling_point.deleted_at,
                    )
                    for boiling_point in section9.boiling_point_list
                ],
            )
            for section9 in obj_in
        ]

        return sds_section9_list

    def update_section14(
        self, db: Session, sds_id: str, obj_in: SdsSection14Update,
    ) -> SdsSection14:
        section14 = db.query(SdsSection14).filter(SdsSection14.sds_id == sds_id).first()
        if section14 is None:
            raise Exception

        section14.un_number = obj_in.un_number

        db.flush()
        return section14

    def update_section15(
        self, db: Session, sds_id: str, obj_in: List[SdsSection15Update],
    ) -> List[SdsSection15]:
        if len(obj_in) == 0:
            return []

        db.query(SdsSection15Cas).filter(SdsSection15Cas.sds_id == sds_id).delete()
        db.flush()

        stmt = insert(SdsSection15)
        update_stmt = stmt.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt.excluded.sds_id,
                sds_product_id=stmt.excluded.sds_product_id,
                law=stmt.excluded.law,
                regulation1=stmt.excluded.regulation1,
                regulation2=stmt.excluded.regulation2,
                regulation3=stmt.excluded.regulation3,
                regulation4=stmt.excluded.regulation4,
                regulation5=stmt.excluded.regulation5,
                applicable=stmt.excluded.applicable,
                deleted_at=stmt.excluded.deleted_at,
            ),
        )

        stmt_material = insert(SdsSection15Material)
        update_stmt_material = stmt_material.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_material.excluded.sds_id,
                sds_section15_id=stmt_material.excluded.sds_section15_id,
                material_name=stmt_material.excluded.material_name,
                deleted_at=stmt_material.excluded.deleted_at,
            ),
        )

        stmt_cas = insert(SdsSection15Cas)
        update_stmt_cas = stmt_cas.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_cas.excluded.sds_id,
                sds_section15_material_id=stmt_cas.excluded.sds_section15_material_id,
                cas_number=stmt_cas.excluded.cas_number,
                deleted_at=stmt_cas.excluded.deleted_at,
            ),
        )

        sds_section15_list = []
        material_list = []
        cas_list = []

        for section15 in obj_in:
            section15_id = section15.id
            if section15_id == 0:
                seq_section15 = Sequence("sds_section15_id_seq", start=1)
                section15_id = db.execute(seq_section15)
            sds_section15_list.append(
                dict(
                    id=section15_id,
                    sds_id=sds_id,
                    sds_product_id=section15.sds_product_id,
                    law=section15.law,
                    regulation1=section15.regulation1,
                    regulation2=section15.regulation2,
                    regulation3=section15.regulation3,
                    regulation4=section15.regulation4,
                    regulation5=section15.regulation5,
                    applicable=section15.applicable,
                    deleted_at=section15.deleted_at,
                )
            )
            for material in section15.material_list:
                material_id = material.id
                if material_id == 0:
                    seq_material = Sequence("sds_section15_material_id_seq", start=1)
                    material_id = db.execute(seq_material)

                material_list.append(
                    dict(
                        id=material_id,
                        sds_id=sds_id,
                        sds_section15_id=section15_id,
                        material_name=material.material_name,
                        deleted_at=material.deleted_at,
                    )
                )
                for cas in material.cas_list:
                    seq_cas = Sequence("sds_section15_cas_id_seq", start=1)
                    cas_id = db.execute(seq_cas)
                    cas_list.append(
                        dict(
                            id=cas_id,
                            sds_id=sds_id,
                            sds_section15_material_id=material_id,
                            cas_number=cas.cas_number,
                            deleted_at=cas.deleted_at,
                        )
                    )

        db.execute(update_stmt, sds_section15_list)
        db.flush()

        if len(material_list) > 0:
            db.execute(update_stmt_material, material_list)
            db.flush()

        if len(cas_list) > 0:
            db.execute(update_stmt_cas, cas_list)
            db.flush()

        sds_section15_list = [
            SdsSection15(
                id=section15.id,
                sds_id=sds_id,
                sds_product_id=section15.sds_product_id,
                law=section15.law,
                regulation1=section15.regulation1,
                regulation2=section15.regulation2,
                regulation3=section15.regulation3,
                regulation4=section15.regulation4,
                regulation5=section15.regulation5,
                applicable=section15.applicable,
                deleted_at=section15.deleted_at,
                material_list=[
                    SdsSection15Material(
                        id=material.id,
                        sds_id=sds_id,
                        sds_section15_id=material.sds_section15_id,
                        material_name=material.material_name,
                        deleted_at=material.deleted_at,
                        cas_list=[
                            SdsSection15Cas(
                                id=cas.id,
                                sds_id=sds_id,
                                sds_section15_material_id=cas.sds_section15_material_id,
                                cas_number=cas.cas_number,
                                deleted_at=cas.deleted_at,
                            )
                            for cas in material.cas_list
                        ],
                    )
                    for material in section15.material_list
                ],
            )
            for section15 in obj_in
        ]

        return sds_section15_list

    def delete_product(self, db: Session, *, id: int) -> SdsProduct:
        product: SdsProduct = (
            db.query(SdsProduct)
            .filter(SdsProduct.id == id)
            .filter(SdsProduct.deleted_at.is_(None))
            .options(subqueryload(SdsProduct.sds_section2_label))
            .options(subqueryload(SdsProduct.sds_section2_ghs))
            .options(subqueryload(SdsProduct.sds_section2_ghs_reproductive_toxicities))
            .options(
                subqueryload(SdsProduct.sds_section2_ghs_toxicity_repeated_exposures)
            )
            .options(
                subqueryload(SdsProduct.sds_section2_ghs_toxicity_single_exposures)
            )
            .options(
                subqueryload(SdsProduct.sds_section3).options(
                    subqueryload(SdsSection3.material_list).options(
                        subqueryload(SdsSection3Material.cas_list)
                    )
                )
            )
            .options(subqueryload(SdsProduct.sds_section9_list).options(
                subqueryload(SdsSection9.flash_point_list)
            ).options(
                subqueryload(SdsSection9.boiling_point_list)
            ))
            .options(subqueryload(SdsProduct.sds_section1_manufacturers))
            .options(subqueryload(SdsProduct.sds_section1_importers))
            .options(
                subqueryload(SdsProduct.sds_section8_acgih_list).options(
                    subqueryload(SdsSection8ACGIH.material_list).options(
                        subqueryload(SdsSection8ACGIHMaterial.cas_list)
                    )
                )
            )
            .options(
                subqueryload(SdsProduct.sds_section8_dnel_dmel_list).options(
                    subqueryload(SdsSection8DNELDMEL.material_list).options(
                        subqueryload(SdsSection8DNELDMELMaterial.cas_list)
                    )
                )
            )
            .options(
                subqueryload(SdsProduct.sds_section8_jsoh_list).options(
                    subqueryload(SdsSection8JSOH.material_list).options(
                        subqueryload(SdsSection8JSOHMaterial.cas_list)
                    )
                )
            )
            .options(
                subqueryload(SdsProduct.sds_section15_list).options(
                    subqueryload(SdsSection15.material_list).options(
                        subqueryload(SdsSection15Material.cas_list)
                    )
                )
            )
            .first()
        )

        deleted_at = datetime.now()

        product.deleted_at = deleted_at
        product.sds_section2_label.deleted_at = deleted_at
        product.sds_section2_ghs.deleted_at = deleted_at
        for toxicity in product.sds_section2_ghs_reproductive_toxicities:
            toxicity.deleted_at = deleted_at
        for exposure in product.sds_section2_ghs_toxicity_repeated_exposures:
            exposure.deleted_at = deleted_at
        for exposure in product.sds_section2_ghs_toxicity_single_exposures:
            exposure.deleted_at = deleted_at
        product.sds_section3.deleted_at = deleted_at
        for material in product.sds_section3.material_list:
            material.deleted_at = deleted_at
            for cas in material.cas_list:
                cas.deleted_at = deleted_at
        for manufacturer in product.sds_section1_manufacturers:
            manufacturer.deleted_at = deleted_at
        for importer in product.sds_section1_importers:
            importer.deleted_at = deleted_at
        for section8 in product.sds_section8_acgih_list:
            section8.deleted_at = deleted_at
            for material in section8.material_list:
                material.deleted_at = deleted_at
                for cas in material.cas_list:
                    cas.deleted_at = deleted_at
        for section8 in product.sds_section8_dnel_dmel_list:
            section8.deleted_at = deleted_at
            for material in section8.material_list:
                material.deleted_at = deleted_at
                for cas in material.cas_list:
                    cas.deleted_at = deleted_at
        for section8 in product.sds_section8_jsoh_list:
            section8.deleted_at = deleted_at
            for material in section8.material_list:
                material.deleted_at = deleted_at
                for cas in material.cas_list:
                    cas.deleted_at = deleted_at
        for section9 in product.sds_section9_list:
            section9.deleted_at = deleted_at
            for flash_point in section9.flash_point_list:
                flash_point.deleted_at = deleted_at
            for boiling_point in section9.boiling_point_list:
                boiling_point.deleted_at = deleted_at
        for section15 in product.sds_section15_list:
            section15.deleted_at = deleted_at
            for material in section15.material_list:
                material.deleted_at = deleted_at
                for cas in material.cas_list:
                    cas.deleted_at = deleted_at

        db.flush()

        return product

    def delete_section1_manufacturers(
        self, db: Session, id: int,
    ) -> SdsSection1Manufacturer:
        manufacturer = (
            db.query(SdsSection1Manufacturer)
            .filter(SdsSection1Manufacturer.id == id)
            .first()
        )
        manufacturer.deleted_at = datetime.now()

        db.flush()

        return manufacturer

    def delete_section1_importers(self, db: Session, id: int,) -> SdsSection1Importer:
        importer = (
            db.query(SdsSection1Importer).filter(SdsSection1Importer.id == id).first()
        )
        importer.deleted_at = datetime.now()

        db.flush()

        return importer

    def delete_section2_reproductive_toxicity(
        self, db: Session, id: int,
    ) -> SdsSection2GhsReproductiveToxicity:
        toxicity = (
            db.query(SdsSection2GhsReproductiveToxicity)
            .filter(SdsSection2GhsReproductiveToxicity.id == id)
            .first()
        )
        toxicity.deleted_at = datetime.now()

        db.flush()

        return toxicity

    def delete_section2_single_exposures(
        self, db: Session, id: int,
    ) -> SdsSection2GhsToxicitySingleExposure:
        toxicity = (
            db.query(SdsSection2GhsToxicitySingleExposure)
            .filter(SdsSection2GhsToxicitySingleExposure.id == id)
            .first()
        )
        toxicity.deleted_at = datetime.now()

        db.flush()

        return toxicity

    def delete_section2_repeated_exposures(
        self, db: Session, id: int,
    ) -> SdsSection2GhsToxicityRepeatedExposure:
        toxicity = (
            db.query(SdsSection2GhsToxicityRepeatedExposure)
            .filter(SdsSection2GhsToxicityRepeatedExposure.id == id)
            .first()
        )
        toxicity.deleted_at = datetime.now()

        db.flush()

        return toxicity

    def delete_section3(self, db: Session, id: int,) -> SdsSection3:
        section3 = (
            db.query(SdsSection3)
            .filter(SdsSection3.id == id)
            .options(subqueryload(SdsSection3.cas_list))
            .first()
        )

        deleted_at = datetime.now()
        section3.deleted_at = deleted_at
        for cas in section3.cas_list:
            cas.deleted_at = deleted_at

        db.flush()

        return section3

    def delete_section8(self, db: Session, id: int,) -> SdsSection8:
        section8 = db.query(SdsSection8).filter(SdsSection8.id == id).first()

        deleted_at = datetime.now()
        section8.deleted_at = deleted_at

        return section8

    def delete_section8_acgih(self, db: Session, id: int,) -> SdsSection8ACGIH:
        section8 = (
            db.query(SdsSection8ACGIH)
            .filter(SdsSection8ACGIH.id == id)
            .options(
                subqueryload(SdsSection8ACGIH.material_list).options(
                    subqueryload(SdsSection8ACGIHMaterial.cas_list)
                )
            )
            .first()
        )

        deleted_at = datetime.now()
        section8.deleted_at = deleted_at
        for material in section8.material_list:
            material.deleted_at = deleted_at
            for cas in material.cas_list:
                cas.deleted_at = deleted_at

        db.flush()
        return section8

    def delete_section8_acgih_material(
        self, db: Session, id: int,
    ) -> SdsSection8ACGIHMaterial:
        material = (
            db.query(SdsSection8ACGIHMaterial)
            .filter(SdsSection8ACGIHMaterial.id == id)
            .options(subqueryload(SdsSection8ACGIHMaterial.cas_list))
            .first()
        )

        deleted_at = datetime.now()
        material.deleted_at = deleted_at
        for cas in material.cas_list:
            cas.deleted_at = deleted_at

        db.flush()
        return material

    def delete_section8_jsoh(self, db: Session, id: int,) -> SdsSection8JSOH:
        section8 = (
            db.query(SdsSection8JSOH)
            .filter(SdsSection8JSOH.id == id)
            .options(
                subqueryload(SdsSection8JSOH.material_list).options(
                    subqueryload(SdsSection8JSOHMaterial.cas_list)
                )
            )
            .first()
        )

        deleted_at = datetime.now()
        section8.deleted_at = deleted_at
        for material in section8.material_list:
            material.deleted_at = deleted_at
            for cas in material.cas_list:
                cas.deleted_at = deleted_at

        db.flush()
        return section8

    def delete_section8_jsoh_material(
        self, db: Session, id: int,
    ) -> SdsSection8JSOHMaterial:
        material = (
            db.query(SdsSection8JSOHMaterial)
            .filter(SdsSection8JSOHMaterial.id == id)
            .options(subqueryload(SdsSection8JSOHMaterial.cas_list))
            .first()
        )

        deleted_at = datetime.now()
        material.deleted_at = deleted_at
        for cas in material.cas_list:
            cas.deleted_at = deleted_at

        db.flush()
        return material

    def delete_section8_dnel_dmel(self, db: Session, id: int,) -> SdsSection8DNELDMEL:
        section8 = (
            db.query(SdsSection8JSOH)
            .filter(SdsSection8JSOH.id == id)
            .options(
                subqueryload(SdsSection8JSOH.material_list).options(
                    subqueryload(SdsSection8JSOHMaterial.cas_list)
                )
            )
            .first()
        )

        deleted_at = datetime.now()
        section8.deleted_at = deleted_at
        for material in section8.material_list:
            material.deleted_at = deleted_at
            for cas in material.cas_list:
                cas.deleted_at = deleted_at

        db.flush()
        return section8

    def delete_section8_dnel_dmel_material(
        self, db: Session, id: int,
    ) -> SdsSection8DNELDMELMaterial:
        material = (
            db.query(SdsSection8DNELDMELMaterial)
            .filter(SdsSection8DNELDMELMaterial.id == id)
            .options(subqueryload(SdsSection8DNELDMELMaterial.cas_list))
            .first()
        )

        deleted_at = datetime.now()
        material.deleted_at = deleted_at
        for cas in material.cas_list:
            cas.deleted_at = deleted_at

        db.flush()
        return material

    def delete_section9(self, db: Session, id: int,) -> SdsSection9:
        section9 = (db
            .query(SdsSection9)
            .filter(SdsSection9.id == id)
            .options(subqueryload(SdsSection9.flash_point_list))
            .options(subqueryload(SdsSection9.boiling_point_list))
            .first()
        )

        deleted_at = datetime.now()
        section9.deleted_at = deleted_at
        for flash_point in section9.flash_point_list:
            flash_point.deleted_at = deleted_at
        for boiling_point in section9.boiling_point_list:
            boiling_point.deleted_at = deleted_at

        db.flush()
        return section9

    def delete_section15(self, db: Session, id,) -> SdsSection15:
        section15 = (
            db.query(SdsSection15)
            .filter(SdsSection15.id == id)
            .options(
                subqueryload(SdsSection15.material_list).options(
                    subqueryload(SdsSection15Material.cas_list)
                )
            )
            .first()
        )

        deleted_at = datetime.now()
        section15.deleted_at = deleted_at
        for material in section15.material_list:
            material.deleted_at = deleted_at
            for cas in material.cas_list:
                cas.deleted_at = deleted_at

        db.flush()
        return section15

    def delete_section15_material(self, db: Session, id: int,) -> SdsSection15Material:
        material = (
            db.query(SdsSection15Material)
            .filter(SdsSection15Material.id == id)
            .options(subqueryload(SdsSection15Material.cas_list))
            .first()
        )

        deleted_at = datetime.now()
        material.deleted_at = deleted_at
        for cas in material.cas_list:
            cas.deleted_at = deleted_at

        db.flush()
        return material


sds_section = CRUDSds(Sds)
