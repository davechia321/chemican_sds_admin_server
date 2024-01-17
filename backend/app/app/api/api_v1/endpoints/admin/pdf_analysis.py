import os
import re
from datetime import datetime
from typing import Any, List, Optional
from datetime import timedelta

import requests
from app import crud, schemas
from app.api import deps
from app.constant.constant import LIMIT, SPECIFIC_WITHIN_MINUTES
from app.constant.enum import RoleId, StatusId
from app.core.config import settings
from app.models.user import User
from app.core.security import generate_jwt_token
from app.plugin.cloud_logger import CloudLogger
from app.plugin.slack import sendSlackNotification
from app.schemas.assistant_log import AssistantLogBase, AssistantLogCreate
from app.schemas.assistant_log_cross_check import AssistantLogCrossCheckCreate
from app.schemas.pdf_analysis import AnalyzePdf
from app.schemas.sds import SdsBase, SdsUpdateStatusId
from app.schemas.sds_type import SdsTypeBase
from fastapi import APIRouter, Body, Depends, Form, Query
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import jwt
from pydantic import BaseModel
from sqlalchemy.orm import Session

router = APIRouter()
cloud_logger = CloudLogger()


@router.post("/")
def start_analysis(
    *,
    authorization: HTTPAuthorizationCredentials = Depends(HTTPBearer()),
    db: Session = Depends(deps.get_db),
) -> Any:
    try:
        access_payload = {
            "token_type": "access_token",
            "project": os.environ["PROJECT_NAME"],
        }
        access_token = jwt.encode(
            access_payload, os.environ["SECRET_KEY"], algorithm="HS256"
        )

        if authorization.credentials != access_token:
            return JSONResponse(content={"data": "トークン不一致です"}, status_code=401)
        
        # created_atが直近10分で未処理のSDSを取得
        sds_list = crud.sds.get_assort_sdses(db=db, specify_within_minutes=SPECIFIC_WITHIN_MINUTES)

        if len(sds_list) == 0:
            return JSONResponse(content={"data": "該当するSDSがありません"}, status_code=200)
        
        access_token = generate_jwt_token(
            uuid=settings.BOT_USER_UUID,
            delta=timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES),
        )
        headers = {
            "Authorization": f"Bearer {access_token}",
            "Content-Type": "application/json",
        }
        # 未処理のSDSをpdf-analysisにPOST
        for sds in sds_list:
            resource_name = f"sds/{sds.company_id}/{sds.timestamp}.{sds.replaced_name}"
            analyze_pdf = AnalyzePdf(
                replaced_name=sds.replaced_name,
                resource_name=resource_name,
            )
            response = requests.post(
                f"{os.getenv('PDF_ANALYSIS_URL')}/",
                headers=headers,
                json=jsonable_encoder(analyze_pdf),
            )
            if response.status_code != 200:
                return JSONResponse(content={"data": "pdf-analysisへのリクエストに失敗しました"}, status_code=500)
            
        
        return JSONResponse(content={"data": "pdf-analysisへのリクエストに成功しました"}, status_code=200)
    except Exception as e:
        cloud_logger.log_exception(e)
        return JSONResponse(content={"data": "pdf-analysisへのリクエストに失敗しました"}, status_code=500)
