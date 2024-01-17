from typing import Optional

from app.crud.base import CRUDBase
from app import schemas
from app.models.sds_section_updated_by_ai import SdsSectionUpdatedByAi
from sqlalchemy.orm import Session


class CRUDSdsSectionUpdatedByAi(CRUDBase[
    SdsSectionUpdatedByAi,
    schemas.SdsSectionUpdatedByAiBase,
    schemas.SdsSectionUpdatedByAiCreate,
]):
    def get(
        self,
        db: Session,
        *,
        sds_id: str,
    ) -> Optional[SdsSectionUpdatedByAi]:
        sds_section_updated_by_ai: Optional[SdsSectionUpdatedByAi] = (
            db
            .query(SdsSectionUpdatedByAi)
            .filter(SdsSectionUpdatedByAi.sds_id == sds_id)
            .first()
        )
        if sds_section_updated_by_ai is None:
            return None

        return sds_section_updated_by_ai

    def update(
        self,
        db: Session,
        *,
        sds_id: str,
        obj_in: schemas.SdsSectionUpdatedByAiUpdate,
    ) -> Optional[SdsSectionUpdatedByAi]:
        sds_section_updated_by_ai: Optional[SdsSectionUpdatedByAi] = (
            db
            .query(SdsSectionUpdatedByAi)
            .filter(SdsSectionUpdatedByAi.sds_id == sds_id)
            .first()
        )
        if sds_section_updated_by_ai is None:
            raise Exception('sds_section_updated_by_ai is None')
        
        sds_section_updated_by_ai.is_updated_section0 = obj_in.is_updated_section0
        sds_section_updated_by_ai.is_updated_product = obj_in.is_updated_product
        sds_section_updated_by_ai.is_updated_section1 = obj_in.is_updated_section1
        sds_section_updated_by_ai.is_updated_section2_ghs = obj_in.is_updated_section2_ghs
        sds_section_updated_by_ai.is_updated_section2_label = obj_in.is_updated_section2_label
        sds_section_updated_by_ai.is_updated_section3 = obj_in.is_updated_section3
        sds_section_updated_by_ai.is_updated_section8 = obj_in.is_updated_section8
        sds_section_updated_by_ai.is_updated_section8_acgih = obj_in.is_updated_section8_acgih
        sds_section_updated_by_ai.is_updated_section8_jsoh = obj_in.is_updated_section8_jsoh
        sds_section_updated_by_ai.is_updated_section8_dnel_dmel = obj_in.is_updated_section8_dnel_dmel
        sds_section_updated_by_ai.is_updated_section9 = obj_in.is_updated_section9
        sds_section_updated_by_ai.is_updated_section14 = obj_in.is_updated_section14
        sds_section_updated_by_ai.is_updated_section15 = obj_in.is_updated_section15

        db.flush()

        return sds_section_updated_by_ai


sds_section_update_by_ai = CRUDSdsSectionUpdatedByAi(SdsSectionUpdatedByAi)
