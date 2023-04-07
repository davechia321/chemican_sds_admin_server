from typing import Any, List, Optional
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app import crud
from app.api import deps
from app.constant.enum import StatusId
from app.models.user import User
from app.schemas.assistant_log_cross_check import AssistantLogCrossCheckUpdate
from app.schemas.sds import SdsUpdate, SdsUpdateStatusId
from app.schemas.sds_section1 import (
    SdsSection1ManufacturerUpdate,
    SdsSection1ImporterUpdate,
)
from app.schemas.sds_product import SdsProductUpdate
from app.schemas.sds_section2_ghs import (
    SdsSection2GhsReproductiveToxicityUpdate,
    SdsSection2GhsToxicityRepeatedExposureUpdate,
    SdsSection2GhsToxicitySingleExposureUpdate,
    SdsSection2GhsUpdate,
)
from app.schemas.sds_section2_label import SdsSection2LabelUpdate
from app.schemas.sds_section3 import SdsSection3CasUpdate, SdsSection3Update
from app.schemas.sds_section8 import (
    SdsSection8Update,
    SdsSection8ACGIHUpdate,
    SdsSection8ACGIHMaterialUpdate,
    SdsSection8ACGIHCasUpdate,
    SdsSection8DNELDMELUpdate,
    SdsSection8DNELDMELMaterialUpdate,
    SdsSection8DNELDMELCasUpdate,
    SdsSection8JSOHUpdate,
    SdsSection8JSOHMaterialUpdate,
    SdsSection8JSOHCasUpdate,
)
from app.schemas.sds_section9 import SdsSection9Update
from app.schemas.sds_section14 import SdsSection14Update


router = APIRouter()


class GetCrossCheckingLogsUnitSdsProductSection3Cas(BaseModel):
    id: int
    cas_number: str
    sds_id: str
    sds_section3_id: str
    created_at: str
    updated_at: str
    deleted_at: Optional[datetime]


class GetCrossCheckingLogsUnitSdsProductSection3(BaseModel):
    id: int
    material_name: str
    concentration: str
    encs_number: str
    ishl_number: str
    sds_id: str
    sds_product_id: str
    sds_section3_cas_list: List[GetCrossCheckingLogsUnitSdsProductSection3Cas]


class GetCrossCheckingLogsUnitSdsProduct(BaseModel):
    id: int
    name: str
    sds_id: str
    sds_section3_list: List[GetCrossCheckingLogsUnitSdsProductSection3]
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class GetCrossCheckingLogsUnitSds(BaseModel):
    id: int
    uuid: str
    name: str
    note: str
    status_id: int
    timestamp: int
    updated_by: str
    company_id: str
    published_at: Optional[datetime]
    revised_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]
    sds_products: List[GetCrossCheckingLogsUnitSdsProduct]


class GetCrossCheckingLogsUnitUser(BaseModel):
    uuid: str
    email: str
    name: str


class GetCrossCheckingLogsUnit(BaseModel):
    id: int
    sds_id: str
    user_id: str
    started_at: Optional[datetime]
    ended_at: Optional[datetime]
    user: GetCrossCheckingLogsUnitUser
    sds: GetCrossCheckingLogsUnitSds
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class GetCrossCheckingLogs(BaseModel):
    assistant_log_cross_checks: List[GetCrossCheckingLogsUnit]
    total: int


class UpdateCrossCheckingLogLog(BaseModel):
    id: int
    sds_id: str
    user_id: str
    started_at: Optional[datetime]
    ended_at: Optional[datetime]
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]


class UpdateCrossCheckingLog(BaseModel):
    assistant_log_cross_check: UpdateCrossCheckingLogLog


@router.get("/{user_id}", response_model=GetCrossCheckingLogs)
def get_cross_checking_logs(
    *,
    db: Session = Depends(deps.get_db),
    user_id: str = "",
    page: int = Query(default=0),
    limit: int = Query(default=50),
    status_id_list: List[int] = Query(default=[]),
    show_deleted_sds: bool = Query(default=False),
    current_user: User = Depends(deps.is_supervisor_and_more),
    auth_user: User = Depends(deps.is_auth),
) -> Any:
    try:
        assistant_log_cross_check_list = crud.assistant_log_cross_check.get_by_user_id(
            db=db,
            user_id=user_id,
            offset=page * limit,
            limit=limit,
            status_id_list=status_id_list,
            show_deleted_sds=show_deleted_sds,
        )

        total = crud.assistant_log_cross_check.count_by_user_id(
            db=db,
            user_id=user_id,
            status_id_list=status_id_list,
            show_deleted_sds=show_deleted_sds,
        )

        res = jsonable_encoder(
            {
                "assistant_log_cross_checks": assistant_log_cross_check_list,
                "total": total,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.put(
    "/{assistant_log_cross_check_id}/end", response_model=UpdateCrossCheckingLog
)
def update_cross_checking_log_end(
    *,
    db: Session = Depends(deps.get_db),
    assistant_log_cross_check_id: int = 0,
    current_user: User = Depends(deps.is_supervisor_and_more),
) -> Any:
    try:
        prev_assistant_log_cross_check = crud.assistant_log_cross_check.get_by_id(
            db=db,
            id=assistant_log_cross_check_id,
        )
        if prev_assistant_log_cross_check is None:
            print("No Data")
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        prev_sds = crud.sds.get_sds(db=db, uuid=prev_assistant_log_cross_check.sds_id)
        if prev_sds is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )
        if prev_sds.status_id >= StatusId.PROCESSED:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        # DBに保存(status_idだけ更新して、あとは元の値のまま)
        obj_in = SdsUpdateStatusId(
            status_id=StatusId.CROSSCHECK_DONE,
        )
        crud.sds.update_sds_status_id(db=db, db_obj=prev_sds, obj_in=obj_in)

        obj_in_assistant_log_cross_check = AssistantLogCrossCheckUpdate(
            id=assistant_log_cross_check_id,
            started_at=prev_assistant_log_cross_check.started_at,
            ended_at=datetime.now(),
            user_id=prev_assistant_log_cross_check.user_id,
            sds_id=prev_assistant_log_cross_check.sds_id,
            deleted_at=None,
        )

        # DBに保存(status_idだけ更新して、あとは元の値のまま)
        obj_in = SdsUpdate(
            uuid=str(prev_sds.uuid),
            company_id=str(prev_sds.company_id),
            deleted_at=prev_sds.deleted_at,
            name=prev_sds.name,
            timestamp=prev_sds.timestamp,
            updated_by=prev_sds.updated_by,
            published_at=prev_sds.published_at,
            revised_at=prev_sds.revised_at,
            status_id=StatusId.CROSSCHECK_DONE,
            note=prev_sds.note,
            sds_products=[
                SdsProductUpdate(
                    sds_id=product.sds_id,
                    name=product.name,
                    deleted_at=product.deleted_at,
                    sds_section1_importers=[
                        SdsSection1ImporterUpdate(
                            sds_id=importer.sds_id,
                            sds_product_id=importer.sds_product_id,
                            name=importer.name,
                            address=importer.address,
                            phone=importer.phone,
                            deleted_at=importer.deleted_at,
                        )
                        for importer in product.sds_section1_importers
                    ],
                    sds_section1_manufacturers=[
                        SdsSection1ManufacturerUpdate(
                            sds_id=manufacturer.sds_id,
                            sds_product_id=manufacturer.sds_product_id,
                            name=manufacturer.name,
                            address=manufacturer.address,
                            phone=manufacturer.phone,
                            deleted_at=manufacturer.deleted_at,
                        )
                        for manufacturer in product.sds_section1_manufacturers
                    ],
                    sds_section2_ghs=SdsSection2GhsUpdate(
                        sds_id=product.sds_section2_ghs.sds_id,
                        sds_product_id=0,
                        explosives=product.sds_section2_ghs.explosives,
                        flammable_gases=product.sds_section2_ghs.flammable_gases,
                        aerosols=product.sds_section2_ghs.aerosols,
                        oxidizing_gases=product.sds_section2_ghs.oxidizing_gases,
                        gases_under_pressure=product.sds_section2_ghs.gases_under_pressure,
                        flammable_liquids=product.sds_section2_ghs.flammable_liquids,
                        flammable_solids=product.sds_section2_ghs.flammable_solids,
                        self_reactive=product.sds_section2_ghs.self_reactive,
                        pyrophoric_liquids=product.sds_section2_ghs.pyrophoric_liquids,
                        pyrophoric_solids=product.sds_section2_ghs.pyrophoric_solids,
                        self_heating=product.sds_section2_ghs.self_heating,
                        substances_and_mixtures=product.sds_section2_ghs.substances_and_mixtures,
                        oxidizing_liquids=product.sds_section2_ghs.oxidizing_liquids,
                        oxidizing_solids=product.sds_section2_ghs.oxidizing_solids,
                        organic_peroxides=product.sds_section2_ghs.organic_peroxides,
                        corrosive_to_metals=product.sds_section2_ghs.corrosive_to_metals,
                        desensitized_explosives=product.sds_section2_ghs.desensitized_explosives,
                        acute_toxicity_oral=product.sds_section2_ghs.acute_toxicity_oral,
                        acute_toxicity_dermal=product.sds_section2_ghs.acute_toxicity_dermal,
                        acute_toxicity_inhalation_gases=product.sds_section2_ghs.acute_toxicity_inhalation_gases,
                        acute_toxicity_inhalation_vapours=product.sds_section2_ghs.acute_toxicity_inhalation_vapours,
                        acute_toxicity_inhalation_dusts=product.sds_section2_ghs.acute_toxicity_inhalation_dusts,
                        acute_toxicity_inhalation_mists=product.sds_section2_ghs.acute_toxicity_inhalation_mists,
                        skin_corrosion_irritation=product.sds_section2_ghs.skin_corrosion_irritation,
                        serious_eye_damage_irritation=product.sds_section2_ghs.serious_eye_damage_irritation,
                        respiratory_sensitization=product.sds_section2_ghs.respiratory_sensitization,
                        skin_sensitization=product.sds_section2_ghs.skin_sensitization,
                        germ_cell_mutagenicity=product.sds_section2_ghs.germ_cell_mutagenicity,
                        carcinogenicity=product.sds_section2_ghs.carcinogenicity,
                        aspiration_hazard=product.sds_section2_ghs.aspiration_hazard,
                        hazardous_to_the_aquatic_environment_acute=product.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute,  # noqa
                        hazardous_to_the_aquatic_environment_long_term=product.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term,  # noqa
                        hazardous_to_the_ozone_layer=product.sds_section2_ghs.hazardous_to_the_ozone_layer,
                    ),
                    sds_section2_label=SdsSection2LabelUpdate(
                        sds_id=product.sds_section2_label.sds_id,
                        sds_product_id=0,
                        bomb=product.sds_section2_label.bomb,
                        fire=product.sds_section2_label.fire,
                        fire_circle=product.sds_section2_label.fire_circle,
                        gas=product.sds_section2_label.gas,
                        toxic=product.sds_section2_label.toxic,
                        corrosion=product.sds_section2_label.corrosion,
                        exclamation=product.sds_section2_label.exclamation,
                        health=product.sds_section2_label.health,
                        environment=product.sds_section2_label.environment,
                        signal_words=product.sds_section2_label.signal_words,
                    ),
                    sds_section2_ghs_reproductive_toxicities=[
                        SdsSection2GhsReproductiveToxicityUpdate(
                            sds_id=rt.sds_id, text=rt.text, deleted_at=rt.deleted_at,
                        )
                        for rt in product.sds_section2_ghs_reproductive_toxicities
                    ],
                    sds_section2_ghs_toxicity_single_exposures=[
                        SdsSection2GhsToxicitySingleExposureUpdate(
                            sds_id=tse.sds_id, text=tse.text, deleted_at=tse.deleted_at,
                        )
                        for tse in product.sds_section2_ghs_toxicity_single_exposures
                    ],
                    sds_section2_ghs_toxicity_repeated_exposures=[
                        SdsSection2GhsToxicityRepeatedExposureUpdate(
                            sds_id=tre.sds_id, text=tre.text, deleted_at=tre.deleted_at,
                        )
                        for tre in product.sds_section2_ghs_toxicity_repeated_exposures
                    ],
                    sds_section3_list=[
                        SdsSection3Update(
                            material_name=section3.material_name,
                            concentration=section3.concentration,
                            encs_number=section3.encs_number,
                            ishl_number=section3.ishl_number,
                            deleted_at=section3.deleted_at,
                            sds_section3_cas_list=[
                                SdsSection3CasUpdate(
                                    cas_number=cas.cas_number,
                                    deleted_at=cas.deleted_at,
                                )
                                for cas in section3.sds_section3_cas_list
                            ],
                        )
                        for section3 in product.sds_section3_list
                    ],
                    sds_section8_jsoh_list=[
                        SdsSection8JSOHUpdate(
                            category_concentration=section8.category_concentration,
                            category_dust=section8.category_dust,
                            category_dust_respirable=section8.category_dust_respirable,
                            ppm=section8.ppm,
                            amount=section8.amount,
                            other=section8.other,
                            material_list=[
                                SdsSection8JSOHMaterialUpdate(
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection8JSOHCasUpdate(
                                            cas_number=cas.cas_number,
                                        )
                                        for cas in material.cas_list
                                    ],
                                )
                                for material in section8.material_list
                            ],
                        )
                        for section8 in product.sds_section8_jsoh_list
                    ],
                    sds_section8_dnel_dmel_list=[
                        SdsSection8DNELDMELUpdate(
                            category_user=section8.category_user,
                            category_term=section8.category_term,
                            category_dust_route=section8.category_dust_route,
                            category_measurement=section8.category_measurement,
                            ppm=section8.ppm,
                            amount=section8.amount,
                            other=section8.other,
                            material_list=[
                                SdsSection8DNELDMELMaterialUpdate(
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection8DNELDMELCasUpdate(
                                            cas_number=cas.cas_number,
                                        )
                                        for cas in material.cas_list
                                    ],
                                )
                                for material in section8.material_list
                            ],
                        )
                        for section8 in product.sds_section8_dnel_dmel_list
                    ],
                    sds_section8_acgih_list=[
                        SdsSection8ACGIHUpdate(
                            category=section8.category,
                            ppm=section8.ppm,
                            amount=section8.amount,
                            other=section8.other,
                            material_list=[
                                SdsSection8ACGIHMaterialUpdate(
                                    material_name=material.material_name,
                                    cas_list=[
                                        SdsSection8ACGIHCasUpdate(
                                            cas_number=cas.cas_number,
                                        )
                                        for cas in material.cas_list
                                    ],
                                )
                                for material in section8.material_list
                            ],
                        )
                        for section8 in product.sds_section8_acgih_list
                    ],
                    sds_section9_list=[
                        SdsSection9Update(
                            sds_id=section9.sds_id,
                            sds_product_id=section9.sds_product_id,
                            condition=section9.condition,
                            flash_point=section9.flash_point,
                            physical_condition=section9.physical_condition,
                            form=section9.form,
                            measurement_method=section9.measurement_method,
                            deleted_at=section9.deleted_at,
                        )
                        for section9 in product.sds_section9_list
                    ],
                )
                for product in prev_sds.sds_products
            ],
            sds_section8_list=[
                SdsSection8Update(skin_protection=section8.skin_protection,)
                for section8 in prev_sds.sds_section8_list
            ],
            sds_section14=SdsSection14Update(
                sds_id=prev_sds.sds_section14.sds_id,
                un_number=prev_sds.sds_section14.un_number,
                deleted_at=prev_sds.sds_section14.deleted_at,
            ),
        )
        assistant_log_cross_check = crud.assistant_log_cross_check.update(
            db=db,
            id=assistant_log_cross_check_id,
            obj_in=obj_in_assistant_log_cross_check,
        )
        res = jsonable_encoder(
            {
                "assistant_log_cross_check": assistant_log_cross_check,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )
