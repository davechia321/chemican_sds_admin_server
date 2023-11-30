import os
from datetime import datetime
from io import BytesIO
from typing import Any, Dict, List, Optional, Union

from app import crud
from app.api import deps
from app.constant.enum import SourceTypeId
from app.models.user import User
from app.plugin.cloud_logger import CloudLogger
from app.schemas.dynamic_list_result import (DynamicListResultCreate,
                                             DynamicListResultDelete,
                                             DynamicListResultInDBBaseForUser,
                                             DynamicListResultUpdate)
from fastapi import APIRouter, Depends
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse, StreamingResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import jwt
from openpyxl import load_workbook
from pydantic import BaseModel
from sqlalchemy import text
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


def find_dynamic_list_result_note(
        dynamic_list_id: int,
        dynamic_list_results: Union[List[DynamicListResultInDBBaseForUser], None] = None
) -> str:
    if dynamic_list_results:
        for dynamic_list_result in dynamic_list_results:
            if dynamic_list_result.dynamic_list_id == dynamic_list_id:
                return dynamic_list_result.note
    return ""


def export_to_excel(dynamic_list_name: str, dynamic_list_id: int, data: List[DynamicListResultInDBBaseForUser]) -> BytesIO:
    template_path = "list_export.xlsx"
    wb = load_workbook(template_path)
    ws = wb.active

    # A2セルから順々にデータを書き出す
    row_num = 2
    for item in data:
        # データのマッピング
        ws[f"A{row_num}"] = dynamic_list_name
        ws[f"B{row_num}"] = item.sds.name
        ws[f"C{row_num}"] = " | ".join([product.name for product in item.sds.sds_products])
        ws[f"D{row_num}"] = find_dynamic_list_result_note(dynamic_list_id=dynamic_list_id, dynamic_list_results=item.sds.dynamic_list_result)
        ws[f"E{row_num}"] = item.cause
        ws[f"F{row_num}"] = item.sds.revised_at
        ws[f"G{row_num}"] = item.updated_at
        ws[f"H{row_num}"] = f"{item.sds.created_user.last_name} {item.sds.created_user.middle_name} {item.sds.created_user.first_name}  部署: {item.sds.created_user.department}" if item.sds.created_user else ""
        ws[f"I{row_num}"] = item.sds.created_department if item.sds.created_department else ""
        ws[f"J{row_num}"] = f"{os.getenv('ORIGIN_URL')}/#/dashboard/dynamic/list/{item.dynamic_list_id}?uuid={item.sds.uuid}"
        
        row_num += 1

    file_stream = BytesIO()
    wb.save(file_stream)
    file_stream.seek(0)
    return file_stream


@router.get("/{dynamic_list_id}", response_model=List[DynamicListResultInDBBaseForUser])
def read_dynamic_list_result(
    *,
    dynamic_list_id: int,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
) -> Any:
    try:
        dynamic_list_results = crud.dynamic_list_result.get_multi_by_dynamic_list_id_and_company_id(db=db, dynamic_list_id=dynamic_list_id, company_id=current_user.company_id)

        if not dynamic_list_results:
            raise ValueError("指定されたIDのDynamicListResultは存在しません。")

        return dynamic_list_results

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)
    

@router.get("/{dynamic_list_id}/export", tags=["exports"])
def export_dynamic_list_result(
    *,
    dynamic_list_id: int,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
) -> Any:
    try:
        dynamic_list = crud.dynamic_list.get_by_id(db=db, id=dynamic_list_id)
        dynamic_list_results = crud.dynamic_list_result.get_multi_by_dynamic_list_id_and_company_id(db=db, dynamic_list_id=dynamic_list_id, company_id=current_user.company_id)

        if not dynamic_list_results:
            raise ValueError("指定されたIDのDynamicListResultは存在しません。")

        excel_data = export_to_excel(dynamic_list_name=dynamic_list.name, dynamic_list_id=dynamic_list_id, data=dynamic_list_results)
        filename = f"dynamic_list_result_{dynamic_list_id}.xlsx"

        return StreamingResponse(excel_data, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": f"attachment; filename={filename}"})

    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)
    

@router.post("/{dynamic_list_id}/{sds_id}", response_model=DynamicListResultInDBBaseForUser)
def create_dynamic_list_result(
    *,
    dynamic_list_id: int,
    sds_id: str,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
) -> Any:
    try:
        dynamic_list_result = crud.dynamic_list_result.get_by_dynamic_list_id_and_sds_id(db=db, dynamic_list_id=dynamic_list_id, sds_id=sds_id)
        if dynamic_list_result:
            raise ValueError("すでに同じIDのDynamicListResultが存在します。")

        today = datetime.now().strftime("%Y-%m-%d")
        obj_in = DynamicListResultCreate(
            dynamic_list_id=dynamic_list_id,
            sds_id=sds_id,
            company_id=current_user.company_id,
            user_id=current_user.uuid,
            source=SourceTypeId.USER.value,
            cause=f"{today} {current_user.last_name} {current_user.middle_name} {current_user.first_name} 追加",
        )
        dynamic_list_result = crud.dynamic_list_result.create(db=db, obj_in=obj_in)
        db.commit()

        return dynamic_list_result
    
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)
    

@router.delete("/{dynamic_list_id}/{sds_id}", response_model=DynamicListResultInDBBaseForUser)
def delete_dynamic_list_result(
    *,
    dynamic_list_id: int,
    sds_id: str,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
) -> Any:
    try:
        previous_dynamic_list_result = crud.dynamic_list_result.get_by_dynamic_list_id_and_sds_id(db=db, dynamic_list_id=dynamic_list_id, sds_id=sds_id)
        if not previous_dynamic_list_result:
            raise ValueError("指定されたIDのDynamicListResultは存在しません。")

        obj_in = DynamicListResultUpdate(
            id=previous_dynamic_list_result.id,
            dynamic_list_id=dynamic_list_id,
            sds_id=sds_id,
            company_id=current_user.company_id,
            user_id=current_user.uuid,
            source=SourceTypeId.USER.value,
            deleted_at=datetime.now(),
        )

        dynamic_list_result = crud.dynamic_list_result.update(db=db, obj_in=obj_in, db_obj=previous_dynamic_list_result)
        db.commit()

        return dynamic_list_result
    
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)


@router.put("/{dynamic_list_id}/{sds_id}", response_model=DynamicListResultInDBBaseForUser)
def update_dynamic_list_result(
    *,
    dynamic_list_id: int,
    sds_id: str,
    obj_in: DynamicListResultUpdate,
    db: Session = Depends(deps.get_db),
    current_user: User = Depends(deps.is_whitelist_ip_return_user),
) -> Any:
    try:
        dynamic_list_result = crud.dynamic_list_result.get_by_dynamic_list_id_and_sds_id(db=db, dynamic_list_id=dynamic_list_id, sds_id=sds_id)

        if not dynamic_list_result:
            raise ValueError("指定されたIDのDynamicListResultは存在しません。")

        dynamic_list_result = crud.dynamic_list_result.update(db=db, obj_in=obj_in, db_obj=dynamic_list_result)
        db.commit()
    
        return dynamic_list_result
    
    except Exception as e:
        db.rollback()
        cloud_logger.log_exception(e)
        return JSONResponse(status_code=400, content="Bad Request",)
    