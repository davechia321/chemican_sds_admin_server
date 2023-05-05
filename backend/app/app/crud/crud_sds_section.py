import datetime
from typing import List, Optional, Tuple

from app.constant.enum import LanguageId, StatusId
from app.crud.base import CRUDBase
from app.models import (
    AssistantLog,
    AssistantLogCrossCheck,
    Company,
    Sds,
    SdsProduct,
    SdsSection1Importer,
    SdsSection1Manufacturer,
    SdsSection2Ghs,
    SdsSection2GhsReproductiveToxicity,
    SdsSection2GhsToxicityRepeatedExposure,
    SdsSection2GhsToxicitySingleExposure,
    SdsSection2Label,
    SdsSection3,
    SdsSection3Cas,
    SdsSection8,
    SdsSection8ACGIH,
    SdsSection8ACGIHCas,
    SdsSection8ACGIHMaterial,
    SdsSection8DNELDMEL,
    SdsSection8DNELDMELCas,
    SdsSection8DNELDMELMaterial,
    SdsSection8JSOH,
    SdsSection8JSOHCas,
    SdsSection8JSOHMaterial,
    SdsSection9,
    SdsSection14,
    SdsSection15,
    SdsSection15Cas,
    SdsSection15Material,
    SdsType,
    User,
)
from app.schemas.sds import SdsCreate, SdsUpdate
from app.schemas.sds_product import SdsProductUpdate
from app.schemas.sds_section1 import (
    SdsSection1ImporterUpdate,
    SdsSection1ManufacturerUpdate,
)
from app.schemas.sds_section2_ghs import (
    SdsSection2GhsUpdate,
    SdsSection2GhsReproductiveToxicityUpdate,
    SdsSection2GhsToxicityRepeatedExposureUpdate,
    SdsSection2GhsToxicitySingleExposureUpdate,
)
from app.schemas.sds_section2_label import SdsSection2LabelUpdate
from app.schemas.sds_section3 import SdsSection3Update, SdsSection3CasUpdate
from app.schemas.sds_section8 import (
    SdsSection8Update,
    SdsSection8JSOHUpdate,
    SdsSection8DNELDMELUpdate,
    SdsSection8ACGIHUpdate,
)
from app.schemas.sds_section9 import SdsSection9Update
from app.schemas.sds_section14 import SdsSection14Update
from app.schemas.sds_section15 import SdsSection15Update
from fastapi.encoders import jsonable_encoder
from sqlalchemy import func
from sqlalchemy.orm import Session, joinedload, noload, subqueryload
from sqlalchemy.sql.expression import case
from sqlalchemy.sql.functions import coalesce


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
            query.options(subqueryload(SdsSection3.sds_section3_cas_list))
            .filter(SdsSection3.sds_id == uuid)
            .all()
        )
        return sds_section3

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

    def get_sds_section9(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection9]:
        query = db.query(SdsSection9)

        if is_archived is False:
            query = query.filter(SdsSection9.deleted_at.is_(None))

        sds_section9 = query.filter(SdsSection9.sds_id == uuid).all()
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

    def update_section0(self, db: Session, *, sds_id: str, obj_in: SdsUpdate) -> Sds:
        query = db.query(Sds).filter(Sds.uuid == sds_id)
        sds = query.first()
        if sds is None:
            raise Exception

        sds.name = obj_in.name
        sds.company_id = obj_in.company_id
        sds.updated_by = obj_in.updated_by
        sds.timestamp = obj_in.timestamp
        sds.published_at = obj_in.published_at
        sds.revised_at = obj_in.revised_at
        sds.status_id = obj_in.status_id
        sds.deleted_at = obj_in.deleted_at
        sds.note = obj_in.note

        db.commit()

        return sds

    def update_products(
        self, db: Session, *, sds_id: str, obj_in: List[SdsProductUpdate]
    ) -> List[SdsProduct]:
        db.query(SdsSection1Importer).filter(
            SdsSection1Importer.sds_id == sds_id
        ).delete()
        db.query(SdsSection1Manufacturer).filter(
            SdsSection1Manufacturer.sds_id == sds_id
        ).delete()
        db.query(SdsSection2Ghs).filter(SdsSection2Ghs.sds_id == sds_id).delete()
        db.query(SdsSection2Label).filter(SdsSection2Label.sds_id == sds_id).delete()
        db.query(SdsSection2GhsReproductiveToxicity).filter(
            SdsSection2GhsReproductiveToxicity.sds_id == sds_id
        ).delete()
        db.query(SdsSection2GhsToxicitySingleExposure).filter(
            SdsSection2GhsToxicitySingleExposure.sds_id == sds_id
        ).delete()
        db.query(SdsSection2GhsToxicityRepeatedExposure).filter(
            SdsSection2GhsToxicityRepeatedExposure.sds_id == sds_id
        ).delete()
        db.query(SdsSection3Cas).filter(SdsSection3Cas.sds_id == sds_id).delete()
        db.query(SdsSection3).filter(SdsSection3.sds_id == sds_id).delete()
        db.query(SdsSection8ACGIHCas).filter(
            SdsSection8ACGIHCas.sds_id == sds_id
        ).delete()
        db.query(SdsSection8ACGIHMaterial).filter(
            SdsSection8ACGIHMaterial.sds_id == sds_id
        ).delete()
        db.query(SdsSection8ACGIH).filter(SdsSection8ACGIH.sds_id == sds_id).delete()
        db.query(SdsSection8JSOHCas).filter(
            SdsSection8JSOHCas.sds_id == sds_id
        ).delete()
        db.query(SdsSection8JSOHMaterial).filter(
            SdsSection8JSOHMaterial.sds_id == sds_id
        ).delete()
        db.query(SdsSection8JSOH).filter(SdsSection8JSOH.sds_id == sds_id).delete()
        db.query(SdsSection8DNELDMELCas).filter(
            SdsSection8DNELDMELCas.sds_id == sds_id
        ).delete()
        db.query(SdsSection8DNELDMELMaterial).filter(
            SdsSection8DNELDMELMaterial.sds_id == sds_id
        ).delete()
        db.query(SdsSection8DNELDMEL).filter(
            SdsSection8DNELDMEL.sds_id == sds_id
        ).delete()
        db.query(SdsSection9).filter(SdsSection9.sds_id == sds_id).delete()
        db.query(SdsSection15Cas).filter(SdsSection15Cas.sds_id == sds_id).delete()
        db.query(SdsSection15Material).filter(
            SdsSection15Material.sds_id == sds_id
        ).delete()
        db.query(SdsSection15).filter(SdsSection15.sds_id == sds_id).delete()
        db.query(SdsProduct).filter(SdsProduct.sds_id == sds_id).delete()
        db.commit()

        sds_products = [
            SdsProduct(
                sds_id=sds_id,
                name=product.name,
                sds_section15_list=[],
                sds_section1_importers=[],
                sds_section1_manufacturers=[],
                sds_section2_ghs=None,
                sds_section2_label=None,
                sds_section2_ghs_reproductive_toxicities=[],
                sds_section2_ghs_toxicity_single_exposures=[],
                sds_section2_ghs_toxicity_repeated_exposures=[],
                sds_section3_list=[],
                sds_section8_jsoh_list=[],
                sds_section8_dnel_dmel_list=[],
                sds_section8_acgih_list=[],
                sds_section9_list=[],
            )
            for product in obj_in
        ]

        db.add_all(sds_products)
        db.commit()

        return sds_products

    def update_section1_manufacturers(
        self,
        db: Session,
        sds_id: str,
        obj_in_manufacturer: List[SdsSection1ManufacturerUpdate],
    ) -> List[SdsSection1Manufacturer]:
        query = db.query(SdsSection1Manufacturer).filter(
            SdsSection1Manufacturer.sds_id == sds_id
        )
        sds = query.delete()
        if sds is None:
            raise Exception
        db.commit()

        sds_section1_manufacturers = [
            SdsSection1Manufacturer(
                sds_id=sds_id,
                sds_product_id=manufacturer.sds_product_id,
                name=manufacturer.name,
                address=manufacturer.address,
                phone=manufacturer.phone,
                deleted_at=None,
            )
            for manufacturer in obj_in_manufacturer
        ]

        db.add_all(sds_section1_manufacturers)
        db.commit()

        return sds_section1_manufacturers

    def update_section1_importers(
        self,
        db: Session,
        sds_id: str,
        obj_in_importers: List[SdsSection1ImporterUpdate],
    ) -> List[SdsSection1Importer]:
        query = db.query(SdsSection1Importer).filter(
            SdsSection1Importer.sds_id == sds_id
        )

        sds = query.delete()
        if sds is None:
            raise Exception
        db.commit()

        sds_section1_importers = [
            SdsSection1Importer(
                sds_id=sds_id,
                sds_product_id=importer.sds_product_id,
                name=importer.name,
                address=importer.address,
                phone=importer.phone,
                deleted_at=None,
            )
            for importer in obj_in_importers
        ]

        db.add_all(sds_section1_importers)
        db.commit()

        return sds_section1_importers

    def update_section2_ghs(
        self, db: Session, sds_id: str, obj_in: List[SdsSection2GhsUpdate],
    ) -> List[SdsSection2Ghs]:
        db.query(SdsSection2Ghs).filter(SdsSection2Ghs.sds_id == sds_id).delete()
        db.commit()

        ghs_list = [
            SdsSection2Ghs(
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
            )
            for ghs in obj_in
        ]
        db.add_all(ghs_list)

        db.commit()

        return ghs_list

    def update_section2_label(
        self, db: Session, sds_id: str, obj_in: List[SdsSection2LabelUpdate],
    ) -> List[SdsSection2Label]:
        db.query(SdsSection2Label).filter(SdsSection2Label.sds_id == sds_id).delete()

        label_list = [
            SdsSection2Label(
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
            )
            for label in obj_in
        ]
        db.add_all(label_list)
        db.commit()

        return label_list

    def update_section2_reproductive_toxicity(
        self,
        db: Session,
        sds_id: str,
        obj_in: List[SdsSection2GhsReproductiveToxicityUpdate],
    ) -> List[SdsSection2GhsReproductiveToxicity]:
        db.query(SdsSection2GhsReproductiveToxicity).filter(
            SdsSection2GhsReproductiveToxicity.sds_id == sds_id
        ).delete()
        toxicity_list = [
            SdsSection2GhsReproductiveToxicity(
                sds_id=sds_id,
                sds_product_id=toxicity.sds_product_id,
                text=toxicity.text,
            )
            for toxicity in obj_in
        ]
        db.add_all(toxicity_list)

        db.commit()

        return toxicity_list

    def update_section2_single_exposures(
        self,
        db: Session,
        sds_id: str,
        obj_in: List[SdsSection2GhsToxicitySingleExposureUpdate],
    ) -> List[SdsSection2GhsToxicitySingleExposure]:
        db.query(SdsSection2GhsToxicitySingleExposure).filter(
            SdsSection2GhsToxicitySingleExposure.sds_id == sds_id
        ).delete()
        toxicity_list = [
            SdsSection2GhsToxicitySingleExposure(
                sds_id=sds_id,
                sds_product_id=toxicity.sds_product_id,
                text=toxicity.text,
            )
            for toxicity in obj_in
        ]
        db.add_all(toxicity_list)

        db.commit()

        return toxicity_list

    def update_section2_repeated_exposures(
        self,
        db: Session,
        sds_id: str,
        obj_in: List[SdsSection2GhsToxicityRepeatedExposureUpdate],
    ) -> List[SdsSection2GhsToxicityRepeatedExposure]:
        db.query(SdsSection2GhsToxicityRepeatedExposure).filter(
            SdsSection2GhsToxicityRepeatedExposure.sds_id == sds_id
        ).delete()
        toxicity_list = [
            SdsSection2GhsToxicityRepeatedExposure(
                sds_id=sds_id,
                sds_product_id=toxicity.sds_product_id,
                text=toxicity.text,
            )
            for toxicity in obj_in
        ]
        db.add_all(toxicity_list)

        db.commit()

        return toxicity_list

    def update_section3(
        self, db: Session, sds_id: str, obj_in: List[SdsSection3Update],
    ) -> List[SdsSection3]:
        db.query(SdsSection3Cas).filter(SdsSection3Cas.sds_id == sds_id).delete()
        db.query(SdsSection3).filter(SdsSection3.sds_id == sds_id).delete()
        sds_section3_list = [
            SdsSection3(
                sds_id=sds_id,
                sds_product_id=section3.sds_product_id,
                material_name=section3.material_name,
                concentration=section3.concentration,
                encs_number=section3.encs_number,
                ishl_number=section3.ishl_number,
                sds_section3_cas_list=[
                    SdsSection3Cas(
                        sds_id=sds_id, sds_section3_id=None, cas_number=c.cas_number,
                    )
                    for c in section3.sds_section3_cas_list
                ],
            )
            for section3 in obj_in
        ]
        db.add_all(sds_section3_list)

        db.commit()

        return sds_section3_list

    def update_section8(
        self, db: Session, sds_id: str, obj_in: List[SdsSection8Update],
    ) -> List[SdsSection8]:
        db.query(SdsSection8).filter(SdsSection8.sds_id == sds_id).delete()
        sds_section8_list = [
            SdsSection8(sds_id=sds_id, skin_protection=section8.skin_protection,)
            for section8 in obj_in
        ]
        db.add_all(sds_section8_list)

        db.commit()

        return sds_section8_list

    def update_section8_acgih(
        self, db: Session, sds_id: str, obj_in: List[SdsSection8ACGIHUpdate],
    ) -> List[SdsSection8ACGIH]:
        db.query(SdsSection8ACGIHCas).filter(
            SdsSection8ACGIHCas.sds_id == sds_id
        ).delete()
        db.query(SdsSection8ACGIHMaterial).filter(
            SdsSection8ACGIHMaterial.sds_id == sds_id
        ).delete()
        db.query(SdsSection8ACGIH).filter(SdsSection8ACGIH.sds_id == sds_id).delete()
        sds_section8_acgih_list = [
            SdsSection8ACGIH(
                sds_id=sds_id,
                sds_product_id=section8.sds_product_id,
                category=section8.category,
                ppm=section8.ppm,
                amount=section8.amount,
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
            for section8 in obj_in
        ]
        db.add_all(sds_section8_acgih_list)

        db.commit()

        return sds_section8_acgih_list

    def update_section8_jsoh(
        self, db: Session, sds_id: str, obj_in: List[SdsSection8JSOHUpdate],
    ) -> List[SdsSection8JSOH]:
        db.query(SdsSection8JSOHCas).filter(
            SdsSection8JSOHCas.sds_id == sds_id
        ).delete()
        db.query(SdsSection8JSOHMaterial).filter(
            SdsSection8JSOHMaterial.sds_id == sds_id
        ).delete()
        db.query(SdsSection8JSOH).filter(SdsSection8JSOH.sds_id == sds_id).delete()
        sds_section8_jsoh_list = [
            SdsSection8JSOH(
                sds_id=sds_id,
                sds_product_id=section8.sds_product_id,
                category_concentration=section8.category_concentration,
                category_dust=section8.category_dust,
                category_dust_respirable=section8.category_dust_respirable,
                ppm=section8.ppm,
                amount=section8.amount,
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
            for section8 in obj_in
        ]
        db.add_all(sds_section8_jsoh_list)

        db.commit()

        return sds_section8_jsoh_list

    def update_section8_dnel_dmel(
        self, db: Session, sds_id: str, obj_in: List[SdsSection8DNELDMELUpdate],
    ) -> List[SdsSection8DNELDMEL]:
        db.query(SdsSection8DNELDMELCas).filter(
            SdsSection8DNELDMELCas.sds_id == sds_id
        ).delete()
        db.query(SdsSection8DNELDMELMaterial).filter(
            SdsSection8DNELDMELMaterial.sds_id == sds_id
        ).delete()
        db.query(SdsSection8DNELDMEL).filter(
            SdsSection8DNELDMEL.sds_id == sds_id
        ).delete()
        sds_section8_dnel_dmel_list = [
            SdsSection8DNELDMEL(
                sds_id=sds_id,
                sds_product_id=section8.sds_product_id,
                category_user=section8.category_user,
                category_term=section8.category_term,
                category_dust_route=section8.category_dust_route,
                category_measurement=section8.category_measurement,
                ppm=section8.ppm,
                amount=section8.amount,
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
            for section8 in obj_in
        ]
        db.add_all(sds_section8_dnel_dmel_list)

        db.commit()

        return sds_section8_dnel_dmel_list

    def update_section9(
        self, db: Session, sds_id: str, obj_in: List[SdsSection9Update],
    ) -> List[SdsSection9]:
        db.query(SdsSection9).filter(SdsSection9.sds_id == sds_id).delete()
        sds_section9_list = [
            SdsSection9(
                sds_id=sds_id,
                sds_product_id=section9.sds_product_id,
                condition=section9.condition,
                flash_point=section9.flash_point,
                physical_condition=section9.physical_condition,
                form=section9.form,
                measurement_method=section9.measurement_method,
            )
            for section9 in obj_in
        ]
        db.add_all(sds_section9_list)

        db.commit()

        return sds_section9_list

    def update_section14(
        self, db: Session, sds_id: str, obj_in: SdsSection14Update,
    ) -> SdsSection14:
        section14 = db.query(SdsSection14).filter(SdsSection14.sds_id == sds_id).first()
        if section14 is None:
            raise Exception

        section14.un_number = obj_in.un_number

        db.commit()
        return section14

    def update_section15(
        self, db: Session, sds_id: str, obj_in: List[SdsSection15Update],
    ) -> List[SdsSection15]:
        db.query(SdsSection15Cas).filter(SdsSection15Cas.sds_id == sds_id).delete()
        db.query(SdsSection15Material).filter(
            SdsSection15Material.sds_id == sds_id
        ).delete()
        db.query(SdsSection15).filter(SdsSection15.sds_id == sds_id).delete()

        sds_section15_list = [
            SdsSection15(
                sds_id=sds_id,
                sds_product_id=section15.sds_product_id,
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
            for section15 in obj_in
        ]
        db.add_all(sds_section15_list)

        db.commit()

        return sds_section15_list


sds_section = CRUDSds(Sds)
