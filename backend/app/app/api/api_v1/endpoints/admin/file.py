import copy
import json
from datetime import datetime
from typing import Any, Optional, List


import pandas as pd
from fastapi import (
    APIRouter,
    Depends,
    File,
    Form,
    HTTPException,
    Query,
    UploadFile,
)
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app import crud
from app.api import deps
from app.constant.constant import LABEL_DICT, SEPARATOR
from app.constant.enum import RoleId, StatusId
from app.models.user import User
from app.plugin.dateparser import convertDate
from app.schemas.file import FileUpdate
from app.schemas.sds import SdsUpdate
from app.schemas.assistant_log import AssistantLogUpdate

router = APIRouter()


@router.get("")
def get_files(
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
            status_id_list = [
                StatusId.PROCESSING,
                StatusId.ANALIZED,
                StatusId.ASSISTANT_CHECKING,
                StatusId.ASSISTANT_DONE,
                StatusId.PROCESSED,
                StatusId.COMPLETED,
                StatusId.ERROR,
            ]
        if current_user.role_id == RoleId.ASSISTANT:
            limit = 15
            page = 0

        files = crud.file.get_files(
            db=db,
            skip=page * limit,
            limit=limit,
        )

        res = jsonable_encoder(
            {
                "files": files,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.get("/{file_uuid}")
def get_file(
    *,
    db: Session = Depends(deps.get_db),
    file_uuid: str = "",
    current_user: User = Depends(deps.is_assistant_and_more),
) -> Any:
    try:
        file = crud.file.get_file(db=db, uuid=file_uuid)
        if file is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        res = jsonable_encoder(
            {
                "file": file,
            }
        )
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.put("/{file_uuid}/excel")
def update_admin_file_by_excel(
    *,
    db: Session = Depends(deps.get_db),
    file: UploadFile = File(...),
    status_id: int = Form(default=30000),
    assistant_log_id: int = Form(...),
    file_uuid: str = "",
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
        ).iloc[2:7, 0:15]
        df_section2 = pd.read_excel(
            excel_bytes, sheet_name="第2章 - Section 2", engine="openpyxl"
        ).iloc[0:7, 0:62]
        df_section3 = pd.read_excel(
            excel_bytes, sheet_name="第3章 - Section 3", engine="openpyxl"
        ).iloc[2:22, 0:18]
        df_section9 = pd.read_excel(
            excel_bytes, sheet_name="第9章 - Section 9", engine="openpyxl"
        ).iloc[2:5, 0:5]
        df_section14 = pd.read_excel(
            excel_bytes, sheet_name="第14章 - Section 14", engine="openpyxl"
        ).iloc[2:4, 0:1]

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

        product_name = df_section1.iloc[:, 0].str.cat(sep=SEPARATOR)
        manufacturer = []
        importer = []
        for i in range(len_manufacturer):
            name = df_section1.fillna("").iloc[i, 1]
            address = df_section1.fillna("").iloc[i, 2]
            phone = df_section1.iloc[i, 3:8].str.cat(sep="|")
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
            name = df_section1.fillna("").iloc[i, 8]
            address = df_section1.fillna("").iloc[i, 9]
            phone = df_section1.iloc[i, 10:15].str.cat(sep="|")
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

        # section2 ghsのパース
        df_ghs_label = df_section2.iloc[2:3, 0:9]

        bomb = df_ghs_label.iloc[0, 0]
        fire = df_ghs_label.iloc[0, 1]
        fire_circle = df_ghs_label.iloc[0, 2]
        gas = df_ghs_label.iloc[0, 3]
        corrosion = df_ghs_label.iloc[0, 4]
        toxic = df_ghs_label.iloc[0, 5]
        exclamation = df_ghs_label.iloc[0, 6]
        health = df_ghs_label.iloc[0, 7]
        environment = df_ghs_label.iloc[0, 8]
        sec2_ghs = {
            "bomb": {
                "text": str(bomb),
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "fire": {
                "text": str(fire),
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "fire_circle": {
                "text": str(fire_circle),
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "gas": {
                "text": str(gas),
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "corrosion": {
                "text": str(corrosion),
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "toxic": {
                "text": str(toxic),
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "exclamation": {
                "text": str(exclamation),
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "health": {
                "text": str(health),
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "environment": {
                "text": str(environment),
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
        }
        sec2 = {}
        df_ghs = df_section2.iloc[0:7, 9:62]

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
            df_section3.iloc[0:20, 0:1].count().max(),
            df_section3.iloc[0:20, 1:11].count().max(),
            df_section3.iloc[0:20, 11:12].count().max(),
            df_section3.iloc[0:20, 12:18].count().max(),
            1,
        )
        sec3 = []
        for i in range(len_data):
            sec3_item = {}
            # 商品名
            material_name = ""
            if df_section3.iloc[i, 0:1].count() > 0:
                material_name = df_section3.iloc[i, 0]
            sec3_item["9"] = {
                "text": material_name,
                "page": 0,
                "section": 3,
                "bbox": [0, 0, 0, 0],
                "label": SWAP_LABEL_DICT["9"],
            }

            # 法令
            law = ""
            if df_section3.iloc[i, 12:17].count() > 0:
                law = df_section3.iloc[i, 12:17].str.cat(sep=SEPARATOR)
            sec3_item["10"] = {
                "text": law,
                "page": 0,
                "section": 3,
                "bbox": [0, 0, 0, 0],
                "label": SWAP_LABEL_DICT["10"],
            }

            # CAS
            cas = []
            for j in range(df_section3.iloc[i, 1:11].count()):
                cas.append(
                    {
                        "text": df_section3.iloc[i, 1 + j],
                        "page": 0,
                        "section": 3,
                        "bbox": [0, 0, 0, 0],
                        "label": SWAP_LABEL_DICT["11"],
                    }
                )
            sec3_item["11"] = cas

            # 濃度
            density = ""
            if df_section3.iloc[i, 11:12].count() > 0:
                density = df_section3.iloc[i, 11]
            sec3_item["12"] = {
                "text": density,
                "page": 0,
                "section": 3,
                "bbox": [0, 0, 0, 0],
                "label": SWAP_LABEL_DICT["12"],
            }
            sec3.append(sec3_item)

        # section9のパース
        len_data = max(
            df_section9.iloc[0:3, 0:1].count().max(),
            df_section9.iloc[0:3, 1:2].count().max(),
            df_section9.iloc[0:3, 2:3].count().max(),
            df_section9.iloc[0:3, 3:4].count().max(),
            df_section9.iloc[0:3, 4:5].count().max(),
            1,
        )
        appearance = df_section9.iloc[0:3, 0].str.cat(sep=SEPARATOR)
        physicalState = df_section9.iloc[0:3, 1].str.cat(sep=SEPARATOR)
        form = df_section9.iloc[0:3, 2].str.cat(sep=SEPARATOR)
        flashPoint = df_section9.iloc[0:3, 3].str.cat(sep=SEPARATOR)
        flashPointMethod = df_section9.iloc[0:3, 4].str.cat(sep=SEPARATOR)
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
        unNumber = df_section14.iloc[0:2, 0].str.cat(sep=SEPARATOR)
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

        prev_file = crud.file.get_file(db=db, uuid=file_uuid)
        if prev_file is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        # DBに保存
        obj_in = FileUpdate(
            uuid=prev_file.uuid,
            name=prev_file.name,
            timestamp=prev_file.timestamp,
            company_id=prev_file.company_id,
            user_id=prev_file.user_id,
            published_at=published_at,
            revised_at=revised_at,
            status_id=status_id,
            note=prev_file.note,
            sds=SdsUpdate(
                uuid=prev_file.sds.uuid,
                company_id=prev_file.sds.company_id,
                file_id=prev_file.sds.file_id,
                data=json.dumps(copy.deepcopy(data)),
                deleted_at=None,
                whole_text=prev_file.sds.whole_text,
                company_name="",
                product_name=product_name,
            ),
        )

        crud.file.update(db=db, db_obj=prev_file, obj_in=obj_in)

        prev_assistant_log = crud.assistant_log.get_by_id(db=db, id=assistant_log_id)
        if prev_assistant_log is None:
            raise Exception("No assistant_log data")

        obj_in = AssistantLogUpdate(
            id=assistant_log_id,
            user_id=prev_assistant_log.user_id,
            file_id=prev_assistant_log.file_id,
            deleted_at=prev_assistant_log.deleted_at,
            started_at=prev_assistant_log.started_at,
            ended_at=datetime.now(),
        )
        crud.assistant_log.update(db=db, id=assistant_log_id, obj_in=obj_in)

        res = jsonable_encoder({"test": "test"})
        return JSONResponse(content=res)

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )
