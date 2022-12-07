import base64
import copy
import datetime
import json
import uuid
from typing import Any, Optional

import numpy as np
import requests
from fastapi import APIRouter, Depends, File, Form, HTTPException, Path, UploadFile
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from app import crud, schemas
from app.api import deps
from app.constant.constant import LABEL_DICT, MAX_FILE_SIZE, DEFAULT_DATA
from app.constant.enum import StatusId
from app.core.config import settings
from app.crud import crud_file
from app.plugin.dateparser import convertDate
from app.plugin.pandas import list_get

router = APIRouter()


@router.put("/{file_uuid}/cloud-functions", response_model=schemas.Sds)
def update_from_cloud_function(
    *,
    db: Session = Depends(deps.get_db),
    file_uuid: str = Path(...),
    result: str = Form(default=None),
    status_id: int = Form(default=90000),
    whole_text: str = Form(default=""),
) -> Any:
    """
    Args: sds_uuid(str): sdsテーブルのuuid。
    Form: result(str): スキャンした結果。cloud functions上でjson.dumpsしたstrオブジェクトが格納されている

    Returns: None
    """
    try:
        sec1: dict = {
            "manufacturer": [
                {
                    "1": {
                        "text": "",
                        "label": "1_Manufacturer_Supplier_name",
                        "section": 1,
                        "bbox": [0, 0, 0, 0],
                    },
                    "2": {
                        "text": "",
                        "label": "2_Manufacturer_Supplier_address",
                        "section": 1,
                        "bbox": [0, 0, 0, 0],
                    },
                    "3": {
                        "text": "",
                        "label": "3_Manufacturer_Supplier_phone_number",
                        "section": 1,
                        "bbox": [0, 0, 0, 0],
                    },
                }
            ],
            "importer": [
                {
                    "1": {
                        "text": "",
                        "label": "1_Manufacturer_Supplier_name",
                        "section": 1,
                        "bbox": [0, 0, 0, 0],
                    },
                    "2": {
                        "text": "",
                        "label": "2_Manufacturer_Supplier_address",
                        "section": 1,
                        "bbox": [0, 0, 0, 0],
                    },
                    "3": {
                        "text": "",
                        "label": "3_Manufacturer_Supplier_phone_number",
                        "section": 1,
                        "bbox": [0, 0, 0, 0],
                    },
                }
            ],
        }
        sec2_ghs: dict = {
            "bomb": {
                "text": "0",
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "fire": {
                "text": "0",
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "fire_circle": {
                "text": "0",
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "gas": {
                "text": "0",
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "corrosion": {
                "text": "0",
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "toxic": {
                "text": "0",
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "exclamation": {
                "text": "0",
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "health": {
                "text": "0",
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
            "environment": {
                "text": "0",
                "label": "7_GHS_classification",
                "section": 2,
                "bbox": [0, 0, 0, 0],
            },
        }
        sec2: dict = {}
        sec3: list = []
        sec9: dict = {}
        product_name: str = ""
        published_at: Optional[datetime.date] = None
        revised_at: Optional[datetime.date] = None

        # 結果が格納されてなかったら、エラーとして処理する
        if result is None:
            product_name = ""
            published_at = None
            revised_at = None
            parsedData = copy.deepcopy(DEFAULT_DATA)

        else:
            data: list = json.loads(result)
            # textが空データになっているものを除外
            data = list(filter(lambda x: x.get("text") != "", data))

            section_1 = list(filter(lambda x: x.get("section", 0) == 1, data))
            section_3 = list(filter(lambda x: x.get("section", 0) == 3, data))
            section_9 = list(filter(lambda x: x.get("section", 0) == 9, data))
            section_16 = list(filter(lambda x: x.get("section", 0) == 16, data))

            if len(section_1) > 0:
                label_0 = sorted(
                    list(
                        filter(
                            lambda x: x.get("label", "") == "0_Product_name",
                            section_1,
                        )
                    ),
                    key=lambda x: x["char_range"],
                )
                product_name = " ".join([label.get("text") for label in label_0])

                # プロダクト名は取得したテキストデータをマージして1つにする
                label_1 = sorted(
                    list(
                        filter(
                            lambda x: x.get("label", "")
                            == "1_Manufacturer_Supplier_name",
                            section_1,
                        )
                    ),
                    key=lambda x: x["char_range"],
                )
                label_2 = sorted(
                    list(
                        filter(
                            lambda x: x.get("label", "")
                            == "2_Manufacturer_Supplier_address",
                            section_1,
                        )
                    ),
                    key=lambda x: x["char_range"],
                )
                label_3 = sorted(
                    list(
                        filter(
                            lambda x: x.get("label", "")
                            == "3_Manufacturer_Supplier_phone_number",
                            section_1,
                        )
                    ),
                    key=lambda x: x["char_range"],
                )

                columnsNum = max(len(label_1), len(label_2), len(label_3), 1)
                manufacturer = []
                for i in range(columnsNum):
                    manufacturer.append(
                        {
                            "1": list_get(
                                label_1,
                                i,
                                {
                                    "text": "",
                                    "label": "1_Manufacturer_Supplier_name",
                                    "section": 1,
                                    "bbox": [0, 0, 0, 0],
                                },
                            ),
                            "2": list_get(
                                label_2,
                                i,
                                {
                                    "text": "",
                                    "label": "2_Manufacturer_Supplier_address",
                                    "section": 1,
                                    "bbox": [0, 0, 0, 0],
                                },
                            ),
                            "3": list_get(
                                label_3,
                                i,
                                {
                                    "text": "",
                                    "label": "3_Manufacturer_Supplier_phone_number",
                                    "section": 1,
                                    "bbox": [0, 0, 0, 0],
                                },
                            ),
                        }
                    )
                sec1["manufacturer"] = manufacturer
            sec2 = {
                "27": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "27_Explosives",
                },
                "28": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "28_Flammable gases （including chemically unstable gases）",
                },
                "29": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "29_Aerosols",
                },
                "30": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "30_Oxidizing gases",
                },
                "31": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "31_Gases under pressure",
                },
                "32": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "32_Flammable liquids",
                },
                "33": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "33_Flammable solids",
                },
                "34": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "34_Self-reactive substances and mixtures",
                },
                "35": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "35_Pyrophoric liquids",
                },
                "36": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "36_Pyrophoric solids",
                },
                "37": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "37_Self-heating substances and mixtures",
                },
                "38": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "38_Substances and mixtures which, in contact with water, emit flamm",
                },
                "39": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "39_Oxidizing liquids",
                },
                "40": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "40_Oxidizing solids",
                },
                "41": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "41_Organic peroxides",
                },
                "42": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "42_Corrosive to metals",
                },
                "43": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "43_Desensitized explosives",
                },
                "44": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "44_Acute toxicity （Oral）",
                },
                "45": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "45_Acute toxicity （Dermal）",
                },
                "46": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "46_Acute toxicity （Inhalation: Gases）",
                },
                "47": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "47_Acute toxicity （Inhalation: Vapours）",
                },
                "48": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "48_Acute toxicity （Inhalation: Dusts and mists）",
                },
                "49": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "49_Skin corrosion/irritation",
                },
                "50": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "50_Serious eye damage/eye irritation",
                },
                "51": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "51_Respiratory sensitization",
                },
                "52": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "52_Skin sensitization",
                },
                "53": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "53_Germ cell mutagenicity",
                },
                "54": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "54_Carcinogenicity",
                },
                "55": [],
                "56": [],
                "57": [],
                "58": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "58_Aspiration hazard",
                },
                "59": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "59_Hazardous to the aquatic environment （Acute）",
                },
                "60": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "60_Hazardous to the aquatic environment （Long-term）",
                },
                "61": {
                    "text": "",
                    "page": 0,
                    "section": 2,
                    "bbox": [0, 0, 0, 0],
                    "label": "61_Hazardous to the ozone layer",
                },
            }

            if len(section_3) > 0:
                # section3は物質名・CSCL・CAS・含有量を1セットにしたデータにする
                label_9 = sorted(
                    list(
                        filter(
                            lambda x: x.get("label", "") == "9_Chemical_name",
                            section_3,
                        )
                    ),
                    key=lambda x: x["char_range"],
                )
                label_10 = sorted(
                    list(
                        filter(
                            lambda x: x.get("label", "") == "10_CSCL_number",
                            section_3,
                        )
                    ),
                    key=lambda x: x["char_range"],
                )
                label_11 = sorted(
                    list(
                        filter(
                            lambda x: x.get("label", "") == "11_CAS_number",
                            section_3,
                        )
                    ),
                    key=lambda x: x["char_range"],
                )
                label_12 = sorted(
                    list(
                        filter(
                            lambda x: x.get("label", "") == "12_Content_percentage",
                            section_3,
                        )
                    ),
                    key=lambda x: x["char_range"],
                )

                columnsNum = max(
                    len(label_9), len(label_10), len(label_11), len(label_12)
                )

                for i in range(columnsNum):
                    sec3.append(
                        {
                            "9": list_get(
                                label_9,
                                i,
                                {
                                    "text": "",
                                    "label": "9_Chemical_name",
                                    "section": 3,
                                    "bbox": [0, 0, 0, 0],
                                },
                            ),
                            "10": list_get(
                                label_10,
                                i,
                                {
                                    "text": "",
                                    "label": "10_CSCL_number",
                                    "section": 3,
                                    "bbox": [0, 0, 0, 0],
                                },
                            ),
                            "11": [
                                list_get(
                                    label_11,
                                    i,
                                    {
                                        "text": "",
                                        "label": "11_CAS_number",
                                        "section": 3,
                                        "bbox": [0, 0, 0, 0],
                                    },
                                )
                            ],
                            "12": list_get(
                                label_12,
                                i,
                                {
                                    "text": "",
                                    "label": "12_Content_percentage",
                                    "section": 3,
                                    "bbox": [0, 0, 0, 0],
                                },
                            ),
                        }
                    )
            else:
                sec3.append(
                    {
                        "9": {
                            "text": "",
                            "label": "9_Chemical_name",
                            "section": 3,
                            "bbox": [0, 0, 0, 0],
                        },
                        "10": {
                            "text": "",
                            "label": "10_CSCL_number",
                            "section": 3,
                            "bbox": [0, 0, 0, 0],
                        },
                        "11": [
                            {
                                "text": "",
                                "label": "11_CAS_number",
                                "section": 3,
                                "bbox": [0, 0, 0, 0],
                            }
                        ],
                        "12": {
                            "text": "",
                            "label": "12_Content_percentage",
                            "section": 3,
                            "bbox": [0, 0, 0, 0],
                        },
                    }
                )

            # df_section9 = pd.DataFrame(section_9)
            for label, value in LABEL_DICT.items():
                if label in [
                    "22_Update_date",
                    "26_Manufacturer_Supplier_email",
                    "0_Product_name",
                    "1_Manufacturer_Supplier_name",
                    "2_Manufacturer_Supplier_address",
                    "3_Manufacturer_Supplier_phone_number",
                    "8_GHS_label_image",
                    "9_Chemical_name",
                    "10_CSCL_number",
                    "11_CAS_number",
                    "12_Content_percentage",
                ]:
                    continue

                text = ""
                bbox = [0, 0, 0, 0]
                section = 9

                if len(section_9) > 0:
                    # bboxが上の方から並べ替える
                    label_x = sorted(
                        list(
                            filter(
                                lambda x: x.get("label", "") == label,
                                section_9,
                            )
                        ),
                        key=lambda x: x["char_range"],
                    )
                    text = "/".join([x.get("text") for x in label_x])

                    if len(label_x) > 0:
                        np_bbox = np.array(
                            [x.get("char_range", [0, 0, 0, 0]) for x in label_x]
                        )
                        np_bbox_min = np.min(np_bbox, axis=0)
                        np_bbox_max = np.max(np_bbox, axis=0)
                        bbox = [
                            np_bbox_min[0],
                            np_bbox_min[1],
                            np_bbox_max[2],
                            np_bbox_max[3],
                        ]

                sec9[value] = {
                    "text": text,
                    "label": label,
                    "section": section,
                    "bbox": bbox,
                }

            for x in section_16:
                parsedDate = convertDate(x.get("text", ""))
                if parsedDate is None:
                    continue
                if revised_at is None:
                    revised_at = parsedDate
                elif revised_at >= parsedDate:
                    continue
                else:
                    continue

            parsedData = {
                "section1": sec1,
                "section2": sec2,
                "section2_ghs": sec2_ghs,
                "section3": sec3,
                "section9": sec9,
            }

        file = crud_file.file.get_file(db=db, uuid=file_uuid)
        if file is None:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        obj_in = schemas.file.FileUpdate(
            uuid=file_uuid,
            name=file.name,
            timestamp=file.timestamp,
            company_id=file.company_id,
            user_id=file.user_id,
            published_at=published_at,
            revised_at=revised_at,
            status_id=StatusId.ANALIZED,
            country=None,
            note=file.note,
            sds=schemas.sds.SdsUpdate(
                uuid=file.sds.uuid,
                company_id=file.sds.company_id,
                company_name=file.sds.company_name,
                file_id=file.sds.file_id,
                data=json.dumps(parsedData),
                deleted_at=file.sds.deleted_at,
                whole_text=whole_text,
                product_name=product_name,
            ),
        )
        crud_file.file.update(db=db, db_obj=file, obj_in=obj_in)
        return JSONResponse(content={})

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )


@router.post("/demo", response_model=schemas.Company)
async def post_sds_for_demonstration(
    *,
    db: Session = Depends(deps.get_db),
    file: UploadFile = File(...),
) -> Any:
    """
    Args: company_id(str): companyテーブルのuuid。
    Form: sds(UploadFile): スキャンするファイルのデータ

    Returns: None

    Note:
        Cloud Storageに読み取るSDSをアップロードする(demo用フォルダに保存)
    """
    try:
        filename = file.filename
        pdf_bytes = file.file.read()
        if len(pdf_bytes) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        # アップロードするデータを初期化
        file_uuid: str = str(uuid.uuid4())
        sds_uuid: str = str(uuid.uuid4())
        timestamp: int = int(datetime.datetime.now().timestamp())
        upload_filename = f"{timestamp}.{filename}"  # 例: 1665318031.filename.pdf
        file_path = f"{settings.ENV}/{upload_filename}"  # demo用のフォルダに保存する

        # ファイルをstorageにアップロード
        crud.crud_storage.upload(
            bucket="sds-scan-demo",
            filebytes=pdf_bytes,
            path=file_path,
            metadata={
                "file_uuid": file_uuid,
                "sds_uuid": sds_uuid,
                "filename": filename,
                "upload_filename": upload_filename,
                "timestamp": timestamp,
            },
            content_type=file.content_type,
        )

        url = settings.SDS_SCAN_API
        response = requests.post(
            url,
            headers={},
            json={"data": base64.b64encode(pdf_bytes).decode("ascii")},
        )

        if response.status_code != 200:
            raise HTTPException(
                status_code=400,
                detail="Bad Request",
            )

        return JSONResponse(
            content=jsonable_encoder(
                {
                    "data": response.json(),
                }
            )
        )

    except Exception as e:
        print(e)
        raise HTTPException(
            status_code=400,
            detail="Bad Request",
        )
