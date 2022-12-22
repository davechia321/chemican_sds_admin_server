import copy
import json
import traceback
from datetime import datetime
from typing import Any, List, Optional

import pandas as pd
from app import crud
from app.api import deps
from app.constant.constant import IS_LABEL_EXIST, LABEL_DICT, SEPARATOR
from app.constant.enum import RoleId, StatusId
from app.models.user import User
from app.plugin.dateparser import convertDate
from app.schemas.assistant_log import (
    AssistantLogUpdate,
    AssistantLogCreate,
    AssistantLogBase,
)
from app.schemas.sds import SdsBase, SdsUpdate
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
from app.schemas.sds_section9 import SdsSection9Update
from app.schemas.sds_section14 import SdsSection14Update
from fastapi import APIRouter, Depends, File, Form, HTTPException, Query, UploadFile
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from sqlalchemy.orm import Session

router = APIRouter()


class GetSdses(BaseModel):
    sdses: List[SdsBase]
    total: int


class UpdateAdminSdsByExcel(BaseModel):
    sdses: SdsBase


class UpdateAdminSdsStartWork(BaseModel):
    sds: SdsBase
    assistant_log: AssistantLogBase


@router.get("", response_model=GetSdses)
def get_sdses(
    *,
    db: Session = Depends(deps.get_db),
    limit: Optional[int] = Query(None),
    page: Optional[int] = Query(None),
    status_id_list: Optional[List[int]] = Query(None),
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        if limit is None:
            limit = 15
        if page is None:
            page = 0
        if status_id_list is None:
            status_id_list = status_id_list = StatusId.to_list()
        if current_user.role_id == RoleId.ASSISTANT:
            limit = 15
            page = 0

        sdses = crud.sds.get_sdses(
            db=db,
            skip=page * limit,
            limit=limit,
            status_id_list=status_id_list,
        )

        total = crud.sds.count_sdses(
            db=db,
            status_id_list=status_id_list,
        )

        res = jsonable_encoder(
            {
                "sdses": sdses,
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


@router.get("/{sds_uuid}")
def get_sds(
    *,
    db: Session = Depends(deps.get_db),
    sds_uuid: str = "",
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        sds = crud.sds.get_sds(db=db, uuid=sds_uuid)
        if sds is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        res = jsonable_encoder(
            {
                "sds": sds,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.put("/{sds_uuid}/excel", response_model=UpdateAdminSdsByExcel)
def update_admin_sds_by_excel(
    *,
    db: Session = Depends(deps.get_db),
    file: UploadFile = File(...),
    status_id: int = Form(default=30000),
    assistant_log_id: int = Form(...),
    sds_uuid: str = "",
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        SWAP_LABEL_DICT = {v: k for k, v in LABEL_DICT.items()}

        excel_bytes = file.file.read()

        df_section0 = pd.read_excel(
            excel_bytes, sheet_name="日時 - ファイル名", engine="openpyxl"
        ).iloc[2:3, 0:3]
        df_section0 = df_section0.where(df_section0.notnull(), None)
        df_section1 = pd.read_excel(
            excel_bytes, sheet_name="第1章 - Section 1", engine="openpyxl"
        ).iloc[2:7, 0:16]
        df_section2 = pd.read_excel(
            excel_bytes, sheet_name="第2章 - Section 2", engine="openpyxl"
        ).iloc[0:7, 0:62]
        df_section3 = pd.read_excel(
            excel_bytes, sheet_name="第3章 - Section 3", engine="openpyxl"
        ).iloc[2:22, 0:15]
        df_section9 = pd.read_excel(
            excel_bytes, sheet_name="第9章 - Section 9", engine="openpyxl"
        ).iloc[2:5, 0:7]
        df_section14 = pd.read_excel(
            excel_bytes, sheet_name="第14章 - Section 14", engine="openpyxl"
        ).iloc[2:4, 0:2]

        # section0のパース
        published_at = df_section0.iloc[0, 1]
        revised_at = df_section0.iloc[0, 2]

        if published_at is not None:
            published_at = convertDate(published_at)

        if revised_at is not None:
            revised_at = convertDate(revised_at)

        # section1のパース
        len_manufacturer = max(df_section1.iloc[:, 1:4].count().max(), 1)
        len_importer = max(df_section1.iloc[:, 8:15].count().max(), 1)

        sds_products: List[SdsProductUpdate] = []
        product_names = df_section1.iloc[:, 1].dropna(how="any").to_list()

        for product_name in product_names:
            sds_section1_importers: List[SdsSection1ImporterUpdate] = []
            sds_section1_manufacturers: List[SdsSection1ManufacturerUpdate] = []
            for row in (
                df_section1[df_section1.iloc[:, 1] == product_name]
                .fillna("")
                .itertuples(name=None)
            ):
                manufacturer_name = row[2]
                manufacturer_address = row[3]
                manufacturer_phone = "|".join(list(row[4:9]))
                if manufacturer_name != "":
                    sds_section1_manufacturers.append(
                        SdsSection1ManufacturerUpdate(
                            sds_id=sds_uuid,
                            sds_product_id=0,
                            name=manufacturer_name,
                            address=manufacturer_address,
                            phone=manufacturer_phone,
                        )
                    )
            for row in (
                df_section1[df_section1.iloc[:, 1] == product_name]
                .fillna("")
                .itertuples(name=None)
            ):
                importer_name = row[10]
                importer_address = row[11]
                importer_phone = "|".join(list(row[12:17]))
                if importer_name != "":
                    sds_section1_importers.append(
                        SdsSection1ImporterUpdate(
                            sds_id=sds_uuid,
                            sds_product_id=0,
                            name=importer_name,
                            address=importer_address,
                            phone=importer_phone,
                        )
                    )

            # section9のパース
            sds_section9_list: List[SdsSection9Update] = []
            for row in (
                df_section9[df_section9.iloc[:, 1] == product_name]
                .fillna("")
                .itertuples(name=None)
            ):
                condition = row[3]
                flash_point = row[4]
                physical_condition = row[5]
                form = row[6]
                measurement_method = row[7]
                sds_section9_list.append(
                    SdsSection9Update(
                        sds_id=sds_uuid,
                        sds_product_id=0,
                        condition=condition,
                        flash_point=flash_point,
                        physical_condition=physical_condition,
                        form=form,
                        measurement_method=measurement_method,
                    )
                )

            sds_products.append(
                SdsProductUpdate(
                    name=product_name,
                    sds_id=sds_uuid,
                    deleted_at=None,
                    sds_section3_list=[],
                    sds_section1_importers=sds_section1_importers,
                    sds_section1_manufacturers=sds_section1_manufacturers,
                    sds_section9_list=sds_section9_list,
                )
            )

        ######### dataカラムを削除したら不要になる
        manufacturer = []
        importer = []
        for i in range(len_manufacturer):
            name = df_section1.fillna("").iloc[i, 2]
            address = df_section1.fillna("").iloc[i, 3]
            phone = df_section1.iloc[i, 4:9].str.cat(sep="|")
            manufacturer.append(
                {
                    "1": {
                        "text": name,
                        "label": "1_Manufacturer_Supplier_name",
                        "section": 1,
                        "bbox": [0, 0, 0, 0],
                    },
                    "2": {
                        "text": address,
                        "label": "2_Manufacturer_Supplier_address",
                        "section": 1,
                        "bbox": [0, 0, 0, 0],
                    },
                    "3": {
                        "text": phone,
                        "label": "3_Manufacturer_Supplier_phone_number",
                        "section": 1,
                        "bbox": [0, 0, 0, 0],
                    },
                }
            )
        for i in range(len_importer):
            name = df_section1.fillna("").iloc[i, 9]
            address = df_section1.fillna("").iloc[i, 10]
            phone = df_section1.iloc[i, 11:16].str.cat(sep="|")
            importer.append(
                {
                    "1": {
                        "text": name,
                        "label": "1_Manufacturer_Supplier_name",
                        "section": 1,
                        "bbox": [0, 0, 0, 0],
                    },
                    "2": {
                        "text": address,
                        "label": "2_Manufacturer_Supplier_address",
                        "section": 1,
                        "bbox": [0, 0, 0, 0],
                    },
                    "3": {
                        "text": phone,
                        "label": "3_Manufacturer_Supplier_phone_number",
                        "section": 1,
                        "bbox": [0, 0, 0, 0],
                    },
                }
            )
        sec1 = {
            "manufacturer": manufacturer,
            "importer": importer,
        }
        #########################

        # section2 ghsのパース
        df_ghs_label = df_section2.iloc[2:3, 0:9]

        bomb = "1" if df_ghs_label.iloc[0, 0] == IS_LABEL_EXIST else "0"
        fire = "1" if df_ghs_label.iloc[0, 1] == IS_LABEL_EXIST else "0"
        fire_circle = "1" if df_ghs_label.iloc[0, 2] == IS_LABEL_EXIST else "0"
        gas = "1" if df_ghs_label.iloc[0, 3] == IS_LABEL_EXIST else "0"
        corrosion = "1" if df_ghs_label.iloc[0, 4] == IS_LABEL_EXIST else "0"
        toxic = "1" if df_ghs_label.iloc[0, 5] == IS_LABEL_EXIST else "0"
        exclamation = "1" if df_ghs_label.iloc[0, 6] == IS_LABEL_EXIST else "0"
        health = "1" if df_ghs_label.iloc[0, 7] == IS_LABEL_EXIST else "0"
        environment = "1" if df_ghs_label.iloc[0, 8] == IS_LABEL_EXIST else "0"
        sds_section2_label = SdsSection2LabelUpdate(
            sds_id=sds_uuid,
            bomb=True if df_ghs_label.iloc[0, 0] == IS_LABEL_EXIST else False,
            fire=True if df_ghs_label.iloc[0, 1] == IS_LABEL_EXIST else False,
            fire_circle=True if df_ghs_label.iloc[0, 2] == IS_LABEL_EXIST else False,
            gas=True if df_ghs_label.iloc[0, 3] == IS_LABEL_EXIST else False,
            toxic=True if df_ghs_label.iloc[0, 4] == IS_LABEL_EXIST else False,
            corrosion=True if df_ghs_label.iloc[0, 5] == IS_LABEL_EXIST else False,
            exclamation=True if df_ghs_label.iloc[0, 6] == IS_LABEL_EXIST else False,
            health=True if df_ghs_label.iloc[0, 7] == IS_LABEL_EXIST else False,
            environment=True if df_ghs_label.iloc[0, 8] == IS_LABEL_EXIST else False,
        )
        sec2_ghs = {
            "bomb": {
                "text": bomb,
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "fire": {
                "text": fire,
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "fire_circle": {
                "text": fire_circle,
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "gas": {
                "text": gas,
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "corrosion": {
                "text": corrosion,
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "toxic": {
                "text": toxic,
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "exclamation": {
                "text": exclamation,
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "health": {
                "text": health,
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "environment": {
                "text": environment,
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
        }
        sec2 = {}

        df_ghs = df_section2.iloc[0:7, 9:62]
        sds_section2_ghs = SdsSection2GhsUpdate(
            sds_id=sds_uuid,
            deleted_at=None,
            explosives=df_ghs.iloc[2:, 0].str.cat(sep=SEPARATOR),
            flammable_gases=df_ghs.iloc[2:, 1].str.cat(sep=SEPARATOR),
            aerosols=df_ghs.iloc[2:, 2].str.cat(sep=SEPARATOR),
            oxidizing_gases=df_ghs.iloc[2:, 3].str.cat(sep=SEPARATOR),
            gases_under_pressure=df_ghs.iloc[2:, 4].str.cat(sep=SEPARATOR),
            flammable_liquids=df_ghs.iloc[2:, 5].str.cat(sep=SEPARATOR),
            flammable_solids=df_ghs.iloc[2:, 6].str.cat(sep=SEPARATOR),
            self_reactive=df_ghs.iloc[2:, 7].str.cat(sep=SEPARATOR),
            pyrophoric_liquids=df_ghs.iloc[2:, 8].str.cat(sep=SEPARATOR),
            pyrophoric_solids=df_ghs.iloc[2:, 9].str.cat(sep=SEPARATOR),
            self_heating=df_ghs.iloc[2:, 10].str.cat(sep=SEPARATOR),
            substances_and_mixtures=df_ghs.iloc[2:, 11].str.cat(sep=SEPARATOR),
            oxidizing_liquids=df_ghs.iloc[2:, 12].str.cat(sep=SEPARATOR),
            oxidizing_solids=df_ghs.iloc[2:, 13].str.cat(sep=SEPARATOR),
            organic_peroxides=df_ghs.iloc[2:, 14].str.cat(sep=SEPARATOR),
            corrosive_to_metals=df_ghs.iloc[2:, 15].str.cat(sep=SEPARATOR),
            desensitized_explosives=df_ghs.iloc[2:, 16].str.cat(sep=SEPARATOR),
            acute_toxicity_oral=df_ghs.iloc[2:, 17].str.cat(sep=SEPARATOR),
            acute_toxicity_dermal=df_ghs.iloc[2:, 18].str.cat(sep=SEPARATOR),
            acute_toxicity_inhalation_gases=df_ghs.iloc[2:, 19].str.cat(sep=SEPARATOR),
            acute_toxicity_inhalation_vapours=df_ghs.iloc[2:, 20].str.cat(
                sep=SEPARATOR
            ),
            acute_toxicity_inhalation_dusts=df_ghs.iloc[2:, 21].str.cat(sep=SEPARATOR),
            acute_toxicity_inhalation_mists=df_ghs.iloc[2:, 22].str.cat(sep=SEPARATOR),
            skin_corrosion_irritation=df_ghs.iloc[2:, 23].str.cat(sep=SEPARATOR),
            serious_eye_damage_irritation=df_ghs.iloc[2:, 24].str.cat(sep=SEPARATOR),
            respiratory_sensitization=df_ghs.iloc[2:, 25].str.cat(sep=SEPARATOR),
            skin_sensitization=df_ghs.iloc[2:, 26].str.cat(sep=SEPARATOR),
            germ_cell_mutagenicity=df_ghs.iloc[2:, 27].str.cat(sep=SEPARATOR),
            carcinogenicity=df_ghs.iloc[2:, 28].str.cat(sep=SEPARATOR),
            aspiration_hazard=df_ghs.iloc[2:, 47].str.cat(sep=SEPARATOR),
            hazardous_to_the_aquatic_environment_acute=df_ghs.iloc[2:, 48].str.cat(
                sep=SEPARATOR
            ),
            hazardous_to_the_aquatic_environment_long_term=df_ghs.iloc[2:, 49].str.cat(
                sep=SEPARATOR
            ),
            hazardous_to_the_ozone_layer=df_ghs.iloc[2:, 50].str.cat(sep=SEPARATOR),
        )

        for i in range(51):
            if i >= 29 and i <= 46:
                continue

            value = df_ghs.iloc[2:, i].str.cat(sep=SEPARATOR)
            if i < 29:
                sec2[f"{i+27}"] = {
                    "text": value,
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": SWAP_LABEL_DICT[f"{i+27}"],
                }

            elif i > 46:
                sec2[f"{i+11}"] = {
                    "text": value,
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": SWAP_LABEL_DICT[f"{i+11}"],
                }
        sds_section2_ghs_reproductive_toxicities: List[
            SdsSection2GhsReproductiveToxicityUpdate
        ] = []
        sds_section2_ghs_toxicity_single_exposures: List[
            SdsSection2GhsToxicitySingleExposureUpdate
        ] = []
        sds_section2_ghs_toxicity_repeated_exposures: List[
            SdsSection2GhsToxicityRepeatedExposureUpdate
        ] = []

        df_ = df_ghs.iloc[2:, 29:35].transpose()
        data = ""
        for k in range(5):
            if df_.iloc[:, k].count().max() > 0:
                data = df_.iloc[0, k]
                if df_.iloc[1:, k].count().max() > 0:
                    data = f"{data}({df_.iloc[1:, k].str.cat(sep='/')})"

                sds_section2_ghs_reproductive_toxicities.append(
                    SdsSection2GhsReproductiveToxicityUpdate(
                        sds_id=sds_uuid,
                        text=data,
                        deleted_at=None,
                    )
                )

        df_ = df_ghs.iloc[2:, 35:41].transpose()
        data = ""
        for k in range(5):
            if df_.iloc[:, k].count().max() > 0:
                data = df_.iloc[0, k]
                if df_.iloc[1:, k].count().max() > 0:
                    data = f"{data}({df_.iloc[1:, k].str.cat(sep='/')})"

                sds_section2_ghs_toxicity_single_exposures.append(
                    SdsSection2GhsToxicitySingleExposureUpdate(
                        sds_id=sds_uuid,
                        text=data,
                        deleted_at=None,
                    )
                )

        df_ = df_ghs.iloc[2:, 41:47].transpose()
        data = ""
        for k in range(5):
            if df_.iloc[:, k].count().max() > 0:
                data = df_.iloc[0, k]
                if df_.iloc[1:, k].count().max() > 0:
                    data = f"{data}({df_.iloc[1:, k].str.cat(sep='/')})"

                sds_section2_ghs_toxicity_repeated_exposures.append(
                    SdsSection2GhsToxicityRepeatedExposureUpdate(
                        sds_id=sds_uuid,
                        text=data,
                        deleted_at=None,
                    )
                )

        for i in range(3):
            datus = []
            start = 29 + 6 * i
            end = 35 + 6 * i

            df_ = df_ghs.iloc[2:, start:end].transpose()
            for k in range(5):
                if df_.iloc[:, k].count().max() > 0:
                    data = df_.iloc[0, k]
                    if df_.iloc[1:, k].count().max() > 0:
                        data = f"{data}({df_.iloc[1:, k].str.cat(sep='/')})"

                    datus.append(data)
            sec2[f"{55 + i}"] = [
                {
                    "text": value,
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": SWAP_LABEL_DICT[f"{55 + i}"],
                }
                for value in datus
            ]

        # section3のパース
        len_data = max(
            df_section3.iloc[:, 0].fillna(0).astype(int).max(),
            1,
        )
        sec3 = []
        for i in range(len_data):
            sec3_item = {}
            # 製品名
            product_name = ""
            index = 0
            if df_section3.iloc[i, 1:2].count() > 0:
                product_name = df_section3.iloc[i, 1]
            if product_name not in product_names:
                product_names.append(product_name)
                index = len(product_names)
            else:
                index = product_names.index(product_name)

            # 化学物質名
            material_name = ""
            if df_section3.iloc[i, 2:3].count() > 0:
                material_name = df_section3.iloc[i, 2]
            sec3_item["9"] = {
                "text": material_name,
                "page": 0,
                "section": 3,
                "bbox": [0, 0, 0, 0],
                "label": SWAP_LABEL_DICT["9"],
            }

            # 法令
            law = ""
            if df_section3.iloc[i, 9:15].count() > 0:
                law = df_section3.iloc[i, 9:15].str.cat(sep=SEPARATOR)
            sec3_item["10"] = {
                "text": law,
                "page": 0,
                "section": 3,
                "bbox": [0, 0, 0, 0],
                "label": SWAP_LABEL_DICT["10"],
            }

            # CAS
            cas = []
            for j in range(df_section3.iloc[i, 4:9].count()):
                cas.append(
                    {
                        "text": df_section3.iloc[i, 4 + j],
                        "page": 0,
                        "section": 3,
                        "bbox": [0, 0, 0, 0],
                        "label": SWAP_LABEL_DICT["11"],
                    }
                )
            sec3_item["11"] = cas

            # 濃度
            density = ""
            if df_section3.iloc[i, 3:4].count() > 0:
                density = df_section3.fillna("").iloc[i, 3]
            sec3_item["12"] = {
                "text": density,
                "page": 0,
                "section": 3,
                "bbox": [0, 0, 0, 0],
                "label": SWAP_LABEL_DICT["12"],
            }
            sec3.append(sec3_item)
            sds_section3 = SdsSection3Update(
                material_name=str(material_name),
                concentration=str(density),
                encs_number=law,
                ishl_number=law,
                sds_section3_cas_list=[
                    SdsSection3CasUpdate(
                        cas_number=str(c["text"]),
                        deleted_at=None,
                    )
                    for c in cas
                ],
            )
            sds_products[index].sds_section3_list.append(sds_section3)

        # section9のパース
        len_data = max(
            df_section9.iloc[:, 0].fillna(0).astype(int).max(),
            1,
        )
        appearance = df_section9.iloc[0:3, 2].str.cat(sep=SEPARATOR)
        physicalState = df_section9.iloc[0:3, 3].str.cat(sep=SEPARATOR)
        form = df_section9.iloc[0:3, 4].str.cat(sep=SEPARATOR)
        flashPoint = df_section9.iloc[0:3, 5].str.cat(sep=SEPARATOR)
        flashPointMethod = df_section9.iloc[0:3, 6].str.cat(sep=SEPARATOR)
        sec9 = {
            "19": {
                "text": appearance,
                "label": "19_Appearance_or_Physical_condition",
                "page": 0,
                "bbox": [0, 0, 0, 0],
                "section": 9,
            },
            "20": {
                "text": flashPoint,
                "label": "20_Flash_point",
                "page": 0,
                "bbox": [0, 0, 0, 0],
                "section": 9,
            },
            "23": {
                "text": physicalState,
                "label": "23_Physical_condition",
                "page": 0,
                "bbox": [0, 0, 0, 0],
                "section": 9,
            },
            "24": {
                "text": form,
                "label": "24_Form",
                "page": 0,
                "bbox": [0, 0, 0, 0],
                "section": 9,
            },
            "25": {
                "text": flashPointMethod,
                "label": "25_measurement_method",
                "page": 0,
                "bbox": [0, 0, 0, 0],
                "section": 9,
            },
        }

        # section14のパース
        unNumber = df_section14.iloc[0:2, 1].str.cat(sep=SEPARATOR)
        sec14 = {
            "21": {
                "text": unNumber,
                "label": "21_UN_number",
                "page": 0,
                "bbox": [0, 0, 0, 0],
                "section": 14,
            },
        }

        # 最終データ
        data = {
            "section1": sec1,
            "section2_ghs": sec2_ghs,
            "section2": sec2,
            "section3": sec3,
            "section9": sec9,
            "section14": sec14,
        }

        prev_sds = crud.sds.get_sds(db=db, uuid=sds_uuid)
        if prev_sds is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        # DBに保存
        obj_in = SdsUpdate(
            uuid=prev_sds.uuid,
            company_id=prev_sds.company_id,
            data=json.dumps(copy.deepcopy(data)),
            deleted_at=None,
            company_name="",
            name=prev_sds.name,
            timestamp=prev_sds.timestamp,
            updated_by=prev_sds.updated_by,
            published_at=published_at,
            revised_at=revised_at,
            status_id=status_id,
            note=prev_sds.note,
            sds_products=sds_products,
            sds_section2_label=sds_section2_label,
            sds_section2_ghs=sds_section2_ghs,
            sds_section2_ghs_reproductive_toxicities=[
                SdsSection2GhsReproductiveToxicityUpdate(text=p.text, sds_id=p.sds_id)
                for p in sds_section2_ghs_reproductive_toxicities
            ],
            sds_section2_ghs_toxicity_single_exposures=[
                SdsSection2GhsToxicitySingleExposureUpdate(text=p.text, sds_id=p.sds_id)
                for p in sds_section2_ghs_toxicity_single_exposures
            ],
            sds_section2_ghs_toxicity_repeated_exposures=[
                SdsSection2GhsToxicityRepeatedExposureUpdate(
                    text=p.text, sds_id=p.sds_id
                )
                for p in sds_section2_ghs_toxicity_repeated_exposures
            ],
            sds_section14=SdsSection14Update(
                sds_id=sds_uuid,
                un_number=unNumber,
                deleted_at=None,
            ),
        )
        crud.sds.update(db=db, db_obj=prev_sds, obj_in=obj_in)

        prev_assistant_log = crud.assistant_log.get_by_id(db=db, id=assistant_log_id)
        if prev_assistant_log is None:
            raise Exception("No assistant_log data")

        obj_in = AssistantLogUpdate(
            id=assistant_log_id,
            user_id=prev_assistant_log.user_id,
            sds_id=prev_assistant_log.sds_id,
            deleted_at=prev_assistant_log.deleted_at,
            started_at=prev_assistant_log.started_at,
            ended_at=datetime.now(),
        )
        next_sds = crud.assistant_log.update(db=db, id=assistant_log_id, obj_in=obj_in)

        res = jsonable_encoder(
            {
                "sds": next_sds,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        print(traceback.format_exc())
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.put("/{sds_uuid}/assistant/log/start", response_model=UpdateAdminSdsStartWork)
def update_admin_sds_assistant_log(
    *,
    db: Session = Depends(deps.get_db),
    sds_uuid: str = "",
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        prev_sds = crud.sds.get_sds(db=db, uuid=sds_uuid)
        if prev_sds is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        # DBに保存(status_idだけ更新して、あとは元の値のまま)
        obj_in = SdsUpdate(
            uuid=str(prev_sds.uuid),
            company_id=str(prev_sds.company_id),
            data=json.dumps(copy.deepcopy(prev_sds.data)),
            deleted_at=prev_sds.deleted_at,
            company_name=prev_sds.company_name,
            name=prev_sds.name,
            timestamp=prev_sds.timestamp,
            updated_by=prev_sds.updated_by,
            published_at=prev_sds.published_at,
            revised_at=prev_sds.revised_at,
            status_id=StatusId.ASSISTANT_CHECKING,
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
            sds_section2_label=SdsSection2LabelUpdate(
                sds_id=prev_sds.sds_section2_label.sds_id,
                bomb=prev_sds.sds_section2_label.bomb,
                fire=prev_sds.sds_section2_label.fire,
                fire_circle=prev_sds.sds_section2_label.fire_circle,
                gas=prev_sds.sds_section2_label.gas,
                toxic=prev_sds.sds_section2_label.toxic,
                corrosion=prev_sds.sds_section2_label.corrosion,
                exclamation=prev_sds.sds_section2_label.exclamation,
                health=prev_sds.sds_section2_label.health,
                environment=prev_sds.sds_section2_label.environment,
            ),
            sds_section2_ghs=SdsSection2GhsUpdate(
                sds_id=prev_sds.sds_section2_ghs.sds_id,
                deleted_at=prev_sds.sds_section2_ghs.deleted_at,
                explosives=prev_sds.sds_section2_ghs.explosives,
                flammable_gases=prev_sds.sds_section2_ghs.flammable_gases,
                aerosols=prev_sds.sds_section2_ghs.aerosols,
                oxidizing_gases=prev_sds.sds_section2_ghs.oxidizing_gases,
                gases_under_pressure=prev_sds.sds_section2_ghs.gases_under_pressure,
                flammable_liquids=prev_sds.sds_section2_ghs.flammable_liquids,
                flammable_solids=prev_sds.sds_section2_ghs.flammable_solids,
                self_reactive=prev_sds.sds_section2_ghs.self_reactive,
                pyrophoric_liquids=prev_sds.sds_section2_ghs.pyrophoric_liquids,
                pyrophoric_solids=prev_sds.sds_section2_ghs.pyrophoric_solids,
                self_heating=prev_sds.sds_section2_ghs.self_heating,
                substances_and_mixtures=prev_sds.sds_section2_ghs.substances_and_mixtures,
                oxidizing_liquids=prev_sds.sds_section2_ghs.oxidizing_liquids,
                oxidizing_solids=prev_sds.sds_section2_ghs.oxidizing_solids,
                organic_peroxides=prev_sds.sds_section2_ghs.organic_peroxides,
                corrosive_to_metals=prev_sds.sds_section2_ghs.corrosive_to_metals,
                desensitized_explosives=prev_sds.sds_section2_ghs.desensitized_explosives,
                acute_toxicity_oral=prev_sds.sds_section2_ghs.acute_toxicity_oral,
                acute_toxicity_dermal=prev_sds.sds_section2_ghs.acute_toxicity_dermal,
                acute_toxicity_inhalation_gases=prev_sds.sds_section2_ghs.acute_toxicity_inhalation_gases,
                acute_toxicity_inhalation_vapours=prev_sds.sds_section2_ghs.acute_toxicity_inhalation_vapours,
                acute_toxicity_inhalation_dusts=prev_sds.sds_section2_ghs.acute_toxicity_inhalation_dusts,
                acute_toxicity_inhalation_mists=prev_sds.sds_section2_ghs.acute_toxicity_inhalation_mists,
                skin_corrosion_irritation=prev_sds.sds_section2_ghs.skin_corrosion_irritation,
                serious_eye_damage_irritation=prev_sds.sds_section2_ghs.serious_eye_damage_irritation,
                respiratory_sensitization=prev_sds.sds_section2_ghs.respiratory_sensitization,
                skin_sensitization=prev_sds.sds_section2_ghs.skin_sensitization,
                germ_cell_mutagenicity=prev_sds.sds_section2_ghs.germ_cell_mutagenicity,
                carcinogenicity=prev_sds.sds_section2_ghs.carcinogenicity,
                aspiration_hazard=prev_sds.sds_section2_ghs.aspiration_hazard,
                hazardous_to_the_aquatic_environment_acute=prev_sds.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute,  # noqa
                hazardous_to_the_aquatic_environment_long_term=prev_sds.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term,  # noqa
                hazardous_to_the_ozone_layer=prev_sds.sds_section2_ghs.hazardous_to_the_ozone_layer,
            ),
            sds_section2_ghs_reproductive_toxicities=[
                SdsSection2GhsReproductiveToxicityUpdate(
                    sds_id=rt.sds_id,
                    text=rt.text,
                    deleted_at=rt.deleted_at,
                )
                for rt in prev_sds.sds_section2_ghs_reproductive_toxicities
            ],
            sds_section2_ghs_toxicity_single_exposures=[
                SdsSection2GhsToxicitySingleExposureUpdate(
                    sds_id=tse.sds_id,
                    text=tse.text,
                    deleted_at=tse.deleted_at,
                )
                for tse in prev_sds.sds_section2_ghs_toxicity_single_exposures
            ],
            sds_section2_ghs_toxicity_repeated_exposures=[
                SdsSection2GhsToxicityRepeatedExposureUpdate(
                    sds_id=tre.sds_id,
                    text=tre.text,
                    deleted_at=tre.deleted_at,
                )
                for tre in prev_sds.sds_section2_ghs_toxicity_repeated_exposures
            ],
            sds_section14=SdsSection14Update(
                sds_id=prev_sds.sds_section14.sds_id,
                un_number=prev_sds.sds_section14.un_number,
                deleted_at=prev_sds.sds_section14.deleted_at,
            ),
        )
        next_sds = crud.sds.update(db=db, db_obj=prev_sds, obj_in=obj_in)

        obj_in_assistant_log = AssistantLogCreate(
            id=None,
            user_id=current_user.uuid,
            sds_id=sds_uuid,
            started_at=datetime.now(),
            ended_at=None,
            deleted_at=None,
        )
        assistant_log = crud.assistant_log.create(db=db, obj_in=obj_in_assistant_log)

        res = jsonable_encoder(
            {
                "sds": next_sds,
                "assistant_log": assistant_log,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        print(traceback.format_exc())
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )
