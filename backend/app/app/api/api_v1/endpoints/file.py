import base64
import datetime
import json
import math
import uuid
from typing import Any

import requests
from fastapi import APIRouter, Depends, File, Form, HTTPException, Path, UploadFile
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
import pandas as pd

from app import crud, schemas
from app.api import deps
from app.plugin.pandas import list_get
from app.constant.constant import MAX_FILE_SIZE, LABEL_DICT
from app.core.config import settings
from app.plugin.dateparser import convertDate
from app.crud import crud_file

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
        data = json.loads(result)

        section_1 = list(filter(lambda x: x.get("section") == 1, data))
        section_2 = list(filter(lambda x: x.get("section") == 2, data))
        section_3 = list(filter(lambda x: x.get("section") == 3, data))
        section_9 = list(filter(lambda x: x.get("section") == 9, data))
        section_16 = list(filter(lambda x: x.get("section") == 16, data))

        sec1 = []
        sec2 = {}
        sec3 = []
        sec9 = {}
        product_name = None
        published_at = None

        # プロダクト名は取得したテキストデータをマージして1つにする
        df_section1 = pd.DataFrame(section_1)
        df_label0 = df_section1[
            (df_section1["label"] == "0_Product_name") & (df_section1["text"] != "")
        ].sort_values("char_range")
        product_name = " ".join(df_label0["text"].to_list())
        print(product_name)

        # 製造者または輸入社データは企業名・住所・電話番号を1セットとしてまとめる。
        df_label1 = df_section1[
            (df_section1["label"] == "1_Manufacturer_Supplier_name")
            & (df_section1["text"] != "")
        ].sort_values("char_range")
        df_label2 = df_section1[
            (df_section1["label"] == "2_Manufacturer_Supplier_address")
            & (df_section1["text"] != "")
        ].sort_values("char_range")
        df_label3 = df_section1[
            (df_section1["label"] == "3_Manufacturer_Supplier_phone_number")
            & (df_section1["text"] != "")
        ].sort_values("char_range")

        columnsNum = max(len(df_label1), len(df_label2), len(df_label3))

        label_1 = df_label1.sort_values("char_range").to_dict(orient="records")
        label_2 = df_label2.sort_values("char_range").to_dict(orient="records")
        label_3 = df_label3.sort_values("char_range").to_dict(orient="records")

        for i in range(columnsNum):
            sec1.append(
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

        for x in section_2:
            label = x.get("label", "")
            bbox = x.get("bbox", x.get("char_range", [0, 0, 0, 0]))
            page = math.floor(bbox[0])
            bbox = [bbox[0] - page, bbox[1] - page, bbox[2] - page, bbox[3] - page]

            sec2[LABEL_DICT[label]] = {
                "text": x.get("text", ""),
                "section": x.get("section", 99),
                "bbox": bbox,
                "page": page,
                "label": label,
            }

        # section3は物質名・CSCL・CAS・含有量を1セットにしたデータにする
        df_section3 = pd.DataFrame(section_3)

        df_label9 = df_section3[
            (df_section3["label"] == "9_Chemical_name") & (df_section1["text"] != "")
        ].sort_values("char_range")
        df_label10 = df_section3[
            (df_section3["label"] == "10_CSCL_number") & (df_section1["text"] != "")
        ].sort_values("char_range")
        df_label11 = df_section3[
            (df_section3["label"] == "11_CAS_number") & (df_section1["text"] != "")
        ].sort_values("char_range")
        df_label12 = df_section3[
            (df_section3["label"] == "12_Content_percentage")
            & (df_section1["text"] != "")
        ].sort_values("char_range")

        columnsNum = max(
            len(df_label9), len(df_label10), len(df_label11), len(df_label12)
        )

        label_9 = df_label9.to_dict(orient="records")
        label_10 = df_label10.to_dict(orient="records")
        label_11 = df_label11.to_dict(orient="records")
        label_12 = df_label12.to_dict(orient="records")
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
                    "11": list_get(
                        label_11,
                        i,
                        {
                            "text": "",
                            "label": "11_CAS_number",
                            "section": 3,
                            "bbox": [0, 0, 0, 0],
                        },
                    ),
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

        for x in section_9:
            label = x.get("label", "")
            bbox = x.get("bbox", x.get("char_range", [0, 0, 0, 0]))
            page = math.floor(bbox[0])
            bbox = [bbox[0] - page, bbox[1] - page, bbox[2] - page, bbox[3] - page]
            # 空文字はpassする
            if x.get("text", "") == "":
                continue
            # 変更日は無視
            if label == "22_Update_date":
                continue

            sec9[LABEL_DICT[label]] = {
                "text": x.get("text", ""),
                "section": x.get("section", 99),
                "bbox": bbox,
                "page": page,
                "label": label,
            }

        published_at = None
        for x in section_16:
            # 空文字はpassする
            if x.get("text", "") == "":
                continue

            parsedDate = convertDate(x.get("text", ""))
            if parsedDate is None:
                continue
            if published_at is None:
                published_at = parsedDate
            elif published_at >= parsedDate:
                continue
            else:
                pass

        parsedData = {
            "section1": sec1,
            "section2": sec2,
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
            status_id=status_id,
            country=None,
            note=file.note,
            sds=schemas.sds.SdsUpdate(
                uuid=file.sds.uuid,
                company_id=file.sds.company_id,
                file_id=file.sds.file_id,
                data=json.dumps(parsedData),
                deleted_at=file.sds.deleted_at,
                whole_text=whole_text,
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
