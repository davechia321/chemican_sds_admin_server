from typing import List, Optional

from app import schemas
from app.crud.base import CRUDBase
from app.models import (Sds, SdsProduct, SdsSection1Importer,
                        SdsSection1Manufacturer, SdsSection2,
                        SdsSection2Hazard, SdsSection2Label, SdsSection3,
                        SdsSection3Cas, SdsSection3Material, SdsSection8,
                        SdsSection8ACGIH, SdsSection8ACGIHCas,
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
from app.schemas.sds_section2 import SdsSection2Update
from app.schemas.sds_section2_label import SdsSection2LabelUpdate
from app.schemas.sds_section3 import SdsSection3Update
from app.schemas.sds_section8 import (SdsSection8ACGIHUpdate,
                                      SdsSection8DNELDMELUpdate,
                                      SdsSection8JSOHUpdate, SdsSection8Update)
from app.schemas.sds_section9 import (SdsSection9BoilingPointUpdate,
                                      SdsSection9FlashPointUpdate,
                                      SdsSection9Update)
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

        section1_importer = query.filter(
            SdsSection1Importer.sds_id == uuid).all()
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
                query
                .options(subqueryload(SdsProduct.sds_section2_label))
                .options(
                    subqueryload(
                        Sds.sds_products,
                        SdsProduct.sds_section2_list
                    ).options(
                        subqueryload(SdsSection2.sds_section2_hazard_list)
                    )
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
    ) -> List[SdsSection2]:
        query = db.query(SdsSection2)

        if is_archived is False:
            query = query.filter(SdsSection2.deleted_at.is_(None))

        sds_section2_ghs = query.filter(SdsSection2.sds_id == uuid).all()
        return sds_section2_ghs

    def get_sds_section2_label(
        self, db: Session, *, uuid: str, is_archived: bool = False,
    ) -> List[SdsSection2Label]:
        query = db.query(SdsSection2Label)

        if is_archived is False:
            query = query.filter(SdsSection2Label.deleted_at.is_(None))

        sds_section2_ghs = query.filter(SdsSection2Label.sds_id == uuid).all()
        return sds_section2_ghs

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
            query = query.filter(
                SdsSection8DNELDMELMaterial.deleted_at.is_(None))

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

        sds_section15_cas_list = query.filter(
            SdsSection15Cas.sds_id == uuid).all()
        return sds_section15_cas_list

    def update_section0(self, db: Session, *, sds_id: str, obj_in: SdsUpdate) -> Sds:  # noqa E501
        query = db.query(Sds).filter(Sds.uuid == sds_id)
        sds = query.first()
        if sds is None:
            raise Exception

        sds.name = obj_in.name
        # replaced_nameはupdateしない
        sds.updated_by = obj_in.updated_by
        sds.published_at = obj_in.published_at
        sds.revised_at = obj_in.revised_at
        sds.status_id = obj_in.status_id
        sds.deleted_at = obj_in.deleted_at
        sds.note = obj_in.note
        sds.admin_note = obj_in.admin_note

        db.flush()

        return sds

    def create_sds_products(
        self,
        db: Session,
        list_obj_in: List[SdsProductCreate],
    ) -> List[SdsProduct]:
        sds_products = [SdsProduct(
            name=obj_in.name,
            sds_id=obj_in.sds_id,
            sds_section2_label=SdsSection2Label(
                sds_id=obj_in.sds_id,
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
            sds_section2_list=[
                SdsSection2(
                    sds_id=section2.sds_id,
                    sds_product_id=None,
                    item_id=section2.item_id,
                    category_id=section2.category_id,
                    sds_section2_hazard_list=[],
                    deleted_at=None,
                )
                for section2 in obj_in.sds_section2_list
            ],
            sds_section3=SdsSection3(
                id=obj_in.sds_section3.id,
                sds_id=obj_in.sds_section3.sds_id,
                sds_product_id=obj_in.sds_section3.sds_product_id,
                composition_id=obj_in.sds_section3.composition_id,
                material_list=[],
            ),
            sds_section1_importers=[],
            sds_section1_manufacturers=[],
            sds_section8_jsoh_list=[],
            sds_section8_dnel_dmel_list=[],
            sds_section8_acgih_list=[],
            sds_section9_list=[],
            sds_section9_flash_point_list=[],
            sds_section9_boiling_point_list=[],
            sds_section15_list=[],
        ) for obj_in in list_obj_in]

        db.add_all(sds_products)
        db.flush()

        return sds_products

    def create_section1_manufacturers(
        self,
        db: Session,
        list_obj_in: List[schemas.SdsSection1ManufacturerCreate],
    ) -> List[SdsSection1Manufacturer]:

        sds_section1_manufacturers = [SdsSection1Manufacturer(
            sds_id=obj_in.sds_id,
            sds_product_id=obj_in.sds_product_id,
            name=obj_in.name,
            address=obj_in.address,
            phone=obj_in.phone,
            email=obj_in.email,
            deleted_at=obj_in.deleted_at,
        ) for obj_in in list_obj_in]

        db.add_all(sds_section1_manufacturers)
        db.flush()

        return sds_section1_manufacturers

    def create_section1_importers(
        self,
        db: Session,
        list_obj_in: List[schemas.SdsSection1ImporterCreate],
    ) -> List[SdsSection1Importer]:
        sds_section1_importers = [SdsSection1Importer(
            sds_id=obj_in.sds_id,
            sds_product_id=obj_in.sds_product_id,
            name=obj_in.name,
            address=obj_in.address,
            phone=obj_in.phone,
            email=obj_in.email,
            deleted_at=obj_in.deleted_at,
        ) for obj_in in list_obj_in]

        db.add_all(sds_section1_importers)
        db.flush()

        return sds_section1_importers

    def create_section8(
            self,
            db: Session,
            sds_id: str,
            obj_in: schemas.SdsSection8Create,
        ) -> SdsSection8:
        sds_section8 = SdsSection8(
            sds_id=sds_id,
            skin_protection=obj_in.skin_protection,
        )
        db.add(sds_section8)

        db.flush()

        return sds_section8

    def create_section8_acgih(
        self, db: Session, obj_in_list: List[schemas.SdsSection8ACGIHCreate],
    ) -> SdsSection8ACGIH:
        sds_section8_acgih_list = [SdsSection8ACGIH(
            sds_id=obj_in.sds_id,
            sds_product_id=obj_in.sds_product_id,
            category_id=obj_in.category_id,
            concentration=obj_in.concentration,
            concentration_note=obj_in.concentration_note,
            concentration_unit=obj_in.concentration_unit,
            amount=obj_in.amount,
            amount_note=obj_in.amount_note,
            amount_unit=obj_in.amount_unit,
            other=obj_in.other,
            deleted_at=obj_in.deleted_at,
            material_list=[
                SdsSection8ACGIHMaterial(
                    sds_id=material.sds_id,
                    sds_section8_acgih_id=material.sds_section8_acgih_id,
                    material_name=material.material_name,
                    deleted_at=material.deleted_at,
                    cas_number=[
                        SdsSection8ACGIHCas(
                            sds_id=cas.sds_id,
                            sds_section8_acgih_material_id=cas.sds_section8_acgih_material_id,
                            deleted_at=cas.deleted_at,
                        ) for cas in material.cas_list
                    ]
                ) for material in obj_in.material_list
            ]
        ) for obj_in in obj_in_list]
        db.add_all(sds_section8_acgih_list)

        db.flush()

        return sds_section8_acgih_list

    def create_section8_jsoh(
        self, db: Session, obj_in_list: List[schemas.SdsSection8JSOHCreate],
    ) -> SdsSection8JSOH:
        sds_section8_jsoh_list = [SdsSection8JSOH(
            sds_id=obj_in.sds_id,
            sds_product_id=obj_in.sds_product_id,
            category_concentration_id=obj_in.category_concentration_id,
            category_dust_id=obj_in.category_dust_id,
            category_dust_respirable_id=obj_in.category_dust_respirable_id,
            concentration=obj_in.concentration,
            concentration_note=obj_in.concentration_note,
            concentration_unit=obj_in.concentration_unit,
            amount=obj_in.amount,
            amount_note=obj_in.amount_note,
            amount_unit=obj_in.amount_unit,
            other=obj_in.other,
            deleted_at=obj_in.deleted_at,
            material_list=[
                SdsSection8JSOHMaterial(
                    sds_id=material.sds_id,
                    sds_section8_jsoh_id=material.sds_section8_jsoh_id,
                    material_name=material.material_name,
                    deleted_at=material.deleted_at,
                    cas_number=[
                        SdsSection8JSOHCas(
                            sds_id=cas.sds_id,
                            sds_section8_jsoh_material_id=cas.sds_section8_jsoh_material_id,
                            deleted_at=cas.deleted_at,
                        ) for cas in material.cas_list
                    ]
                ) for material in obj_in.material_list
            ]
        ) for obj_in in obj_in_list]
        db.add_all(sds_section8_jsoh_list)

        db.flush()

        return sds_section8_jsoh_list

    def create_section8_dnel_dmel(
        self, db: Session, obj_in_list: List[schemas.SdsSection8DNELDMELCreate],
    ) -> SdsSection8DNELDMEL:
        sds_section8_dnel_dmel_list = [SdsSection8DNELDMEL(
            sds_id=obj_in.sds_id,
            sds_product_id=obj_in.sds_product_id,
            category_user_id=obj_in.category_user_id,
            category_term_id=obj_in.category_term_id,
            category_dust_route_id=obj_in.category_dust_route_id,
            category_measurement_id=obj_in.category_measurement_id,
            concentration=obj_in.concentration,
            concentration_note=obj_in.concentration_note,
            concentration_unit=obj_in.concentration_unit,
            amount=obj_in.amount,
            amount_note=obj_in.amount_note,
            amount_unit=obj_in.amount_unit,
            other=obj_in.other,
            deleted_at=obj_in.deleted_at,
            material_list=[
                SdsSection8DNELDMELMaterial(
                    sds_id=material.sds_id,
                    sds_section8_dnel_dmel_id=material.sds_section8_dnel_dmel_id,
                    material_name=material.material_name,
                    deleted_at=material.deleted_at,
                    cas_number=[
                        SdsSection8DNELDMELCas(
                            sds_id=cas.sds_id,
                            sds_section8_dnel_dmel_material_id=cas.sds_section8_dnel_dmel_material_id,
                            deleted_at=cas.deleted_at,
                        ) for cas in material.cas_list
                    ]
                ) for material in obj_in.material_list
            ]
        ) for obj_in in obj_in_list]
        db.add_all(sds_section8_dnel_dmel_list)

        db.flush()

        return sds_section8_dnel_dmel_list

    def create_section9(
        self, db: Session, obj_in_list: List[schemas.SdsSection9Create]
    ) -> List[SdsSection9]:
        sds_section9_list = [SdsSection9(
            sds_id=section9.sds_id,
            sds_product_id=section9.sds_product_id,
            condition=section9.condition,
            flash_point=section9.flash_point,
            physical_condition=section9.physical_condition,
            form=section9.form,
        ) for section9 in obj_in_list]
        db.add_all(sds_section9_list)

        db.flush()

        return sds_section9_list

    def create_section9_boiling_point(
        self,
        db: Session,
        obj_in_list: List[schemas.SdsSection9BoilingPointCreate],
    ) -> List[SdsSection9BoilingPoint]:
        boiling_point_list = [SdsSection9BoilingPoint(
            id=boiling_point.id,
            sds_id=boiling_point.sds_id,
            sds_product_id=boiling_point.sds_product_id,
            boiling_point=boiling_point.boiling_point,
            unit_id=boiling_point.unit_id,
            boiling_point_min=boiling_point.boiling_point_min,
            boiling_point_max=boiling_point.boiling_point_max,
            boiling_point_inequality_sign=boiling_point.boiling_point_inequality_sign,  # noqa E501
            measurement_method=boiling_point.measurement_method,
            deleted_at=boiling_point.deleted_at,
        ) for boiling_point in obj_in_list]
        db.add_all(boiling_point_list)

        db.flush()

        return boiling_point_list

    def create_section9_flash_point(
        self,
        db: Session,
        obj_in_list: List[schemas.SdsSection9FlashPointCreate],
    ) -> List[SdsSection9FlashPoint]:
        flash_point_list = [SdsSection9FlashPoint(
            id=flash_point.id,
            sds_id=flash_point.sds_id,
            sds_product_id=flash_point.sds_product_id,
            flash_point=flash_point.flash_point,
            unit_id=flash_point.unit_id,
            flash_point_min=flash_point.flash_point_min,
            flash_point_max=flash_point.flash_point_max,
            flash_point_inequality_sign=flash_point.flash_point_inequality_sign,  # noqa E501
            measurement_method=flash_point.measurement_method,
            deleted_at=flash_point.deleted_at,
        ) for flash_point in obj_in_list]
        db.add_all(flash_point_list)

        db.flush()

        return flash_point_list

    def create_section15(
        self,
        db: Session,
        obj_in_list: List[schemas.SdsSection15Create],
    ) -> List[SdsSection15]:
        sds_section15_list = [SdsSection15(
            id=section15.id,
            sds_id=section15.sds_id,
            sds_product_id=section15.sds_product_id,
            law_id=section15.law_id,
            regulation1_id=section15.regulation1_id,
            regulation2_id=section15.regulation2_id,
            regulation3_id=section15.regulation3_id,
            regulation4_id=section15.regulation4_id,
            regulation5_id=section15.regulation5_id,
            applicable=section15.applicable,
            text=section15.text,
            material_list=[],
        ) for section15 in obj_in_list]
        db.add_all(sds_section15_list)

        db.flush()

        return sds_section15_list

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
                sds_section2_list=[],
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

    def update_section2(
        self, db: Session, sds_id: str, obj_in: List[SdsSection2Update],
    ) -> List[SdsSection2]:
        if len(obj_in) == 0:
            return []

        db.query(SdsSection2Hazard).filter(
            SdsSection2Hazard.sds_id == sds_id).delete()
        db.flush()

        stmt = insert(SdsSection2)
        update_stmt = stmt.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt.excluded.sds_id,
                sds_product_id=stmt.excluded.sds_product_id,
                item_id=stmt.excluded.item_id,
                category_id=stmt.excluded.category_id,
                deleted_at=stmt.excluded.deleted_at,
            ),
        )

        stmt_hazard = insert(SdsSection2Hazard)
        update_stmt_hazard = stmt_hazard.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_hazard.excluded.sds_id,
                sds_section2_id=stmt_hazard.excluded.sds_section2_id,
                hazard_id=stmt_hazard.excluded.hazard_id,
                deleted_at=stmt_hazard.excluded.deleted_at,
            ),
        )
        section2_list = []
        hazard_list = []
        for section2 in obj_in:
            id = section2.id
            if id == 0:
                seq = Sequence("sds_section2_id_seq", start=1)
                id = db.execute(seq)
            section2_list.append(
                dict(
                    id=id,
                    sds_id=section2.sds_id,
                    sds_product_id=section2.sds_product_id,
                    category_id=section2.category_id,
                    item_id=section2.item_id,
                    deleted_at=section2.deleted_at,
                )
            )

            for hazard in section2.sds_section2_hazard_list:
                hazard_id = hazard.id
                if hazard_id == 0:
                    seq_section2_hazard = Sequence(
                        "sds_section2_hazard_id_seq", start=1)
                    hazard_id = db.execute(seq_section2_hazard)
                hazard_list.append(
                    dict(
                        id=hazard_id,
                        sds_id=sds_id,
                        sds_section2_id=id,
                        hazard_id=hazard.hazard_id,
                        deleted_at=hazard.deleted_at,
                    )
                )
        if len(section2_list) > 0:
            db.execute(update_stmt, section2_list)
            db.flush()
        if len(hazard_list) > 0:
            db.execute(update_stmt_hazard, hazard_list)
            db.flush()

        section2_list = [
            SdsSection2(
                id=section2.id,
                sds_id=sds_id,
                sds_product_id=section2.sds_product_id,
                category_id=section2.category_id,
                item_id=section2.item_id,
                sds_section2_hazard_list=[
                    SdsSection2Hazard(
                        id=hazard.id,
                        sds_id=sds_id,
                        sds_section2_id=section2.id,
                        hazard_id=hazard.hazard_id,
                        deleted_at=hazard.deleted_at,
                    )
                    for hazard in section2.sds_section2_hazard_list
                ],
                deleted_at=section2.deleted_at,
            )
            for section2 in obj_in
        ]

        return section2_list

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

    def update_section3(
        self, db: Session, sds_id: str, obj_in: List[SdsSection3Update],
    ) -> List[SdsSection3]:
        if len(obj_in) == 0:
            return []

        db.query(SdsSection3Cas).filter(
            SdsSection3Cas.sds_id == sds_id).delete()
        db.flush()

        stmt = insert(SdsSection3)
        update_stmt = stmt.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt.excluded.sds_id,
                sds_product_id=stmt.excluded.sds_product_id,
                composition_id=stmt.excluded.composition_id,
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
                is_stated=stmt.excluded.is_stated,
                concentration_inequality_sign=stmt.excluded.concentration_inequality_sign,  # noqa E501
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
                sds_section3_material_id=stmt_cas.excluded.sds_section3_material_id,  # noqa E501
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
                    composition_id=section3.composition_id,
                    deleted_at=section3.deleted_at,
                )
            )

            for material in section3.material_list:
                material_id = material.id
                if material_id == 0:
                    seq_section3_material = Sequence(
                        "sds_section3_material_id_seq", start=1)
                    material_id = db.execute(seq_section3_material)
                else :
                    existing_material = db.query(SdsSection3Material).filter_by(id=material_id).first()
                    material.is_stated = existing_material.is_stated    
                sds_section3_material_list.append(
                    dict(
                        id=material_id,
                        sds_id=sds_id,
                        sds_section3_id=section3_id,
                        material_name=material.material_name,
                        concentration=material.concentration,
                        encs_number=material.encs_number,
                        ishl_number=material.ishl_number,
                        is_stated=material.is_stated,
                        concentration_inequality_sign=material.concentration_inequality_sign,  # noqa E501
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
                composition_id=section3.composition_id,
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
                        concentration_inequality_sign=material.concentration_inequality_sign,  # noqa E501
                        concentration_unit=material.concentration_unit,
                        concentration_min=material.concentration_min,
                        concentration_max=material.concentration_max,
                        deleted_at=material.deleted_at,
                        cas_list=[
                            SdsSection3Cas(
                                id=c.id,
                                sds_id=sds_id,
                                sds_section3_material_id=c.sds_section3_material_id,  # noqa E501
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
                category_id=stmt_section8.excluded.category_id,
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
                sds_section8_acgih_id=stmt_material.excluded.sds_section8_acgih_id,  # noqa E501
                material_name=stmt_material.excluded.material_name,
                deleted_at=stmt_material.excluded.deleted_at,
            ),
        )

        stmt_cas = insert(SdsSection8ACGIHCas)
        update_stmt_cas = stmt_cas.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_cas.excluded.sds_id,
                sds_section8_acgih_material_id=stmt_cas.excluded.sds_section8_acgih_material_id,  # noqa E501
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
                    category_id=section8.category_id,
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
                    seq_cas = Sequence(
                        "sds_section8_acgih_cas_id_seq", start=1)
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
                category_id=section8.category_id,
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
                                sds_section8_acgih_material_id=cas.sds_section8_acgih_material_id,  # noqa E501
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
                category_concentration_id=stmt_section8.excluded.category_concentration_id,  # noqa E501
                category_dust_id=stmt_section8.excluded.category_dust_id,
                category_dust_respirable_id=stmt_section8.excluded.category_dust_respirable_id,  # noqa E501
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
                sds_section8_jsoh_id=stmt_material.excluded.sds_section8_jsoh_id,  # noqa E501
                material_name=stmt_material.excluded.material_name,
                deleted_at=stmt_material.excluded.deleted_at,
            ),
        )

        stmt_cas = insert(SdsSection8JSOHCas)
        update_stmt_cas = stmt_cas.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_cas.excluded.sds_id,
                sds_section8_jsoh_material_id=stmt_cas.excluded.sds_section8_jsoh_material_id,  # noqa E501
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
                    category_concentration_id=section8.category_concentration_id,  # noqa E501
                    category_dust_id=section8.category_dust_id,
                    category_dust_respirable_id=section8.category_dust_respirable_id,  # noqa E501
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
                category_concentration_id=section8.category_concentration_id,
                category_dust_id=section8.category_dust_id,
                category_dust_respirable_id=section8.category_dust_respirable_id,  # noqa E501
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
                                sds_section8_jsoh_material_id=cas.sds_section8_jsoh_material_id,  # noqa E501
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
        self, db: Session, sds_id: str, obj_in: List[SdsSection8DNELDMELUpdate],  # noqa E501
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
                category_user_id=stmt_section8.excluded.category_user_id,
                category_term_id=stmt_section8.excluded.category_term_id,
                category_dust_route_id=stmt_section8.excluded.category_dust_route_id,  # noqa E501
                category_measurement_id=stmt_section8.excluded.category_measurement_id,  # noqa E501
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
                sds_section8_dnel_dmel_id=stmt_material.excluded.sds_section8_dnel_dmel_id,  # noqa E501
                material_name=stmt_material.excluded.material_name,
                deleted_at=stmt_material.excluded.deleted_at,
            ),
        )

        stmt_cas = insert(SdsSection8DNELDMELCas)
        update_stmt_cas = stmt_cas.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_cas.excluded.sds_id,
                sds_section8_dnel_dmel_material_id=stmt_cas.excluded.sds_section8_dnel_dmel_material_id,  # noqa E501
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
                seq_section8 = Sequence(
                    "sds_section8_dnel_dmel_id_seq", start=1)
                section8_id = db.execute(seq_section8)
            sds_section8_dnel_dmel_list.append(
                dict(
                    id=section8_id,
                    sds_id=sds_id,
                    sds_product_id=section8.sds_product_id,
                    category_user_id=section8.category_user_id,
                    category_term_id=section8.category_term_id,
                    category_dust_route_id=section8.category_dust_route_id,
                    category_measurement_id=section8.category_measurement_id,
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
                    seq_cas = Sequence(
                        "sds_section8_dnel_dmel_cas_id_seq", start=1)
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
                category_user_id=section8.category_user_id,
                category_term_id=section8.category_term_id,
                category_dust_route_id=section8.category_dust_route_id,
                category_measurement_id=section8.category_measurement_id,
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
                        sds_section8_dnel_dmel_id=material.sds_section8_dnel_dmel_id,  # noqa E501
                        material_name=material.material_name,
                        deleted_at=material.deleted_at,
                        cas_list=[
                            SdsSection8DNELDMELCas(
                                id=cas.id,
                                sds_id=sds_id,
                                sds_section8_dnel_dmel_material_id=cas.sds_section8_dnel_dmel_material_id,  # noqa E501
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

        db.execute(update_stmt, sds_section9_list)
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
            )
            for section9 in obj_in
        ]

        return sds_section9_list

    def update_section9_flash_point(
        self, db: Session, sds_id: str, obj_in: List[SdsSection9FlashPointUpdate],  # noqa E501
    ) -> List[SdsSection9FlashPoint]:
        if len(obj_in) == 0:
            return []

        stmt_flash_point = insert(SdsSection9FlashPoint)
        update_stmt_flash_point = stmt_flash_point.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_flash_point.excluded.sds_id,
                sds_product_id=stmt_flash_point.excluded.sds_product_id,
                flash_point=stmt_flash_point.excluded.flash_point,
                unit_id=stmt_flash_point.excluded.unit_id,
                flash_point_min=stmt_flash_point.excluded.flash_point_min,
                flash_point_max=stmt_flash_point.excluded.flash_point_max,
                flash_point_inequality_sign=stmt_flash_point.excluded.flash_point_inequality_sign,  # noqa E501
                measurement_method=stmt_flash_point.excluded.measurement_method,  # noqa E501
                deleted_at=stmt_flash_point.excluded.deleted_at,
            ),
        )

        sds_section9_flash_point_list = []
        for flash_point in obj_in:
            flash_point_id = flash_point.id
            if flash_point_id == 0:
                seq_flash_point = Sequence(
                    "sds_section9_flash_point_id_seq", start=1)
                flash_point_id = db.execute(seq_flash_point)
            sds_section9_flash_point_list.append(
                dict(
                    id=flash_point_id,
                    sds_id=sds_id,
                    sds_product_id=flash_point.sds_product_id,
                    flash_point=flash_point.flash_point,
                    unit_id=flash_point.unit_id,
                    flash_point_min=flash_point.flash_point_min,
                    flash_point_max=flash_point.flash_point_max,
                    flash_point_inequality_sign=flash_point.flash_point_inequality_sign,  # noqa E501
                    measurement_method=flash_point.measurement_method,
                    deleted_at=flash_point.deleted_at,
                )
            )

        db.flush()
        if len(sds_section9_flash_point_list) > 0:
            db.execute(update_stmt_flash_point, sds_section9_flash_point_list)
            db.flush()

        flash_point_list = [
            SdsSection9FlashPoint(
                id=flash_point.id,
                sds_id=sds_id,
                sds_product_id=flash_point.sds_product_id,
                flash_point=flash_point.flash_point,
                unit_id=flash_point.unit_id,
                flash_point_min=flash_point.flash_point_min,
                flash_point_max=flash_point.flash_point_max,
                flash_point_inequality_sign=flash_point.flash_point_inequality_sign,  # noqa E501
                measurement_method=flash_point.measurement_method,
                deleted_at=flash_point.deleted_at,
            )
            for flash_point in obj_in
        ]

        return flash_point_list

    def update_section9_boiling_point(
        self, db: Session, sds_id: str, obj_in: List[SdsSection9BoilingPointUpdate],  # noqa E501
    ) -> List[SdsSection9BoilingPoint]:
        if len(obj_in) == 0:
            return []

        stmt_boiling_point = insert(SdsSection9BoilingPoint)
        update_stmt_boiling_point = stmt_boiling_point.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt_boiling_point.excluded.sds_id,
                sds_product_id=stmt_boiling_point.excluded.sds_product_id,
                boiling_point=stmt_boiling_point.excluded.boiling_point,
                unit_id=stmt_boiling_point.excluded.unit_id,  # noqa E501
                boiling_point_min=stmt_boiling_point.excluded.boiling_point_min,  # noqa E501
                boiling_point_max=stmt_boiling_point.excluded.boiling_point_max,  # noqa E501
                boiling_point_inequality_sign=stmt_boiling_point.excluded.boiling_point_inequality_sign,  # noqa E501
                measurement_method=stmt_boiling_point.excluded.measurement_method,  # noqa E501
                deleted_at=stmt_boiling_point.excluded.deleted_at,
            ),
        )

        sds_section9_boiling_point_list = []
        for boiling_point in obj_in:
            boiling_point_id = boiling_point.id
            if boiling_point_id == 0:
                seq_boiling_point = Sequence(
                    "sds_section9_boiling_point_id_seq", start=1)
                boiling_point_id = db.execute(seq_boiling_point)
            sds_section9_boiling_point_list.append(
                dict(
                    id=boiling_point_id,
                    sds_id=sds_id,
                    sds_product_id=boiling_point.sds_product_id,
                    boiling_point=boiling_point.boiling_point,
                    unit_id=boiling_point.unit_id,
                    boiling_point_min=boiling_point.boiling_point_min,
                    boiling_point_max=boiling_point.boiling_point_max,
                    boiling_point_inequality_sign=boiling_point.boiling_point_inequality_sign,  # noqa E501
                    measurement_method=boiling_point.measurement_method,
                    deleted_at=boiling_point.deleted_at,
                )
            )

        if len(sds_section9_boiling_point_list) > 0:
            db.execute(update_stmt_boiling_point,
                       sds_section9_boiling_point_list)
            db.flush()
        sds_section9_list = [
            SdsSection9BoilingPoint(
                id=boiling_point.id,
                sds_id=sds_id,
                sds_product_id=boiling_point.sds_product_id,
                boiling_point=boiling_point.boiling_point,
                unit_id=boiling_point.unit_id,
                boiling_point_min=boiling_point.boiling_point_min,
                boiling_point_max=boiling_point.boiling_point_max,
                boiling_point_inequality_sign=boiling_point.boiling_point_inequality_sign,  # noqa E501
                measurement_method=boiling_point.measurement_method,
                deleted_at=boiling_point.deleted_at,
            )
            for boiling_point in obj_in
        ]

        return sds_section9_list

    def update_section14(
        self, db: Session, sds_id: str, obj_in: SdsSection14Update,
    ) -> SdsSection14:
        section14 = db.query(SdsSection14).filter(
            SdsSection14.sds_id == sds_id).first()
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

        db.query(SdsSection15Cas).filter(
            SdsSection15Cas.sds_id == sds_id).delete()
        db.flush()

        stmt = insert(SdsSection15)
        update_stmt = stmt.on_conflict_do_update(
            index_elements=["id"],
            set_=dict(
                sds_id=stmt.excluded.sds_id,
                sds_product_id=stmt.excluded.sds_product_id,
                law_id=stmt.excluded.law_id,
                regulation1_id=stmt.excluded.regulation1_id,
                regulation2_id=stmt.excluded.regulation2_id,
                regulation3_id=stmt.excluded.regulation3_id,
                regulation4_id=stmt.excluded.regulation4_id,
                regulation5_id=stmt.excluded.regulation5_id,
                text=stmt.excluded.text,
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
                sds_section15_material_id=stmt_cas.excluded.sds_section15_material_id,  # noqa E501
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
                    law_id=section15.law_id,
                    regulation1_id=section15.regulation1_id,
                    regulation2_id=section15.regulation2_id,
                    regulation3_id=section15.regulation3_id,
                    regulation4_id=section15.regulation4_id,
                    regulation5_id=section15.regulation5_id,
                    text=section15.text,
                    applicable=section15.applicable,
                    deleted_at=section15.deleted_at,
                )
            )
            for material in section15.material_list:
                material_id = material.id
                if material_id == 0:
                    seq_material = Sequence(
                        "sds_section15_material_id_seq", start=1)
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
                law_id=section15.law_id,
                regulation1_id=section15.regulation1_id,
                regulation2_id=section15.regulation2_id,
                regulation3_id=section15.regulation3_id,
                regulation4_id=section15.regulation4_id,
                regulation5_id=section15.regulation5_id,
                applicable=section15.applicable,
                text=section15.text,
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
                                sds_section15_material_id=cas.sds_section15_material_id,  # noqa E501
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


sds_section = CRUDSds(Sds)